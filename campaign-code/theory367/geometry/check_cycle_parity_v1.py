#!/usr/bin/env python3
"""Exact polynomial/lattice checks around a written all-cycle RR argument.

Does not enumerate planes or claim to kernel-check Riemann--Roch.
"""
from pathlib import Path
import datetime
import hashlib
import json
import sympy as S

OWN = Path(__file__).resolve().parent
ROOT = OWN.parents[2]

def pin(p):
    p = Path(p)
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

h, c3E, c4E, square, degree, a, chi = S.symbols('h c3E c4E square degree a chi')
cubic_tangent = S.series((1+h)**6/(1+3*h), h, 0, 5).removeO().expand()
chern = [cubic_tangent.coeff(h, i) for i in range(5)]
assert chern == [1, 3, 6, 2, 9]
c1, c2, c3, c4 = [chern[i]*h**i for i in range(1, 5)]
todd = S.expand(1+c1/2+(c1*c1+c2)/12+c1*c2/24+(-c1**4+4*c1*c1*c2+3*c2*c2+c1*c3-c4)/720)
assert todd == 1+S.Rational(3,2)*h+S.Rational(5,4)*h*h+S.Rational(3,4)*h**3+S.Rational(1,3)*h**4

# Abstract rank0,c1=0 E has ch2=x, ch3=y, ch4=(x*x-2c4)/12.
# Record independent coefficients of z, h*y and h*h*x in RR.
twist = S.series(S.exp(h), h, 0, 5).removeO()
rr_twist_coeff = S.expand(twist*todd)
assert rr_twist_coeff.coeff(h, 1) == S.Rational(5,2)
assert rr_twist_coeff.coeff(h, 2) == S.Rational(13,4)
assert rr_twist_coeff.coeff(h,1)-todd.coeff(h,1) == 1
assert rr_twist_coeff.coeff(h,2)-todd.coeff(h,2) == 2
identity = square-2*c4E+18*a+15*degree-12*chi
parity_coefficients = {str(v):int(S.Poly(identity, square,c4E,a,degree,chi).coeff_monomial(v)) % 2 for v in [square,c4E,a,degree,chi]}
assert parity_coefficients == {'square':1,'c4E':0,'a':0,'degree':1,'chi':0}

input_p = ROOT/'campaign-code/theory359/corpus/hermitian-fourfold.json'
frobenius_p = ROOT/'campaign-code/theory366/geometry/hermitian-frobenius-receipt-v1.json'
old = json.loads(input_p.read_text())
frob = json.loads(frobenius_p.read_text())
G = S.Matrix(old['integral_intersection_gram'])
assert G.shape == (23,23) and G.det() == 4
assert G == G.T
one = S.ones(23,1)
h2 = G.inv()*one
assert all(v.q == 1 for v in h2)
assert (h2.T*G*h2)[0] == 3
assert all((int(G[i,i])-1) % 2 == 0 for i in range(23))
classes = frob['discriminant_half_classes']
assert len(classes) == 3
assert all(set(v) <= {0,1} and len(v) == 23 for v in classes)
assert [a^b for a,b in zip(classes[0], classes[1])] == classes[2]
assert (G.applyfunc(lambda v:int(v)%2)).rank() >= 21  # exact rank over F2 below
A = [[int(v)%2 for v in row] for row in G.tolist()]
rank = 0
for j in range(23):
    pivot = next((r for r in range(rank,23) if A[r][j]), None)
    if pivot is None: continue
    A[rank],A[pivot] = A[pivot],A[rank]
    for r in range(23):
        if r != rank and A[r][j]: A[r] = [u^v for u,v in zip(A[r],A[rank])]
    rank += 1
assert rank == 21
rows=[]
for i, word in enumerate(classes):
    w = S.Matrix(word)/2
    pairing = G*w
    assert all(v.q == 1 for v in pairing)
    sq, deg = (w.T*G*w)[0], (w.T*one)[0]
    assert sq.q == deg.q == 1
    assert int(sq-deg) % 2 == 1
    # For any l in Lambda, parity defect changes by
    # 2<w,l> + l*l - <h2,l>, each an even integer.
    rows.append(dict(class_label=i, representative_half_vector=word,
                     square=int(sq), h2_degree=int(deg), parity_defect=1,
                     pairings_integral=True, entire_coset_rejected=True))
assert {(r['square'],r['h2_degree']) for r in rows} == {(22,7),(12,5),(14,5)}
fixed = frob['fixed_nonzero_discriminant_classes']
assert len(fixed) == 1
assert (rows[fixed[0]]['square'],rows[fixed[0]]['h2_degree']) == (14,5)

receipt = dict(schema='Theory367AllCharacteristicCubic4ParityExactChecks-v1',
    created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), status='PASS',
    automatic_promotions=0, authority='exact polynomial and inherited-lattice arithmetic; full RR/support-to-K0 proof is written separately',
    receiver='smooth Hermitian cubic4 over algebraic closure F2; arbitrary integral codim2 algebraic cycles modulo numerical equivalence',
    tangent_chern_coefficients=[int(v) for v in chern], todd_coefficients=[str(todd.coeff(h,i)) for i in range(5)],
    rr_difference='chi(E(1))-chi(E)=a+2d; a integral',
    rr_integer_identity='12chi(E)=square-2deg(c4(E))+18a+15d',
    parity_identity='square congruent d mod2', polynomial_mod2_coefficients=parity_coefficients,
    inherited_gram_rank=23,inherited_gram_determinant=4, kernel_mod2_rank=2,
    h2_integral_coordinates=[int(v) for v in h2], all_half_cosets=rows,
    current_frobenius_fixed_coset=rows[fixed[0]],
    exact_hostiles=['all3 integral halfcosets have even square and odddegree',
                    'ambient dimension4 and smoothness are mandatory; singular329 reduction is a differentreceiver',
                    'rational Riemann-Roch arithmetic gives integer degreeparity, not an integralcohomology comparison'],
    necessary_input_pins=[pin(p) for p in [input_p,frobenius_p]], script=pin(Path(__file__)),
    no_old_plane_enumeration_replayed=True, formal_Lean_claim=False)
out=OWN/'cycle-parity-exact-receipt-v1.json'
serialized=json.dumps(receipt,indent=2)+'\n'
with out.open('x') as f: f.write(serialized)
print(json.dumps(dict(status=receipt['status'],coset_pairs=[(r['square'],r['h2_degree'])for r in rows],fixed_coset=receipt['current_frobenius_fixed_coset']['class_label'])))
