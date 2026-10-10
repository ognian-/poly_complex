"""Independent quotient-ring reconstruction of the new marked CM15 target."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations, permutations
from math import gcd, comb
import json

ROOT = Path(__file__).resolve().parents[3]
SOURCE = 'campaign-code/theory370/geometry/composite15-rational-Hodge-target-v1.json'
raw = (ROOT / SOURCE).read_bytes()
candidate = json.loads(raw)

# Phi_15(t)=t^8-t^7+t^5-t^4+t^3-t+1. Work in Z[t]/Phi_15,
# computing every Galois image of every determinant before reading its value.
phi = [1, -1, 0, 1, -1, 1, 0, -1, 1]
units = [u for u in range(1, 15) if gcd(u, 15) == 1]
labels = [1, 7, 10, 12]
perms = [(p, (-1) ** sum(p[i] > p[j] for i in range(4) for j in range(i+1, 4)))
         for p in permutations(range(4))]

def reduce_coefficients(a):
    a = a[:]
    while len(a) > 8:
        degree = len(a)-1
        lead = a.pop()
        for j in range(8):
            a[degree-8+j] -= lead*phi[j]
    return a+[0]*(8-len(a))

rows = []
for indices in combinations(range(14), 4):
    coefficients = [0]*15
    for u in units:
        for p, sign in perms:
            coefficients[(u*sum(labels[i]*indices[p[i]] for i in range(4))) % 15] += sign
    reduced = reduce_coefficients(coefficients)
    assert reduced[1:] == [0]*7, (indices, reduced)
    if reduced[0]:
        rows.append({'dual_cycle_indices': list(indices),
                     'Galois_trace_coefficient': reduced[0]})
divisor = gcd(*(abs(r['Galois_trace_coefficient']) for r in rows))
for r in rows:
    r['primitive_coefficient'] = r['Galois_trace_coefficient']//divisor
assert divisor == 15 and len(rows) == 396
assert rows == candidate['primitive_integral_Hodge_vector']
assert gcd(*(abs(r['primitive_coefficient']) for r in rows)) == 1
supports = [sorted((u*a) % 15 for a in labels) for u in units]
assert len({tuple(s) for s in supports}) == 8
assert all(not any(15-a in s for a in s) for s in supports)

# Independent convolution of the full five-pair invariant exterior algebra.
dimensions = {}
for n in range(1, 5):
    polynomial = [1]
    pair = [comb(n,k)**2 for k in range(n+1)]
    for _ in range(5):
        product = [0]*(len(polynomial)+n)
        for i,a in enumerate(polynomial):
            for j,b in enumerate(pair):
                product[i+j] += a*b
        polynomial = product
    dimensions[str(n)] = polynomial
geometry = json.loads((ROOT/'campaign-code/theory370/geometry/cm-character-kernel-exact-v1.json').read_bytes())
stored = geometry['all_power_Hodge_degree_dimensions']
assert dimensions == stored
out = dict(schema='Theory370IndependentCM15Reconstruction-v1',status='PASS',
    candidate=dict(path=SOURCE,bytes=len(raw),sha256=sha256(raw).hexdigest()),
    method='All Galois images of determinant expansion in Z[t]/Phi15; no Ramanujan trace lookup',
    subsets_checked=comb(14,4),nonzero_coefficients=len(rows),trace_gcd=divisor,
    first_primitive_coefficient=rows[0],eight_nonpair_supports=supports,
    all_power_CM11_Hodge_dimension_polynomials=dimensions,
    comparison_to_stored_dimension_polynomials='PASS',
    actual_algebraic_cycle_supplied=False,native_port=False,automatic_promotions=0)
path=ROOT/'campaign-code/theory370/root/independent-cm15-reconstruction-v1.json'
path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','subsets':1001,'nonzero':396,'gcd':15,
                  'CM11_A4_Hodge_H4_dimension':dimensions['4'][2],
                  'stored_dimension_layout':stored}))
