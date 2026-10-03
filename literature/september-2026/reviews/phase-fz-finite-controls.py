"""Exact finite reconstructions of printed mirror-model controls; no escape proof."""
from fractions import Fraction as F
from itertools import product, permutations
import json
def H(n,t,u,a,b):
    if not t or not u:return F(0)
    if t==n or u==n:return F(min(t,u))
    if a==min(t,u):return F(a)
    s=F(1);value=F(a)
    for k in range(min(n-t,n-u)):
        if not s:break
        p=F(n-t-u+b-k,n-u-k)
        value+=(t-a)*s*p*F(u-a,n-t-k)
        s*=p*F(n-t-u+a-k,n-t-k)
    return value
def boundary():
    cases=pairs=0
    for n in range(1,5):
        ports=set(range(n))
        for t,u in product(range(n+1),repeat=2):
            for a,b in product(range(max(0,t+u-n),min(t,u)+1),repeat=2):
                I=set(range(t));T=set(range(a))|set(range(t,t+u-a))
                E=set(range(t));J=set(range(b))|set(range(t,t+u-b))
                total=count=0
                for bs in permutations(sorted(ports-J)):
                    B=dict(zip(sorted(ports-T),bs))
                    for ars in permutations(sorted(ports-I)):
                        A=dict(zip(sorted(ports-E),ars));g=0
                        for x in I:
                            seen=set()
                            while x not in T:
                                assert x not in seen;seen.add(x)
                                y=B[x]
                                if y in E:break
                                x=A[y]
                            else:g+=1
                        total+=g;count+=1
                assert F(total,count)==H(n,t,u,a,b),(n,t,u,a,b,total,count)
                cases+=1;pairs+=count
    assert H(2,1,1,0,0)==0
    count_only=F(1,2)+F(1,4)
    assert count_only==F(3,4)
    return {"sizes":[1,2,3,4],"feasible_cases":cases,"reflection_pairs":pairs,"H_2":0,"count_only_F_2":str(count_only)}
def phi(s,b):
    q,a=s
    active=[i for i in range(3) if q[(i+1)%3]!=q[(i+2)%3]]
    c=next(i for i in active if i!=a) if b else a
    q=list(q);q[c]^=1
    return tuple(q),c
def v(s):
    q,a=s
    return tuple(((-1)**q[(a+1)%3]) if i==a else 0 for i in range(3))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def corrector():
    states=[(q,a) for q in product(range(2),repeat=3) for a in range(3) if q[(a+1)%3]!=q[(a+2)%3]]
    def k(s):return tuple(x-y-z for x,y,z in zip(v(s),v(phi(s,1)),v(phi(phi(s,1),1))))
    def h(s,p):
        V=v(s);W=v(phi(phi(s,1),1));CV=tuple((4*x-sum(V))/F(2) for x in V)
        return tuple(c/p+w-2*x for c,w,x in zip(CV,W,V))
    assert len(states)==12
    checks=0
    for p in [F(1,4),F(1,2),F(2,3),F(3,4)]:
        for s in states:
            assert all(abs(x)==1 for x in k(s))
            other=next(t for t in states if t[0]==s[0] and t[1]!=s[1])
            assert k(s)==neg(k(other))
            for b in range(2):
                ns=phi(s,b);xi=tuple(x+y-z for x,y,z in zip(v(ns),h(ns,p),h(s,p)))
                assert xi==tuple(x*(1-b/p) for x in k(s));checks+=1
    covariance=[[sum(k(s)[i]*k(s)[j] for s in states)/F(12) for j in range(3)] for i in range(3)]
    assert covariance==[[F(1) if i==j else -F(1,3) for j in range(3)] for i in range(3)]
    assert sum(covariance[0])==F(1,3)
    diff=[1,-1,0];assert [sum(covariance[i][j]*diff[j] for j in range(3)) for i in range(3)]==[F(4,3),-F(4,3),0]
    return {"states":12,"increment_checks":checks,"covariance":[[str(x) for x in r] for r in covariance],"eigenvalue_proportions":[4,4,1],"quenched_covariance_claim":False}
BONDS={(0,0,0):{1,2},(1,0,0):{1,2},(0,0,1):{1,2,3},(1,0,1):{1},(0,1,0):{1,2},(1,1,0):{3},(0,1,1):{2},(1,1,1):{1}}
def shift(u,d):
    z=list(u);z[abs(d)-1]+=1 if d>0 else -1
    return tuple(z)
def opened(u,d):
    base=u if d>0 else shift(u,d)
    return abs(d) in BONDS[tuple(x%2 for x in base)]
def order(u):return (-3,1,-2,3,-1,2) if sum(u)%2==0 else (-3,2,-1,3,-2,1)
def successor(s):
    u,k=s;d=order(u)[k]
    if not opened(u,d):return u,(k+1)%6
    z=shift(u,d);j=order(z).index(-d)
    return z,(j+1)%6
def periodic():
    s=((0,0,0),0);states=[];start=s
    for _ in range(48):
        u,k=s;states.append(6*(4*(u[0]%2)+2*(u[1]%2)+(u[2]%2))+k);s=successor(s)
    printed=[0,10,18,19,20,8,32,33,34,6,7,21,22,42,40,12,13,3,4,24,25,39,43,44,45,46,47,23,11,35,30,31,9,1,27,28,29,5,17,41,36,37,38,26,2,14,15,16]
    assert states==printed and set(states)==set(range(48)) and s==start
    endpoints=[]
    for ds in [[1,1],[2,2],[1,2,3,1,2,3]]:
        u=(0,0,0)
        for d in ds:assert opened(u,d);u=shift(u,d)
        endpoints.append(u)
    assert endpoints==[(2,0,0),(0,2,0),(2,2,2)]
    reached={(0,0,0)};queue=list(reached)
    while queue:
        u=queue.pop()
        for d in [-3,-2,-1,1,2,3]:
            if opened(u,d):
                w=tuple(x%2 for x in shift(u,d))
                if w not in reached:reached.add(w);queue.append(w)
    assert len(reached)==8 and sum(len(x) for x in BONDS.values())==13
    return {"periodic_port_states":48,"exact_printed_cycle":True,"unwrapped_displacement":[0,0,0],"connected_quotient_vertices":8,"translation_paths":[list(x) for x in endpoints],"open_positive_bonds":13}
def main():
    result={"schema":"SeptemberFiniteGuardControls-v1","phase":"PhaseFZ","boundary":boundary(),"corrector":corrector(),"periodic":periodic(),"authority":"exact finite fixtures only; no iid escape, Monte Carlo or infinite-volume verification","automatic_promotions":0,"native_checker_calls":0}
    print(json.dumps(result,indent=2))
if __name__=="__main__":main()

