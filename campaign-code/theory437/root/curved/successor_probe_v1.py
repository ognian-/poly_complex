"""Exact bounds for the specified cycle pair, not an ambient integral test."""
from pathlib import Path
import json, hashlib
from fractions import Fraction as Q
from math import gcd

R=Path(__file__).resolve().parents[4]
HERE=Path(__file__).resolve().parent
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
M=[[-8,-8],[8,-8]]
det=M[0][0]*M[1][1]-M[0][1]*M[1][0]
g=gcd(*[abs(x) for row in M for x in row])
inv=[[Q(M[1][1],det),Q(-M[0][1],det)],[Q(-M[1][0],det),Q(M[0][0],det)]]
assert det==128 and [g,det//g]==[8,16]
assert all(sum(M[i][k]*inv[k][j] for k in range(2))==int(i==j) for i in range(2) for j in range(2))
sheets=[[-8,8],[-8,-8],[8,-8],[8,8]]
assert [sum(v[j] for v in sheets) for j in range(2)]==[0,0]
# Two distinct notions of integrality are intentionally not conflated.
for p,q in [(1,0),(0,1),(3,5),(-2,7)]:
    coeff=[Q(q-p,16),Q(-p-q,16)]
    assert [sum(M[i][j]*coeff[j] for j in range(2)) for i in range(2)]==[p,q]
out=dict(schema='Theory437MovingSuccessorProbe-v1',status='PASS',automatic_promotions=0,
    input_proof=pin('campaign-code/theory437/root/curved/marked-cycle-derivation-v1.md'),
    coefficient_matrix=M,determinant=det,Smith=[g,det//g],inverse=[[str(x)for x in row]for row in inv],
    basis_target_unique_pair_denominator=16,central_sheet_vectors=sheets,unweighted_sheet_sum=[0,0],
    interpretation='The free Z-span of the two specified rational classes has index128 in Z v1+Z v2. This is coordinate arithmetic inside two named lattices of rational classes, not the integral Betti lattice. The unique expression using this pair needs denominator16 for either named basis vector.',
    guards=['The phase-ideal expansion still has proved basis bound16384. Its optimality among all algebraic cycles is not tested.',
      'The four central sheet classes sum to zero. This defeats their unweighted average as a nonzero representative, but does not identify an arithmetic Galois action or rule out descent.',
      'The actual integral Betti comparison, descent of the whole marked finite cover and singular/other-branch extension remain pending.'])
(HERE/'successor-probe-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS: exact pair index128, Smith8/16, central four-sheet sum0; ambient and descent claims withheld.')
