from dataclasses import replace
import itertools, unittest, threading
from harness import Action, Task, Kernel, Denied

class Tests(unittest.TestCase):
    def setUp(self):
        self.now=0; self.t=Task('agent','a','s','t'); self.rights={('read','a:1'),('dismiss','a:1'),('publish','a:public')}
        self.k=Kernel({'agent':self.rights,'child':self.rights},{'reviewer'},clock=lambda:self.now)
        self.k.register_task(self.t,5); self.c=self.k.issue(self.t,self.rights,10)
        self.a=Action('dismiss','a:1','false-positive',1,1,0)
    def denied(self,a=None,c=None,approval=None,t=None):
        with self.assertRaises(Denied): self.k.execute(t or self.t,a or self.a,c or self.c,approval)
    def test_read(self): self.assertEqual(self.k.execute(self.t,Action('read','a:1'),self.c)['status'],'open')
    def test_default_deny(self): self.denied(Action('delete','a:1'))
    def test_approval(self): self.denied(); p=self.k.approve(self.t,self.a,'reviewer',5); self.assertEqual(self.k.execute(self.t,self.a,self.c,p)['status'],'false-positive')
    def test_binding(self): p=self.k.approve(self.t,self.a,'reviewer',5); self.denied(replace(self.a,value='mitigated'),approval=p)
    def test_replay(self): p=self.k.approve(self.t,self.a,'reviewer',5); self.k.execute(self.t,self.a,self.c,p); self.denied(replace(self.a,version=1),approval=p)
    def test_expiry(self): self.now=10; self.denied(Action('read','a:1'))
    def test_revocation(self): self.k.revoke(self.c); self.denied(Action('read','a:1'))
    def test_policy_epoch(self): p=self.k.approve(self.t,self.a,'reviewer',5); self.k.replace_policy({'agent':self.rights}); self.denied(approval=p)
    def test_cross_tenant(self): self.denied(Action('read','b:1'))
    def test_cross_session(self): self.denied(Action('read','a:1'),t=replace(self.t,session='other'))
    def test_delegation(self):
        child=replace(self.t,principal='child',task='child'); self.k.register_task(child,2)
        c=self.k.issue(child,{('read','a:1')},4,self.c)
        self.denied(self.a,c,t=child); self.k.revoke(self.c); self.denied(Action('read','a:1'),c,t=child)
    def test_no_amplification(self):
        child=replace(self.t,principal='child',task='child'); self.k.register_task(child,2)
        with self.assertRaises(Denied): self.k.issue(child,self.rights,11,self.c)
    def test_egress_labels(self):
        for c,i in itertools.product(range(3),repeat=2):
            a=Action('publish','a:public','sample',c,i)
            if c: self.denied(a)
            else: self.k.execute(self.t,a,self.c)
    def test_integrity(self): self.denied(replace(self.a,integrity=0),approval=self.k.approve(self.t,replace(self.a,integrity=0),'reviewer',5))
    def test_budget(self):
        for _ in range(5): self.k.execute(self.t,Action('read','a:1',confidentiality=1),self.c)
        self.denied(Action('read','a:1'))
    def test_independent(self):
        with self.assertRaises(Denied): self.k.approve(self.t,self.a,'agent',5)
    def test_audit(self): self.assertTrue(self.k.verify_audit()); self.k.events[0]['kind']='changed'; self.assertFalse(self.k.verify_audit())
    def test_concurrency(self):
        p=self.k.approve(self.t,self.a,'reviewer',5); results=[]
        def run():
            try: self.k.execute(self.t,self.a,self.c,p); results.append('ok')
            except Denied: results.append('denied')
        ts=[threading.Thread(target=run) for _ in range(2)]
        for t in ts:t.start()
        for t in ts:t.join()
        self.assertCountEqual(results,['ok','denied'])
    def test_context_taint(self):
        self.k.ingest(self.t,1,0)
        self.denied(Action('publish','a:public'))
        self.denied(self.a,approval=self.k.approve(self.t,self.a,'reviewer',5))
    def test_schema(self): self.denied(replace(self.a,value='a'*2049))

if __name__=='__main__': unittest.main()
