"""Independent ACTUAL diagonal-permutation graph algebra, not Betti matrices."""
from pathlib import Path
from itertools import product
from collections import defaultdict
import json
HERE=Path(__file__).resolve().parent
I=tuple(range(5));O=(0,0,0,0,0)
G=tuple(tuple(g)+(0,) for g in product(range(3),repeat=4))
def norm(g):return tuple((v-g[4])%3 for v in g)
def perm(p,g):
    out=[0]*5
    for i,v in enumerate(g):out[p[i]]=v
    return norm(out)
def sigma(i):
    p=list(I);p[0],p[i]=p[i],p[0];return tuple(p)
def pc(p,q):return tuple(p[q[i]] for i in range(5))
perms={pc(sigma(i),sigma(j)) for i,j in product(range(5),repeat=2)}
action={(p,g):perm(p,g) for p in perms for g in G}
pp={(p,q):pc(p,q) for p in perms for q in perms}
sumtable={(g,h):norm(tuple(a+b for a,b in zip(g,h))) for g in G for h in G}
def mul(a,b):
    out=defaultdict(int)
    for (g,p),c in a.items():
        for (h,q),d in b.items():out[sumtable[g,action[p,h]],pp[p,q]]+=c*d
    return {k:v for k,v in out.items() if v}
def scale(a,c):return {k:v*c for k,v in a.items() if v*c}
def add(a,b):
    out=dict(a)
    for k,v in b.items():out[k]=out.get(k,0)+v
    return {k:v for k,v in out.items() if v}
E={};R={}
rho0=(1,0,0,0,0)
for i,j in product(range(5),repeat=2):
    p=sigma(i);q=pc(p,sigma(j));EE={};RR={}
    for g in G:
        w=2 if (2*g[0]+sum(g[1:]))%3==0 else -1
        EE[perm(p,g),q]=w
        RR[perm(p,sumtable[g,rho0]),q]=w
    E[i,j]=EE;R[i,j]=RR
counts=dict(E_products=0,left_CM_products=0,right_CM_products=0,CM_products=0,transpose_controls=0)
for i,j,k,l in product(range(5),repeat=4):
    targetE=scale(E[i,l],81) if j==k else {}
    targetR=scale(R[i,l],81) if j==k else {}
    assert mul(E[i,j],E[k,l])==targetE
    assert mul(R[i,j],E[k,l])==targetR
    assert mul(E[i,j],R[k,l])==targetR
    assert mul(R[i,j],R[k,l])==(scale(add(E[i,l],R[i,l]),-81) if j==k else {})
    for key in ['E_products','left_CM_products','right_CM_products','CM_products']:counts[key]+=1
def inverse(key):
    g,p=key;pinv=tuple(p.index(i) for i in range(5))
    return perm(pinv,norm(tuple(-v for v in g))),pinv
for i,j in product(range(5),repeat=2):
    assert {inverse(k):v for k,v in E[i,j].items()}==E[j,i]
    assert {inverse(k):v for k,v in R[i,j].items()}==scale(add(E[j,i],R[j,i]),-1)
    counts['transpose_controls']+=2
out=dict(schema='Theory364IndependentActualGraphComposition-v1',status='PASS',automatic_promotions=0,counts=counts,actual_carrier='Fermat X: sum Z_i^3=0',coefficient_scaling='integer numerators over81; products have denominator6561, expected classes scaled81',graph_group='actual (mu3)^5/diagonal semidirect coordinate permutations S5',pi_sandwich='physical exact hyperplane Chow invariance reviewed separately, never replaced by Betti matrices',author_code_executed=False,native_checker_calls=0)
(HERE/'actual-graph-composition-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS actual formal graph identities',counts)
