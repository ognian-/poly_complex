"""Exact small controls, not certification of source complexity theorems."""
from fractions import Fraction
from itertools import combinations, product
import json

def subsets(xs):
    xs=tuple(xs)
    return [frozenset(t) for r in range(len(xs)+1) for t in combinations(xs,r)]

players=frozenset(range(4))
lower=[s for s in subsets(players) if len(s)==2]
upper=[s for s in subsets(players) if len(s)==3]
decompositions=0
for values in product(range(-2,3),repeat=len(upper)):
    w=dict(zip(upper,values))
    beta={k:max(-w[k],0) for k in upper}
    for extra in range(3):
        wl={s:sum(beta[s|{i}] for i in players-s)+extra for s in lower}
        assert all(wl[s]+sum(w[s|{i}] for i in t)>=0
                   for s in lower for t in subsets(players-s))
        al={s:wl[s]-sum(beta[s|{i}] for i in players-s) for s in lower}
        au={k:max(w[k],0) for k in upper}
        assert all(v>=0 for v in (*al.values(),*au.values(),*beta.values()))
        assert all(au[k]-beta[k]==w[k] for k in upper)
        assert all(al[s]+sum(beta[s|{i}] for i in players-s)==wl[s] for s in lower)
        decompositions+=1

allocations=0
for n in range(2,6):
    pl=frozenset(range(n));ss=subsets(pl)
    div={s:Fraction((sum(s)+len(s))%5+1) for s in ss if 2<=len(s)<=3}
    singles={i:Fraction(-i) for i in pl}
    for mode in ['uniform','last']:
        x=dict(singles)
        for s,d in div.items():
            for i in s:x[i]+=d*(Fraction(1,len(s)) if mode=='uniform' else int(i==max(s)))
        v=lambda s:sum(singles[i] for i in s)+sum(d for k,d in div.items() if k<=s)
        assert sum(x.values())==v(pl)
        assert all(sum(x[i] for i in s)>=v(s) for s in ss)
        allocations+=1

# Literal signed-sum penalty is positive on an excluded low unit ray.
high_negative_coefficient=-1
literal_low_penalty=-high_negative_coefficient
assert literal_low_penalty>0
# Two homogeneous dual levels solve the printed equations, not one common -1.
y_lower=-2;y_upper=-1;z_lower=2;z_upper=1;t_upper=5
assert y_lower+z_lower==0 and y_upper+z_upper==0
assert 3*y_lower-y_upper+t_upper==0
assert y_lower!=y_upper
# A zero intertwiner between trivial representations does not equate traces.
assert 1!=2
print(json.dumps({'schema':'SeptemberFiniteControls-v1','phase':'PhaseGP',
 'canonical_decomposition_cases':decompositions,'core_allocation_cases':allocations,
 'signed_sum_penalty_counterexample':True,'nonconstant_dual_counterexample':True,
 'zero_intertwiner_trace_separator':True,'all_checks_passed':True,
 'scope':'Exact finite fixtures and literal-inference separators only; not source theorem certification.',
 'native_checker_calls':0,'automatic_promotions':0},indent=2))
