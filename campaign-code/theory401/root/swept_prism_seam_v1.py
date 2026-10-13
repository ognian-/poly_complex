"""Exact signed prism, compensated metric and fixed-period seam controls."""
from collections import Counter
from fractions import Fraction as Q
from pathlib import Path
import json


def boundary(chain):
    out = Counter()
    for simplex, coefficient in chain.items():
        if len(simplex) <= 1:
            continue
        for i in range(len(simplex)):
            out[simplex[:i]+simplex[i+1:]] += coefficient*(-1)**i
    return Counter({s: c for s, c in out.items() if c})


def prism(simplex):
    return Counter({tuple((v, 0) for v in simplex[:i+1])+
                    tuple((v, 1) for v in simplex[i:]): (-1)**i
                    for i in range(len(simplex))})


rows = []
for n in range(4):
    simplex = tuple(range(n+1))
    lhs = boundary(prism(simplex))
    for face, coefficient in boundary(Counter({simplex: 1})).items():
        for part, sign in prism(face).items():
            lhs[part] += coefficient*sign
    lhs = {s: c for s, c in lhs.items() if c}
    rhs = {tuple((v, 1) for v in simplex): 1,
           tuple((v, 0) for v in simplex): -1}
    assert lhs == rhs
    assert all(len(part) == n+2 for part in prism(simplex))
    rows.append({"degree": n, "prism_simplices": n+1,
                 "boundary_plus_prism_boundary_equals_endpoint_difference": True,
                 "chain": [[list(s), c] for s, c in prism(simplex).items()]})

samples = []
for u in [Q(0), Q(1,4), Q(1,2), Q(3,4), Q(1)]:
    a, b = 1+u, 1-u/2
    c = 1/(a*b)
    assert a*b*c == 1
    assert Q(8,9) <= c <= 1
    g = [a*a, b*b, c*c]
    energy = [1/x for x in g]
    assert all(Q(1,4) <= x <= 4 for x in energy)
    samples.append({"u": str(u), "D": list(map(str,[a,b,c])),
                    "metric": list(map(str,g)), "energy_tensor": list(map(str,energy)),
                    "fixed_Z3_period_lattice_preserved": all(x.denominator == 1 for x in [a,b,c])})
assert samples[2]['metric'] == ['9/4','9/16','64/81']
assert samples[2]['energy_tensor'] == ['4/9','16/9','81/64']
# On the fixed unit-period y seam, cos(2*pi*y) composed with D(1/2)
# has traces 1 and cos(3*pi/2)=0. A glued H1 function cannot have this jump.
out = {"schema": "Theory401SweptPrismSeamProbe-v1", "automatic_promotions": 0,
       "signed_prisms": rows, "exact_samples": samples,
       "all_parameter_proof": "a*b=1+u/2-u^2/2 lies in[1,9/8] on[0,1]; a in[1,2], b in[1/2,1]. Hence c in[8/9,1] and g^-1 lies between(1/4)I and4I.",
       "midpoint_periodic_trace_hostile": {"smooth_periodic_input": "cos(2*pi*y)",
           "lower_trace": "1", "upper_trace": "0", "jump": "1",
           "conclusion": "Local box pullback fails to define a periodic H1 receiver on the unchanged unit-period torus."},
       "normal_plate": "An input normal half-width h maps between8h/9 andh; determinant1 alone does not retain an independently specified collar.",
       "map": "Each abstract prism is composed with F(u,x)=diag(1+u,1-u/2,1/((1+u)(1-u/2)))x after the affine prism parameter map. The maps are rational smooth singular simplices, not inferred affine native cells.",
       "remaining": "Supply the actual original recorder isotopy, integral native cell addresses, collars and all periodic seams, normalized original operator state/core and physical clock. Changed moving boxes admit exact tensor pullback; fixed original periodic domain does not follow."}
target = Path(__file__).with_name('swept-prism-seam-output-v1.json')
assert not target.exists()
target.write_text(json.dumps(out,indent=2)+'\n')
print('PASS: all signed prisms degrees0..3; five exact metrics; fixed-period H1 seam hostile')
