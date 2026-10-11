"""Finite hostile controls for the written common-field EML argument."""
from pathlib import Path
from hashlib import sha256
import json

O = Path(__file__).resolve().parent
R = O.parents[3]

def f(t):
    return t**3 + t + 1

rows = []
prior = None
for n in range(1, 9):
    m = 3**n
    inverse = [-1] * m
    for t in range(m):
        b = f(t) % m
        assert inverse[b] == -1
        inverse[b] = t
    assert all(t >= 0 for t in inverse)
    assert all(t % 3 == (2*b + 1) % 3 for b, t in enumerate(inverse))
    compatible = prior is None or all(t % (m//3) == prior[b % (m//3)]
                                     for b, t in enumerate(inverse))
    assert compatible
    rows.append(dict(exponent=n, modulus=m, all_residues=m,
                     bijective=True, affine_inverse_residue=True,
                     compatible_previous_lifts=compatible,
                     inverse_table_sha256=sha256(json.dumps(inverse).encode()).hexdigest()))
    prior = inverse

points = [(x, y) for x in range(3) for y in range(3)]
x = tuple(a for a, b in points)
y = tuple(b for a, b in points)
one = (1,) * 9
clone = {x, y, one}
while True:
    old = set(clone)
    for a in old:
        clone.add(tuple(-v % 3 for v in a))
        clone.add(tuple((2*v + 1) % 3 for v in a))  # f and its inverse
        for b in old:
            clone.add(tuple((u+v) % 3 for u, v in zip(a, b)))
    if clone == old:
        break
affine = {tuple((a*u+b*v+c) % 3 for u, v in points)
          for a in range(3) for b in range(3) for c in range(3)}
product = tuple(a*b % 3 for a, b in points)
assert clone == affine and len(clone) == 27 and product not in clone
assert all((a[4] - a[3] - a[1] + a[0]) % 3 == 0 for a in clone)
assert (product[4] - product[3] - product[1] + product[0]) % 3 == 1
assert tuple(12*a*b % 3 for a, b in points) in clone

receipt = dict(status='PASS', automatic_promotions=0,
               authority='Finite controls; common real-field embedding is a written proof',
               all_hensel_inverse_residues=rows,
               binary_clone_size=27, exact_affine_clone=True,
               unscaled_product_rejected=True, scaled12_product_not_excluded=True,
               root_adjudicated=False,
               guard='Only constants generated from1 and f/f-inverse, plus/minus; no macro inverse or division')
(O/'finite-checks-v1.json').write_text(json.dumps(receipt, indent=2, sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS', total_residue_cases=sum(r['all_residues'] for r in rows),
                     binary_clone_size=27)))
