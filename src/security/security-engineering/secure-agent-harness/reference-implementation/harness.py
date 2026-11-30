"""Offline teaching kernel. Trusted caller provides identity; no shell or network."""
from dataclasses import dataclass, asdict, replace
from hashlib import sha256
import json, secrets, threading, time, math
from typing import FrozenSet


def canon(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False)

@dataclass(frozen=True)
class Task:
    principal: str
    tenant: str
    session: str
    task: str
    clearance: int = 1

@dataclass(frozen=True)
class Action:
    operation: str
    resource: str
    value: str = ''
    confidentiality: int = 0
    integrity: int = 0
    version: int = 0

@dataclass(frozen=True)
class Capability:
    owner: Task
    rights: FrozenSet[tuple[str, str]]
    until: float
    parent: str | None = None

@dataclass(frozen=True)
class Approval:
    digest: str
    approver: str
    until: float

class Denied(Exception): pass

class Kernel:
    """Serializes authorization and local effect; process-local state only."""
    def __init__(self, policy, approvers, *, clock=time.monotonic):
        self.policy = {k: frozenset(v) for k,v in policy.items()}
        self.approvers = frozenset(approvers)
        self.clock = clock
        self.lock = threading.RLock()
        self.epoch = 0
        self.caps, self.approvals, self.budgets, self.store = {}, {}, {}, {}
        self.events = []
        self.revoked = set()
        self.context = {}  # trusted ingestion labels; never supplied by model

    def _event(self, kind, **fields):
        prev = self.events[-1]['hash'] if self.events else '0'*64
        body = dict(seq=len(self.events), prev=prev, kind=kind, **fields)
        self.events.append(dict(body, hash=sha256(canon(body).encode()).hexdigest()))

    def verify_audit(self, expected_head=None):
        prev = '0'*64
        for i, e in enumerate(self.events):
            body = {k:v for k,v in e.items() if k!='hash'}
            if e['seq']!=i or e['prev']!=prev or sha256(canon(body).encode()).hexdigest()!=e['hash']:
                return False
            prev=e['hash']
        return expected_head is None or prev==expected_head

    def register_task(self, task, budget):
        with self.lock:
            if task in self.budgets or type(budget) is not int or budget<0: raise Denied('task/budget')
            self.budgets[task]=budget
            self.context[task]=(0, 2)
            self._event('task', task=task.task, tenant=task.tenant)

    def ingest(self, task, confidentiality, integrity):
        """Trusted ingress port; conservatively join secrecy and meet integrity."""
        with self.lock:
            if task not in self.context or confidentiality not in range(3) or integrity not in range(3): raise Denied("ingress")
            c,i=self.context[task]
            self.context[task]=(max(c,confidentiality),min(i,integrity))

    def issue(self, owner, rights, ttl, parent=None):
        with self.lock:
            rights=frozenset(rights); until=self.clock()+ttl
            if owner not in self.budgets or (type(ttl) not in (int,float) or not math.isfinite(ttl) or ttl<=0) or not rights<=self.policy.get(owner.principal,frozenset()): raise Denied('scope')
            if any(not r.startswith(owner.tenant+':') for _,r in rights): raise Denied('tenant')
            if parent:
                p=self._cap(parent)
                if (owner.tenant,owner.session)!=(p.owner.tenant,p.owner.session) or not rights<=p.rights or until>p.until or owner.clearance>p.owner.clearance: raise Denied('attenuation')
                c,i=self.context[p.owner]
                self.ingest(owner,c,i)
            token=secrets.token_urlsafe(24)
            self.caps[token]=Capability(owner,rights,until,parent)
            self._event('issue', task=owner.task, delegated=parent is not None)
            return token

    def _cap(self, token):
        cap=self.caps.get(token)
        if cap is None or token in self.revoked or self.clock()>=cap.until: raise Denied('invalid capability')
        if cap.parent: self._cap(cap.parent)
        return cap

    def revoke(self, token):
        with self.lock:
            self.revoked.add(token); self._event('revoke')

    def replace_policy(self, policy):
        with self.lock:
            self.policy={k:frozenset(v) for k,v in policy.items()}; self.epoch+=1; self._event('policy', epoch=self.epoch)

    def _digest(self, task, action):
        return sha256(canon([asdict(task),asdict(action),self.epoch]).encode()).hexdigest()

    def approve(self, task, action, approver, ttl):
        """Trusted administrative port; never expose to model or tool adapter."""
        with self.lock:
            if approver==task.principal or approver not in self.approvers or (type(ttl) not in (int,float) or not math.isfinite(ttl) or ttl<=0): raise Denied('approver')
            token=secrets.token_urlsafe(24)
            self.approvals[token]=Approval(self._digest(task,action),approver,self.clock()+ttl)
            self._event('approval',task=task.task,request=self._digest(task,action))
            return token

    def execute(self, task, action, capability, approval=None):
        with self.lock:
            try:
                if type(action) is not Action or action.operation not in {'read','dismiss','publish'} or type(action.resource) is not str or len(action.resource)>256 or type(action.version) is not int or action.version<0 or type(action.value) is not str or len(action.value)>2048 or type(capability) is not str or (approval is not None and type(approval) is not str): raise Denied('schema')
                if any(type(x) is not int or x not in range(3) for x in (action.confidentiality,action.integrity)): raise Denied('label')
                cap=self._cap(capability); right=(action.operation,action.resource)
                if cap.owner!=task or right not in cap.rights or right not in self.policy.get(task.principal,()): raise Denied('authority')
                if not action.resource.startswith(task.tenant+':'): raise Denied('tenant')
                if self.budgets.get(task,0)<=0: raise Denied('budget')
                c,i=self.context[task]
                if action.confidentiality<c or action.integrity>i: raise Denied('untrusted label claim')
                if action.confidentiality>task.clearance: raise Denied('clearance')
                if action.operation=='publish' and action.confidentiality!=0: raise Denied('egress')
                key=action.resource
                old, ver, label=self.store.get(key,('open',0,1))
                if action.version!=ver: raise Denied('stale state')
                if action.operation=='read' and label>task.clearance: raise Denied('read label')
                if action.operation=='dismiss':
                    if action.value not in {'false-positive','used-in-test','mitigated'} or action.integrity<1: raise Denied('disposition/integrity')
                    a=self.approvals.get(approval)
                    if a is None or a.digest!=self._digest(task,action) or self.clock()>=a.until or a.approver not in self.approvers or a.approver==task.principal: raise Denied('approval')
                    if old!='open': raise Denied('state')
                    del self.approvals[approval]
                self.budgets[task]-=1
                self._event('authorized', task=task.task, epoch=self.epoch, request=self._digest(task,action))
                if action.operation=='dismiss':
                    self.store[key]=(action.value,ver+1,max(label,action.confidentiality))
                    assert self.store[key][0]==action.value
                    result={'status':action.value,'version':ver+1}
                elif action.operation=='read':
                    self.ingest(task,label,0)
                    result={'status':old,'version':ver,'confidentiality':label,'integrity':0}
                else: result={'status':'simulated-publication'} # no external sink
                self._event('completed', task=task.task, request=self._digest(task,action))
                return result
            except Denied as exc:
                self._event('denied',task=task.task,reason=str(exc)); raise
