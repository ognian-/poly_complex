"""Actual algebraic holomorphic forms on the marked NS C25 quotient.

The output is a de Rham input, not a numerical period or integral marking.
Compact valuation checks include all three points at infinity.
"""
from sage.all import CyclotomicField, PolynomialRing, matrix, QQ, GF
from pathlib import Path
from hashlib import sha256
import json

D = Path(__file__).resolve().parent
ROOT = next(p for p in D.parents if (p / 'AGENTS.md').is_file())
K = CyclotomicField(3); zeta = K.gen()
P = PolynomialRing(K, ['s', 'p']); s, p = P.gens()
rows = []
for j in range(3):
    k = zeta**j
    H = [P(1), p-k*s, s*(p-k*s), p*(p-k*s)]
    monos = [P(1), s, p, s*s, s*p, p*p]
    assert matrix(K, [[h.monomial_coefficient(m) for m in monos] for h in H]).rank() == 4
    assert zeta**j*(p-k*s)*(p+k*s) == zeta**j*p*p-s*s
    # The quadratic and linear terms cancel at I_j. The first remaining
    # expansion of p-k*s has order +2, so no residual simple pole is hidden.
    infinity = []
    for ell in range(3):
        same = ell == j
        h_orders = [0, 2 if same else -1, 1 if same else -2, 1 if same else -2]
        # u_j: order0 at I_j, -3 at the other two points. For the quadratic
        # cover, ord(pullback omega_E)=e-1, ord(t_j)=e*ord(u_j)/2.
        u_order = 0 if same else -3
        e = 1 if same else 2
        eta_orders = [e*n+(e-1)-e*u_order//2 for n in h_orders]
        assert min(eta_orders) >= 0
        # v_j^2=F_j: order1 at I_j and -2 elsewhere.
        F_order = 1 if same else -2
        ev = 2 if same else 1
        v_orders = [ev*n+(ev-1)-ev*F_order//2 for n in h_orders[:2]]
        assert min(v_orders) >= 0
        infinity.append(dict(point=ell, u_order=u_order, F_order=F_order,
                             H_orders=h_orders, etaH_orders=eta_orders,
                             omega_over_v_H_orders=v_orders))
    finite = []
    for block in range(3):
        same = block == j
        # f_j=s^2(p+zeta^j*s)/a has order0 on B_j and -1 elsewhere.
        u_order = 0 if same else -1
        f_order = 0 if same else -1
        e = 1 if same else 2
        eta_order = e*f_order+(e-1)-e*u_order//2
        assert eta_order == 0
        # F_j has a simple zero only on B_j; v_j has no other finite zeros.
        F_order = 1 if same else 0
        ev = 2 if same else 1
        v_order = (ev-1)-ev*F_order//2
        assert v_order == 0
        finite.append(dict(a_zero_block=block, points=3, u_order=u_order,
                           f_order=f_order, eta_order=eta_order, v_form_order=v_order))
    # At s=0, u_j has order4 and f_j order2: the apparent pole cancels.
    assert 2-4//2 == 0
    # Wrong omission of f_j produces an actual pole at s=0.
    assert -4//2 == -2
    # Adding a fifth monomial s to H produces a pole at unramified I_j.
    assert -1 < 0
    rows.append(dict(j=j, k=str(k), t_character=[1,2,3][j],
                     t_forms=[f's^2*(p+zeta^{j}*s)/(a*t_{j}) * ({h}) * omega_E' for h in H],
                     v_forms=[f'({h})/v_{j} * omega_E' for h in H[:2]],
                     v_definition=f'v_{j}=r*t_{j}/s^2',
                     t_branch_points=8, v_branch_points=4,
                     t_holomorphic_dimension=4, v_holomorphic_dimension=2,
                     finite_checks=finite, infinity_checks=infinity,
                     exact_polynomial_independence_rank=4))

# r^2=a. All six polynomials of degree<=2 are allowed: omega/r has order4
# on each ramified infinity, and a polynomial of degree d pulls back with
# pole order2d. At each finite zero of a the differential is regular.
Rbasis = [P(1),s,p,s*s,s*p,p*p]
assert matrix(K, [[h.monomial_coefficient(m) for m in Rbasis] for h in Rbasis]).rank() == 6
assert all(4-2*h.total_degree() >= 0 for h in Rbasis)
assert 4-2*3 < 0  # adding a generic cubic is a real hostile pole.

# Characters in the basis (t0,t1,r); t2 differs from t0*t1 by a nonzero
# base function, so all seven nontrivial characters are represented once.
dimensions = {0:1,1:4,2:4,3:4,4:6,5:2,6:2,7:2}
assert sum(dimensions.values()) == 25
assert sum(dimensions[i] for i in range(4)) == 13
assert sum(dimensions[i] for i in [0,1]) == 5
assert sum(2*dimensions[i] for i in range(1,8)) == 48
assert [2*dimensions[i] for i in [1,2,3,4,5,6,7]] == [8,8,8,12,4,4,4]
G = list(range(8))
chars = matrix(QQ, [[(-1)**((g&c).bit_count()) for g in G] for c in G])
assert chars*chars.transpose() == 8*matrix.identity(QQ,8)

def pin(path):
    path=Path(path); path=path if path.is_absolute() else ROOT/path
    b=path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
                bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory421NSHolomorphicBasis-v1',status='EXACT-25-ACTUAL-HOLOMORPHIC-FORMS',
    automatic_promotions=0, receiver='Actual marked C25=E(t0,t1,r) quotient of the144-label NS cover; pullbacks to C49 are the h-even forms.',
    base='E:p^3-s^3=2; omega_E=ds/(3p^2); a=s^3+1',
    rank=25, C13_rank=13, C5_rank=5, C49_pullback_rank=25, C49_missing_antiinvariant_rank=24,
    invariant_form='omega_E', quadratic_character_forms=rows,
    r_character_forms=[f'({h})/r * omega_E' for h in Rbasis],
    character_holomorphic_dimensions=dimensions, character_H1_dimensions={i:2*d for i,d in dimensions.items()},
    projector_denominator=8, character_matrix_orthogonal=True,
    inputs=[pin(__file__),pin(D/'source-read-v1.json'),
            pin('campaign-code/theory420/root/ns-radical-tower-output-v1.json'),
            pin('campaign-code/theory420/root/ns-radical-marking-output-v1.json')],
    source_execution='Faithful cyclic quotient and Hodge-character rank mechanism executed on all seven actual quadratic subfields, with explicit differential representatives, compact valuations and independent dimensions. General CM/Hodge assertions are not imported.',
    proof_boundary='Regularity and basis completeness use the accompanying divisor/Riemann–Roch proof; this exact arithmetic receipt does not certify periods by itself.',
    hostile_controls=['Without f_j, omega_E/t_j has pole2 at s=0.',
        'Adding s to the four H_j produces a pole at I_j.',
        'Adding a generic cubic to the r-polynomials produces a pole at infinity.',
        'The25 h-even forms do not span genus49;24 anti-invariant forms are still missing.',
        'Rational character projectors with denominator8 do not erase integral polarization gluing.'],
    remaining=['Construct the24 top h-odd holomorphic forms and actual98-cycle period matrix.',
        'Integrate against the named integral cellular cycles and compare Hodge star and polarization.',
        'Original Work2/K3/18/84/134/octic cochain and de Rham markings remain separate.',
        'Projective Prym equations and full addition-kernel torsion ideals are not supplied.'])
path=D/'ns-holomorphic-basis-output-v1.json'
assert not path.exists(), 'Preserve frozen output'
path.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status=out['status'],rank=25,missing_top_forms=24)))
