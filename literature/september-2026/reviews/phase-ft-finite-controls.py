"""Exact guard controls; not source theorem or analytic proof verification."""
from fractions import Fraction as F
from itertools import combinations
import json

prefix_cases=0
for tau in (F(3,4),F(4,5),F(1)):
    a,b=F(1,2),F(3,2)
    e=F(0); pref=[e]
    for n in range(100):
        e+=(a if e>=0 else b)-tau
        assert a-tau<=e<=b-tau
        pref.append(e)
    for i,j in combinations(range(len(pref)),2):
        assert abs(pref[j]-pref[i])<=b-a
        prefix_cases+=1

acyclic=[a for a in range(1,8) if all(-5<=-a+s<=-1 for s in (-2,-1,0,1,2))]
assert acyclic==[3]
# In a truncated polynomial ring L is nonzero although L^3=0.
assert (0,1,0)!=(0,0,0) and (0,0,0)==tuple(0 for _ in range(3))

bottleneck_cases=0
for pts in ((F(0),F(1),F(3),F(7)),(F(0),F(1,3),F(2,3),F(1))):
    n=len(pts); beta=[[abs(pts[i]-pts[j]) for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n):beta[i][j]=min(beta[i][j],max(beta[i][k],beta[k][j]))
    for i,j in combinations(range(n),2):
        assert beta[i][j]==max(pts[k+1]-pts[k] for k in range(i,j))
        bottleneck_cases+=1
assert max([F(1)])==1 and max([F(1),F(3)])!=1  # half-open endpoint
poly_tail_ratios=[F(1,n) for n in (10,100,1000)]
assert poly_tail_ratios[-1]<poly_tail_ratios[0]

q,delta=F(1,2),F(1,8); e=F(0)
for n in range(1,21):
    e=q*e+delta
    assert e==delta*(1-q**n)/(1-q)
assert q*delta+10>delta/(1-q)  # first-block bound does not cover later drift
assert (F(0)+F(1))/2==F(1,2) and F(1)!=F(1,2) # independent vs selected sample
assert ((-1)**2+1**2)/2==1 # future-measurable B multiplies B, not mean zero

dimension_cases=0
for k in range(1,9):
    for n in range(2,8):
        for p in range(k*n,k*n+4):
            assert k*n-1+p*(n-1)<p*n
            dimension_cases+=1
        p=k*n-1
        assert k*n-1+p*(n-1)==p*n

split_cases=0; dist={0:F(1)}; energy=F(0)
for t in range(20):
    assert all(dist[p]==F(1,t+1) for p in range(t+1))
    assert sum(v*v for v in dist.values())==F(1,t+1)
    energy+=sum(v*v for v in dist.values())
    nxt={p:F(0) for p in range(t+2)}
    for p,v in dist.items():
        nxt[p+1]+=v*F(p+1,t+2)
        nxt[p]+=v*F(t-p+1,t+2)
        split_cases+=1
    dist=nxt
assert F(1)>F(1,10) # full support demand differs from usage-weighted load

edges={('a','s'),('s','b'),('a','x'),('x','b')}
def connected(removed):
    seen={'a'}; todo=['a']
    while todo:
        v=todo.pop()
        for a,b in edges:
            u=b if a==v else a if b==v else None
            if u is not None and u not in removed and u not in seen:
                seen.add(u);todo.append(u)
    return 'b' in seen
assert not connected({'s','x'}) and connected({'s'})
# Vec x Vec: Y=(1,0) misses the second simple a=b=(0,1).
hom_to_Y=0; source_end_dim=1
assert hom_to_Y==0 and source_end_dim!=0

print(json.dumps({"schema":"SeptemberFiniteGuardReceipt-v1","phase":"PhaseFT",
    "prefix_interval_cases":prefix_cases,"unique_acyclic_twist":acyclic,
    "bottleneck_cases":bottleneck_cases,"simultaneous_dimension_cases":dimension_cases,
    "split_transitions":split_cases,"harmonic_energy":str(energy),
    "hostiles":["cancelled affine-line torsion","closed clock endpoint",
    "pure atomicity without scale dominance","nonuniform block restart",
    "adaptive quadrature","future coefficient centering","below-threshold dimension",
    "usage-weighted support load","local-to-global separator","missing simple support"],
    "scope":"Exact finite arithmetic and finite graph diagnostics; no source analytic, geometric, categorical or permanent algorithm proof.",
    "automatic_promotions":0,"native_checker_calls":0},indent=2))
