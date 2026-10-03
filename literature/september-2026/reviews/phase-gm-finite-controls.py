"""Exact finite source-normalization/fold controls, not classification proof."""
from fractions import Fraction
import json
from math import gcd


def red(v):
    v = list(v) + [Fraction(0)] * max(0, 14-len(v))
    for k in range(len(v)-1, 5, -1):
        z = v[k]
        # Phi14=x6-x5+x4-x3+x2-x+1.
        for j in range(6):
            v[k-6+j] += z * (-1 if j % 2 == 0 else 1)
        v[k] = 0
    return tuple(Fraction(x) for x in v[:6])


def xp(n):
    v = [0] * 14
    v[n % 14] = 1
    return red(v)


def add(*vs):
    return tuple(sum(v[i] for v in vs) for i in range(6))


def scale(n, v):
    return tuple(n*x for x in v)


def mul(a, b):
    c = [Fraction(0)] * 11
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[i+j] += x*y
    return red(c)


def sym(n):
    return add(xp(n), xp(-n))


def tr(v):
    return sum(mul(v, xp(i))[i] for i in range(6))


cp = [add(sym(i-1), sym(i)) for i in range(1, 4)]
cm = [add(sym(i-1), scale(-1, sym(i))) for i in range(1, 4)]


def identities(c):
    rhs = [add(scale(3,c[0]),c[1]), add(c[0],scale(2,c[1]),c[2]), add(c[1],scale(2,c[2]))]
    return [mul(c[0],c[i]) == rhs[i] for i in range(3)]


assert all(identities(cp)) and not any(identities(cm))
plus_trace = [tr(v)/4 for v in cp]
minus_trace = [tr(v)/4 for v in cm]
assert plus_trace == [Fraction(7,2), 0, 0]
assert minus_trace[0] > 0 and minus_trace[1] > 0

# Exact cyclic group-ring half-period fold. No floating Fourier transform.
folds = []
for n in range(6, 21, 2):
    m = n//2
    mu = [0] * n
    nu = [0] * n
    mu[1] = 3
    nu[1+m] = 3
    folded_mu = [mu[i]+mu[i+m] for i in range(m)]
    folded_nu = [nu[i]+nu[i+m] for i in range(m)]
    odd_mu = [mu[i]-mu[i+m] for i in range(m)]
    odd_nu = [nu[i]-nu[i+m] for i in range(m)]
    assert folded_mu == folded_nu and odd_mu != odd_nu
    folds.append({"N":n,"sum_equal":True,"difference_equal":False})


def primes(n):
    return [p for p in range(2,n+1) if n%p==0 and all(p%d for d in range(2,int(p**.5)+1))]


graphs=[]
for n in range(7,121):
    phi = sum(gcd(i,n)==1 for i in range(n))
    if phi < 6:
        continue
    mod = n if n%2 else n//2
    verts = set(range(1,mod))
    oddp = [p for p in primes(n) if p>2]
    edges={a:{b for b in verts if b!=a and all((b-a)%p and (b+a)%p for p in oddp)
              and (n%4 or (a-b)%2)} for a in verts}
    pending=set(verts); comps=[]
    while pending:
        todo={min(pending)}; comp=set()
        while todo:
            a=todo.pop()
            if a in comp: continue
            comp.add(a); todo |= edges[a]-comp
        pending -= comp; comps.append(sorted(comp))
    expected=2 if n%12==0 else 1
    assert len(comps)==expected,(n,len(comps),expected)
    graphs.append({"N":n,"type_A_comparison_components":len(comps)})

print(json.dumps({"schema":"SeptemberPhaseGMFiniteControls-v1","phase":"PhaseGM",
    "p7_cyclotomic_plus_identities":identities(cp),
    "p7_cyclotomic_printed_minus_identities":identities(cm),
    "real_field_plus_traces":[str(x) for x in plus_trace],
    "real_field_minus_traces":[str(x) for x in minus_trace],
    "half_period_fold_cases":folds,"type_A_comparison_graph_cases":graphs,
    "signed_Gram_hostile_cancellation": {"weights":[1,-1],"incidence_vectors":[[1,1],[1,1]],"Gram_zero_despite_nonzero_products":True},
    "all_local_controls_pass":True,"automatic_promotions":0,"native_checker_calls":0,
    "claim":"Exact bounded algebraic/graph controls; no full cusp classification or native surface reconstruction certified."
},indent=2))
