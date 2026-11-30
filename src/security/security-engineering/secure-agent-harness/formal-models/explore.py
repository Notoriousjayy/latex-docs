"""Small explicit-state exploration, independently executable; not TLC."""
from collections import deque
# (child_right, root_revoked, child_revoked, epoch, approval_epoch, budget, violations)
initial=(False,False,False,0,-1,2,0)
def successors(s, mutant=False):
    r,rr,cr,e,a,b,v=s
    if not rr and not cr: yield 'delegate',(True,rr,cr,e,a,b,v)
    if r and not cr: yield 'approve',(r,rr,cr,e,e,b,v)
    yield 'revoke root',(r,True,cr,e,a,b,v)
    yield 'revoke child',(r,rr,True,e,a,b,v)
    if e<2: yield 'update policy',(r,rr,cr,e+1,a,b,v)
    if r and not rr and not cr and b>0:
        yield 'read',(r,rr,cr,e,a,b-1,v)
        if mutant or a==e: yield 'dismiss',(r,rr,cr,e,-1,b-1,v+int(a!=e))
def explore(mutant):
    q=deque([(initial,[])]); seen={initial}
    while q:
        s,path=q.popleft()
        if s[-1] or not 0<=s[-2]<=2: return len(seen),path
        for name,n in successors(s,mutant):
            if n not in seen: seen.add(n); q.append((n,path+[name]))
    return len(seen),None
if __name__=='__main__':
    count,trace=explore(False); assert trace is None; print('Guarded abstraction:',count,'reachable states, no violation')
    count,trace=explore(True); assert trace; print('Mutant counterexample:', ' -> '.join(trace))
