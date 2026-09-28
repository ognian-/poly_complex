"""Exact companions, not analytic/source proofs, for Theory298 native work.

No write, promotion, rationalization of integral periods, or corpus mutation.
"""
from fractions import Fraction as Q
import hashlib
import json
from pathlib import Path

import sympy as s
import theory296_coherence as c
import theory297_native as old


def work2_family(max_m=7):
    if type(max_m) is not int or max_m < 1:
        raise ValueError('positive integer family bound required')
    t, x, z, v, r = s.symbols('t x z v r')
    f = ((t+1)/(t-1))**2
    rows = []
    for m in range(1, max_m+1):
        # The literal graph equation, not an assumed symbol identity.
        polynomial = z*(x-v)**m-(x-v**m)*(x-1)**(m-1)
        assert s.expand(polynomial.subs(x, 0)-(-1)**m*v**m*(z-1)) == 0
        if m > 1:
            ratio = (x-v**m)*(x-1)**(m-1)/(x-v)**m
            assert s.cancel(ratio.subs(v, 1)) == 1
            assert s.limit(ratio, x, s.oo) == 1
            # At generic f the factors give exactly the stated divisor.
            assert s.cancel(ratio.subs(x, 0)) == 1
            assert s.Poly((t+1)**(2*m), t).degree() == 2*m
        faces = s.Matrix([[0, 0, 2*m, 0, 0, 0],
                          [0, 0, 0, 0, 2*m, 0],
                          [0, 0, 1, 1, 0, 0],
                          [0, 0, 0, 0, 1, 1],
                          [0, 0, 0, 1, 0, 1]])
        assert s.Matrix([[1, 1, -2*m, -2*m, 2*m]])*faces == s.zeros(1, 6)
        hostile = s.expand((r-1)*(2*r-1)**(2*m)-r)
        assert s.degree(hostile, r) == 2*m+1
        assert hostile.subs(r, 0) == hostile.subs(r, 1) == -1
        period = Q(m, 2) % 1
        rows.append({'m': m, 'normalized_all_faces_zero': True,
                     'surface_vertical_face_multiplicity': 2*m if m > 1 else None,
                     'period_mod_Z': str(period),
                     'class_order_from_written_chain_proof': 2 if m % 2 else 1,
                     'explicit_even_filler': not m % 2,
                     'raw_product_diagonal_degree': 2*m+1,
                     'raw_product_diagonal': str(hostile)})
    v = s.symbols('v', real=True)
    root = v+s.sqrt(1+v*v)
    assert s.simplify(root**2-2*v*root-1) == 0
    assert s.simplify(2*root-2*v) == 2*s.sqrt(1+v*v)
    return {'rows': rows, 'universal_cut_root_checked': True,
            'authority': 'symbolic companions; all-m admissibility/current proof in prose',
            'integral_product_comparison_claimed': False}


def conormal_checks(max_j=6):
    if type(max_j) is not int or max_j < 1:
        raise ValueError('positive integer degree bound required')
    lam = s.symbols('lambda')
    p, u, B, X, U, S, theta, D, P = old.native_receiver(1, lam)
    e = theta*B-B*theta
    b, sv = p/u, S[0, 0]
    g = sv+p
    assert old.is_zero_matrix(e*theta-(s.eye(3)-theta)*e)
    assert old.is_zero_matrix(e*S-g*e)
    assert old.is_zero_matrix(e*X-(2*g*e-u*e*B))
    rows = []
    Y = s.symbols('Y')
    for j in range(max_j+1):
        actual = (e*B**j)[0, 2]
        expected = lam*(b-lam/u)**j
        assert s.cancel(actual-expected) == 0
        leading = s.Poly(s.expand(expected), lam).LC()
        assert s.cancel(leading-(-1/u)**j) == 0
        rows.append({'j': j, 'degree_in_lambda': j+1,
                     'leading_coefficient': str(leading)})
    # Change of basis from eB^j to k_(j+1) is unipotent triangular.
    mat = s.zeros(max_j+1)
    for m in range(1, max_j+2):
        poly = sum(b**i*Y**(m-1-i) for i in range(m))
        km = theta*B**m-B**m*theta
        assert s.cancel(km[0, 2]-lam*poly.subs(Y, b-lam/u)) == 0
        for j in range(max_j+1):
            mat[j, m-1] = s.expand(poly).coeff(Y, j)
    assert mat.det() == 1
    # Hostile central coefficient action is detected, not accepted.
    assert s.cancel((e*theta-theta*e)[0, 2]-u*lam) == 0
    assert s.cancel((e*S-S*e)[0, 2]-p*lam) == 0
    return {'basis_polynomials': rows, 'basis_change_determinant': '1',
            'right_theta': '1-theta', 'right_s': 'g=s+bu',
            'right_h': '2g-uY', 'central_action_rejected': True,
            'presented_submodule': 'H[Y]e; right F[b,s,theta]',
            'full_conormal_spanning_claimed': False, 'solid_continuity_claimed': False}


def torus_complex():
    """3 by 3 periodic grid; actual abstract triangles and orientation signs."""
    vertex = lambda i, j: (i % 3)+3*(j % 3)
    oriented = []
    for j in range(3):
        for i in range(3):
            a, b, cc, d = vertex(i, j), vertex(i+1, j), vertex(i+1, j+1), vertex(i, j+1)
            oriented.extend(((a, b, cc), (a, cc, d)))
    signs = {tuple(sorted(tri)): (-1)**sum(a > b for k, a in enumerate(tri) for b in tri[k+1:])
             for tri in oriented}
    facets = tuple(sorted(signs))
    assert len(facets) == 18
    return facets, signs


def torus_checks():
    facets, orientation = torus_complex()
    e = lambda face: old.global_basis(facets, face)
    faces = lambda degree: old.faces_of(facets, degree)
    dims = [len(faces(d)) for d in range(3)]
    ds = [s.Matrix.hstack(*(s.Matrix(e(face).d().values) for face in faces(d))) for d in range(2)]
    assert ds[1]*ds[0] == s.zeros(dims[2], dims[0])
    ranks = [a.rank() for a in ds]
    betti = [dims[0]-ranks[0], dims[1]-sum(ranks), dims[2]-ranks[1]]
    assert betti == [1, 2, 1]
    fundamental = s.Matrix([orientation[f] for f in faces(2)])
    assert ds[1].T*fundamental == s.zeros(dims[1], 1)
    displacement = lambda a, b: (b-a+1) % 3-1
    alpha = old.GlobalCochain(facets, 1, tuple(Q(displacement(a % 3, b % 3), 3) for a, b in faces(1)))
    beta = old.GlobalCochain(facets, 1, tuple(Q(displacement(a//3, b//3), 3) for a, b in faces(1)))
    assert alpha.d().is_zero() and beta.d().is_zero()
    pair = lambda a: sum(Q(orientation[f])*v for f, v in zip(faces(2), a.values))
    aw = old.global_op(c.aw_b, alpha, beta).scale(-1)
    whitney = old.global_op(c.b, alpha, beta).scale(-1)
    assert pair(aw) == pair(whitney) == 1
    assert pair(old.global_op(c.aw_b, beta, alpha).scale(-1)) == -1
    assert pair(old.global_op(c.aw_b, alpha, alpha).scale(-1)) == 0
    # Literal nonzero higher coefficient on a shared edge/triangle complex.
    tri = (0, 1, 4)
    args = (e((0, 1)), e((0, 1)), e(tri))
    f3 = old.global_op(c.f, *args)
    assert old._global_components(f3) == {tri: '25/72'}
    forms = old.geometric_lift(e((0,)), e((0, 1)), e((1, 4)))
    assert any(a.terms for a in forms)
    for facet in facets:
        local = tuple(a.local(facet) for a in args)
        for reverse in (False, True):
            assert c.morphism_residual(local, reverse).is_zero()
            assert c.composition_residual(local, reverse).is_zero()
        assert not old.local_lift_residual(local).terms
    # A nontrivial arity-three coefficient in a restricted coefficient jet.
    local = tuple(a.local(tri) for a in args)
    word = tuple(c.basis(2).index(a) for a in local)
    jets = [{(): Q(1)}, {}, {word: Q(1)}, {}, {}]
    mapped = c.adic_jet(2, jets, 5)
    assert c.adic_jet(2, mapped, 5, True) == jets
    assert c.adic_jet(2, jets[:3], 3) == mapped[:3]
    return {'facets': [list(f) for f in facets], 'cell_counts': dims,
            'differential_ranks': ranks, 'rational_betti': betti,
            'fundamental_cycle_closed': True,
            'AW_alpha_beta_period': '1', 'Whitney_alpha_beta_period': '1',
            'AW_beta_alpha_period': '-1', 'AW_alpha_squared_period': '0',
            'f3_actual_triangle_value': '25/72', 'nonzero_higher_form': True,
            'adic_precision': 5, 'adic_inverse_and_truncation': True,
            'continuous_receiver': 'compatible smooth-up-to-corners real forms, coefficientwise h completion',
            'continuous_receiver_proved_by': 'written continuous contraction, not finite polynomial tests',
            'h_equals_1_continuity': False, 'solid_comparison': False}


def report():
    root = Path(__file__).resolve().parents[1]
    names = ['theory297-native-work2.md', 'theory297-native-solid.md',
             'theory297-native-coherence.md', 'theory297-review-native.md',
             'theory291-solid.md', 'apoly/theory296_coherence.py',
             'apoly/theory297_native.py', 'theory298-native-work2.md',
             'theory298-native-solid.md', 'theory298-native-coherence.md',
             'apoly/theory298_native.py', 'tests/test_theory298_native.py']
    return {'schema': 'Theory298NativeAdvisory-v1', 'baseline': '27a479523',
            'automatic_promotions': 0, 'advisory_only': True,
            'pins': {name: hashlib.sha256((root/name).read_bytes()).hexdigest() for name in names},
            'work2': work2_family(), 'conormal': conormal_checks(), 'coherence': torus_checks(),
            'new_corpus_intake': False,
            'source_authority': 'inherited independently reviewed Theory297 integral regulator and transfer premises',
            'nonclaims': ['general integral monoidal cubical/simplicial comparison',
                          'whole-conormal or native-algebra presentation',
                          'continuous native coefficient-field maps', 'solid comparison',
                          'analytic h=1 specialization', 'formal kernel verification']}


if __name__ == '__main__':
    print(json.dumps(report(), indent=2, sort_keys=True))
