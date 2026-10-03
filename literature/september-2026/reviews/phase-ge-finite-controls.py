"""PhaseGE finite checks; not certification of the ten source theorems."""
from fractions import Fraction as F
from itertools import product, combinations, permutations
import json, math

p=3
zero=(0,0,0)
vectors=list(product(range(p), repeat=3))
def add(a,b): return tuple((x+y)%p for x,y in zip(a,b))
def bracket(a,b): return (0,0,(a[0]*b[1]-a[1]*b[0])%p)
def span(basis):
    return frozenset(tuple(sum(t[j]*basis[j][i] for j in range(len(basis)))%p
                           for i in range(3))
                     for t in product(range(p),repeat=len(basis)))
subs={frozenset([zero]),frozenset(vectors)}
for v in vectors:
    subs.add(span([v]))
for v,w in combinations(vectors,2):
    s=span([v,w])
    if all(bracket(a,b) in s for a in s for b in s): subs.add(s)
subs=sorted(subs,key=lambda s:(len(s),sorted(s)))
assert len(subs)==19
fibers={s:0 for s in subs}
success=0
for a,b in product(subs,repeat=2):
    s=frozenset(add(x,y) for x in a for y in b)
    closed=all(bracket(x,y) in s for x in s for y in s)
    if closed:
        assert s in fibers
        fibers[s]+=1;success+=1
assert success==253 and F(success,19**2)==F(253,361)
mu={}
for a in subs:
    for b in subs:
        if a<=b:
            mu[a,b]=1 if a==b else -sum(mu[a,c] for c in subs if a<=c<b)
cumulative={b:sum(fibers[a] for a in subs if a<=b) for b in subs}
for b in subs:
    assert sum(cumulative[a]*mu[a,b] for a in subs if a<=b)==fibers[b]
assert fibers[frozenset(vectors)]==121

routes=0
for m in range(1,80,2):
    if any(m%(d*d)==0 for d in range(2,10)):continue
    eta=(-1)**((m-1)//2)
    for sig,e in product((-1,1),(0,1)):
        d=sig*2**e*m;D=eta*m;delta=sig*2**e*eta
        assert delta*D==d and D%4==1 and delta in (-2,-1,1,2)
        routes+=1

def pmul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]^=x*y
    return out
frobenius_cases=0
for bits in product((0,1),repeat=6):
    fourth=pmul(pmul(bits,bits),pmul(bits,bits))
    expect=[0]*21
    for i,x in enumerate(bits):expect[4*i]=x
    assert fourth==expect
    frobenius_cases+=1

lifted=0
for n in range(2,7):
    for order in permutations(range(n)):
        cycle=[u for i in order for u in (("E",i),("O",i))]
        assert len(set(cycle))==2*n
        assert all(cycle[i][0]!=cycle[(i+1)%(2*n)][0] for i in range(2*n))
        lifted+=1
phi=[(F(0),F(0)),(F(1),F(0)),(F(0),F(1)),(F(0),F(0))]
gram=[[sum(x*y for x,y in zip(a,b)) for b in phi] for a in phi]
for c in product((-1,0,1),repeat=4):
    value=sum(F(c[i]*c[j])*gram[i][j] for i,j in product(range(4),repeat=2))
    image=sum(sum(c[i]*phi[i][k] for i in range(4))**2 for k in range(2))
    assert value==image and value>=0
assert phi[0]==phi[3]
dense_disjoint=math.exp(-2)
assert dense_disjoint>0
print(json.dumps({
    "schema":"SeptemberFiniteControls-v1","phase":"PhaseGE",
    "passed":True,"heisenberg_subspaces":len(subs),"ordered_pairs":361,
    "success":success,"sd":"253/361","top_sum_fiber":121,
    "mobius_reconstructed_fibers":len(subs),"four_base_routes":routes,
    "frobenius_cases":frobenius_cases,"alternating_cycle_lifts":lifted,
    "exact_linear_pullback_quadratic_forms":81,
    "numerical_disjoint_feature_rbf":dense_disjoint,
    "scope":"Finite fixtures and hostile distinctions, not source theorem certification.",
    "automatic_promotions":0,"native_checker_calls":0
},indent=2))

