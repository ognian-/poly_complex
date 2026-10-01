"""Fresh bounded independent controls for Theory343; advisory, no promotion.

Ring multiplication, coefficient actions, induced rank profiles, enumeration,
and heat Gram diagnostics below are review-local implementations.  The native
receivers are tested as receivers, not used as their own mathematical oracle.
"""
from copy import deepcopy
from fractions import Fraction as F
from itertools import combinations, product
import json
import sys
import time

from sage.all import GF, QQ, PolynomialRing, matrix
import theory343_uniform as module
import theory343_pole as pole


def polys(ell, B):
    return [list(v) for v in product(range(ell), repeat=B)]


def zm(rows, cols, B):
    return [[[0] * B for _ in range(cols)] for _ in range(rows)]


def ident(n, B):
    out = zm(n, n, B)
    for i in range(n):
        out[i][i][0] = 1
    return out


def mp(A, C, ell, B):
    out = zm(len(A), len(C[0]), B)
    for i in range(len(A)):
        for j in range(len(C[0])):
            for k in range(len(C)):
                for a in range(B):
                    for b in range(B-a):
                        out[i][j][a+b] = (out[i][j][a+b]
                            + A[i][k][a]*C[k][j][b]) % ell
    return out


def plus(A, C, ell):
    return [[[(a+b) % ell for a, b in zip(p, q)]
             for p, q in zip(row, other)] for row, other in zip(A, C)]


def field_action(A, ell, B):
    m, n = len(A), len(A[0])
    return matrix(GF(ell), m*B, n*B,
        lambda i, j: A[i//B][j//B][i % B-j % B]
        if i % B >= j % B else 0)


def xaction(n, ell, B):
    return matrix(GF(ell), n*B, n*B,
        lambda i, j: int(i//B == j//B and i % B == j % B+1))


def ranks_to_lengths(ranks, B):
    padded = ranks + [0]
    out = []
    for j in range(1, B+1):
        out.extend([j]*(padded[j-1]-2*padded[j]+padded[j+1]))
    return out


def independent_profiles(D, ell, B):
    A = field_action(D, ell, B)
    Xs, Xt = xaction(len(D[0]), ell, B), xaction(len(D), ell, B)
    assert A*Xs == Xt*A
    K = A.right_kernel().basis_matrix().transpose()
    rank = A.rank()
    kernel = [(Xs**j*K).rank() for j in range(B+1)]
    image = [(Xt**j*A).rank() for j in range(B+1)]
    cokernel = [A.augment(Xt**j).rank()-rank for j in range(B+1)]
    return {name+'_lengths': ranks_to_lengths(r, B)
            for name, r in [('kernel', kernel), ('image', image), ('cokernel', cokernel)]}


def inverse(A, ell, B):
    field_inverse = field_action(A, ell, B).inverse()
    n = len(A)
    out = [[[int(field_inverse[i*B+a, j*B]) for a in range(B)]
            for j in range(n)] for i in range(n)]
    assert field_action(out, ell, B) == field_inverse
    assert mp(A, out, ell, B) == mp(out, A, ell, B) == ident(n, B)
    return out


def transform(n, ell, B, seed):
    out = ident(n, B)
    # Unit constant permutation followed by an arbitrary nilpotent x-tail.
    for i in range(n):
        for j in range(n):
            for a in range(1, B):
                out[i][j][a] = (seed+3*i+5*j+7*a+i*j) % ell
    out = out[1:] + out[:1]
    return out


def reject(receiver, p):
    try:
        receiver(p)
    except ValueError:
        return
    raise AssertionError('hostile packet admitted')


def independent_square_zero(a, b, ell, B):
    scalar = mp([[a[0]]], [[b[0]]], ell, B)[0][0]
    tail = [plus(mp([[a[0]]], [[y]], ell, B),
                 mp([[b[0]]], [[x]], ell, B), ell)[0][0]
            for x, y in zip(a[1:], b[1:])]
    return [scalar]+tail


def module_controls():
    counts = {'exhaustive_rectangular_profiles': 0, 'typed_isomorphism_squares': 0,
              'composition_squares': 0, 'rejected_off_image_directions': 0}
    # New enumerated populations, not the author's F2[x]/x^2 2x2 population.
    for ell, B, rows, cols in [(2, 3, 1, 2), (2, 3, 2, 1), (3, 2, 1, 2)]:
        for values in product(polys(ell, B), repeat=rows*cols):
            D = [[values[i*cols+j] for j in range(cols)] for i in range(rows)]
            got = module.fingerprint(D, ell, B)
            expected = independent_profiles(D, ell, B)
            assert all(got[k] == v for k, v in expected.items())
            counts['exhaustive_rectangular_profiles'] += 1
    for ell, B, (rows, cols), seed in product((2, 3), range(1, 5),
            ((1, 1), (1, 3), (3, 1), (2, 3), (3, 2), (4, 4)), range(3)):
        D = [[[(seed+5*i+3*j+7*a+i*j+a*j) % ell for a in range(B)]
              for j in range(cols)] for i in range(rows)]
        T, P = transform(cols, ell, B, seed), transform(rows, ell, B, seed+2)
        Ti, Pi = inverse(T, ell, B), inverse(P, ell, B)
        Dp = mp(mp(P, D, ell, B), Ti, ell, B)
        p = module.fixture()
        p.update(ell=ell, B=B, D=D, D_target=Dp, source_map=T,
                 source_inverse=Ti, target_map=P, target_inverse=Pi,
                 kernel_direction=zm(cols, rows, B), truncation=1)
        r = module.receive_packet(p)['analysis']['result']
        profiles = independent_profiles(D, ell, B)
        assert all(r['intrinsic_profiles'][k] == v for k, v in profiles.items())
        assert independent_profiles(Dp, ell, B) == profiles
        if r['chosen_section_exists']:
            assert mp(mp(Dp, r['transported_section'], ell, B), Dp, ell, B) == Dp
            assert r['transported_section'] == mp(mp(T, r['section'], ell, B), Pi, ell, B)
            T2, P2 = transform(cols, ell, B, seed+11), transform(rows, ell, B, seed+13)
            step = mp(mp(T2, r['transported_section'], ell, B), inverse(P2, ell, B), ell, B)
            direct = mp(mp(mp(T2, T, ell, B), r['section'], ell, B),
                        mp(Pi, inverse(P2, ell, B), ell, B), ell, B)
            assert step == direct
            counts['composition_squares'] += 1
        counts['typed_isomorphism_squares'] += 1
    ell, B = 2, 2
    D = [[[1, 0], [0, 0]], [[0, 0], [0, 0]]]
    S0 = deepcopy(D)
    E = mp(D, S0, ell, B)
    H0 = [[[0, 0], [0, 0]], [[0, 1], [0, 0]]]
    T = plus(ident(2, B), mp(H0, D, ell, B), ell)
    extensions = []
    kernel_only, genuine = 0, 0
    for entries in product(polys(ell, B), repeat=4):
        M = [list(entries[:2]), list(entries[2:])]
        if mp(mp(D, M, ell, B), D, ell, B) == D:
            extensions.append(M)
        if mp(D, M, ell, B) == zm(2, 2, B):
            kernel_only += 1
            if mp(M, E, ell, B) == M:
                genuine += 1
            else:
                p = module.fixture('section-torsor')
                p.update(ell=ell, B=B, D=D, D_target=D, source_map=T,
                         source_inverse=T, target_map=ident(2, B),
                         target_inverse=ident(2, B), kernel_direction=M)
                reject(module.receive_packet, p)
                counts['rejected_off_image_directions'] += 1
    classes = {tuple(tuple(c) for row in mp(S, D, ell, B) for c in row) for S in extensions}
    assert len(extensions) == 64 and len(classes) == 4 and kernel_only == 16 and genuine == 4
    for S in extensions:
        moved = mp(T, S, ell, B)
        assert mp(moved, D, ell, B) != mp(S, D, ell, B)
        assert mp(T, moved, ell, B) == S
    # A representative extension need not shift by the same whole matrix H0.
    assert any(mp(T, S, ell, B) != plus(S, H0, ell) for S in extensions)
    counts.update(ambient_section_extensions=64, image_section_classes=4,
                  all_extensions_moved_on_image=64, directions_DH_zero=16,
                  genuine_image_kernel_directions=4)
    # Independent nonflat base-change witness: D=x, R=F2[x]/x^3, b=1,2.
    D = [[[0, 1, 0]]]
    upstairs = independent_profiles(D, 2, 3)
    reductions = [independent_profiles([[D[0][0][:b]]], 2, b) for b in (1, 2)]
    assert upstairs == {'kernel_lengths': [1], 'image_lengths': [2], 'cokernel_lengths': [1]}
    assert reductions[0] == {'kernel_lengths': [1], 'image_lengths': [], 'cokernel_lengths': [1]}
    assert reductions[1] == {'kernel_lengths': [1], 'image_lengths': [1], 'cokernel_lengths': [1]}
    assert all(mp(mp(D, [[p]], 2, 3), D, 2, 3) != D for p in polys(2, 3))
    counts.update(nonflat_reductions=2, nonsection_scalar_extensions_rejected_by_identity=8)
    # New pointed-algebra control population: one module coordinate over x^3,
    # mapped noninjectively to two coordinates. It does not assume isomorphism.
    A = [[[0, 1, 0]], [[0, 0, 0]]]
    elements = [list(v) for v in product(polys(2, 3), repeat=2)]
    algebra_count = 0
    for a, b in product(elements, repeat=2):
        actual = independent_square_zero(a, b, 2, 3)
        assert module.square_zero_product(a, b, 2, 3) == actual
        mapped = module.square_zero_map(A, actual, 2, 3)
        expected = [actual[0]]+[row[0] for row in mp(A, [[actual[1]]], 2, 3)]
        assert mapped == expected
        assert mapped == independent_square_zero(module.square_zero_map(A, a, 2, 3),
                                                   module.square_zero_map(A, b, 2, 3), 2, 3)
        algebra_count += 1
    counts['pointed_square_zero_nonunit_map_products'] = algebra_count
    return counts


def heat_controls():
    counts = {'synthetic_Gram_uniform_controls': 0, 'independent_integer_moments': 0,
              'joint_packet_complex_observations': 0}
    b, q, a, d, k = F(2), F(3), F(5, 2), F(-1, 3), F(7, 5)
    for j in range(4, 13):
        root = F(1, 2**j)
        t = root**2
        eps = [(F(0), F(0)), (t, F(0)), (-t, F(0)),
               (root, F(0)), (-root, F(0)), (F(1), F(0)), (-F(1), F(0)),
               (F(10**6), F(0)), (-F(10**6), F(0)), (F(0), root),
               (F(0), F(1)), (3*root, 4*root), (-3*root, 4*root)]
        for re, im in eps:
            e2 = re*re+im*im
            EB, EQ, C = b*t**-4*(1+a*root), q*t**-3*(1+d*root), k*t**-3
            Delta = EB*EQ-C*C
            Ee = e2*EB+EQ+2*re*C
            assert EB > 0 and EQ > 0 and Delta > 0 and Ee > 0
            model = b*q*t**-3/(b*e2+q*t)
            ratio = Delta/Ee/model
            assert abs(ratio-1) <= 15*root
            assert model == pole.leading_model(t, e2, b, q)
            counts['synthetic_Gram_uniform_controls'] += 1
    # Weakening C=O(t^-3) to C=t^-13/4 keeps diagonals exact and Delta's
    # O(sqrt(t)) error, but destroys the claimed uniform sqrt(t) rate.
    ratios = []
    for j in (4, 8, 12, 16):
        u = F(1, 2**j)
        t, eps = u**4, u**2
        EB, EQ, C = b*t**-4, q*t**-3, u**-13
        Delta = EB*EQ-C*C
        Ee = eps*eps*EB+EQ+2*eps*C
        ratio = (Delta/Ee)/pole.leading_model(t, eps*eps, b, q)
        assert Delta/(b*q*t**-7) == 1-u*u/(b*q)
        ratios.append(str(abs(ratio-1)/(u*u)))
    assert all(F(y) > F(x) for x, y in zip(ratios, ratios[1:]))
    counts['weakened_cross_guard_error_over_sqrt_t'] = ratios
    R = PolynomialRing(QQ, 't')
    tv = R.gen()
    for z, degree in product((F(1, 37), F(2, 5), F(3, 2), F(17), F(10**6)), range(4, 13)):
        quotient, remainder = (tv**(degree-4)).quo_rem(tv+QQ(z))
        expected_rational = sum((F(str(quotient[j])) / (j+1) for j in range(quotient.degree()+1)), F(0)) if quotient else F(0)
        expected_log = F(str(remainder[0]))
        got = pole.moment_polynomial(degree, z)
        assert F(got['rational_part']) == expected_rational
        assert F(got['log_coefficient']) == expected_log, (str(z), degree, got, str(expected_log), str(remainder))
        assert F(got['log_argument']) == (1+z)/z
        counts['independent_integer_moments'] += 1
    for eps in (['0', '0'], ['-1/7', '0'], ['0', '2/9'], ['3/11', '-4/11']):
        for boundary in ('relative', 'absolute'):
            p = pole.fixture()
            p.update(epsilon=eps, boundary=boundary, model_b0='2/7', model_q0='11/13')
            r = pole.receive_packet(p)['analysis']['result']
            assert r['exterior_measure_preserved'] and r['determinant_scale'] == '1'
            assert not r['Mellin_kernel']['actual_full_Schur_is_Fox_H']
            assert not r['diagonal']['fixed_force_positive_Mellin_family']
            counts['joint_packet_complex_observations'] += 1
    return counts


def chain_sum(*terms):
    out = {}
    for chain, scalar in terms:
        for key, value in chain.items():
            out[key] = out.get(key, 0)+scalar*value
    return {key: value for key, value in out.items() if value}


def chain_boundary(chain):
    terms = []
    for (left, right), coefficient in chain.items():
        if len(left) > 1:
            terms.extend([({(left[:i]+left[i+1:], right): coefficient*(-1)**i}, 1)
                          for i in range(len(left))])
        if len(right) > 1:
            terms.extend([({(left, right[:i]+right[i+1:]): coefficient*(-1)**(len(left)-1+i)}, 1)
                          for i in range(len(right))])
    return chain_sum(*terms)


def independent_hom(function, shift, cell):
    terms = [(chain_boundary(function(cell)), 1)]
    if len(cell) > 1:
        terms.extend((function(cell[:i]+cell[i+1:]), -(-1)**(shift+i))
                     for i in range(len(cell)))
    return chain_sum(*terms)


def geometry_controls():
    import theory343_overlap as geometry
    stages = ((1, 2, 1, 1), (1, 1, 1, 2), (2, 1, 1, 1), (1, 1, 2, 1))
    chart = geometry.Chart((3, 3, 3, 3), stages)
    point = [2, 2, 2, 2]
    lifted = [tuple(point)]
    for axis in (2, 0, 3, 1):
        point[axis] += 1
        lifted.append(tuple(point))
    source = tuple(sorted(geometry.vertex_id(p, chart.models[-1]['axes']) for p in lifted))
    target, epsilon = geometry.project_cell(chart.covers[0, 4], source)
    assert epsilon == 1
    checked = [face for size in range(1, 6) for face in combinations(target, size)]
    S = lambda cell: chart.S(0, 1, 2, 3, 4, cell)
    P = lambda cell: chart.P(0, 1, 2, 3, 4, cell)
    Q = lambda cell: chart.canonical_Q(0, 1, 2, 4, cell)
    for cell in checked:
        assert independent_hom(Q, 3, cell) == chart.Omega(0, 1, 2, 4, cell)
        assert independent_hom(S, 4, cell) == P(cell)
        assert not independent_hom(P, 3, cell)
        if len(cell) < 5:
            assert not S(cell) and not P(cell)
    expected_S = {}
    for sigma, eps, address in geometry.full_lifts(chart.covers[0, 4], target):
        minima = []
        for stage in range(5):
            native = min(chart.covers[stage, 4]['images'][v] for v in sigma)
            minima.append(chart.covers[0, stage]['images'][native])
        if len(set(minima)) != 5:
            continue
        sign = (-1)**sum(minima[i] > minima[j] for i in range(5) for j in range(i+1, 5))
        expected_S[tuple(sorted(minima)), sigma] = -eps*sign
    assert S(target) == expected_S == {(target, source): -1}
    assert P(target) == chain_boundary(expected_S)
    assert len(P(target)) == 10
    full_Q = Q(target)
    counts = {}
    for (left, right), value in full_Q.items():
        pair = str((len(left)-1, len(right)-1))
        counts[pair] = counts.get(pair, 0)+1
    assert counts.get('(4, 3)', 0) > 0
    def wrong_Q(cell):
        return {pair: value for pair, value in Q(cell).items()
                if len(pair[1]) == len(cell)}
    omitted_component_residual = chain_sum((independent_hom(wrong_Q, 3, target), 1),
                                           (chart.Omega(0, 1, 2, 4, target), -1))
    assert omitted_component_residual
    scope = geometry.scope_maps(S, checked)
    assert not geometry.summary(scope)['complete_global_input_basis']
    forest = geometry.proof_forest(4)
    routes = geometry.enumerate_routes(forest, 5)
    route_values = [chart.route(tree, target) for tree in routes]
    distinct = []
    for value in route_values:
        if value not in distinct:
            distinct.append(value)
    return {'stage_order': [list(s) for s in stages], 'axis_word': [2, 0, 3, 1],
            'top_cell': list(target), 'top_index': chart.models[0]['indices'][4][target],
            'source_cell': list(source), 'closure_Q_equations': len(checked),
            'closure_S_equations': len(checked), 'closure_pentagon_cycles': len(checked),
            'explicit_S_coefficient': -1, 'complete_pentagon_boundary_terms': 10,
            'Q_top_bidegree_counts': counts,
            'wrong_full_right_only_Q_residual_terms': len(omitted_component_residual),
            'retained_AST_routes': len(routes), 'distinct_top_column_routes': len(distinct),
            'global_Hom_column_exhaustion': False,
            'materialized_kernel_columns': len(chart.checked_addresses)}


def run():
    start = time.perf_counter()
    result = {'schema': 'Theory343IndependentReviewComputations-v1',
              'status': 'passed', 'python': sys.version, 'executable': sys.executable,
              'module': module_controls(), 'heat': heat_controls(), 'geometry': geometry_controls(),
              'authority': 'independent-finite-controls;conditional-analytic-review-separate',
              'automatic_promotions': 0}
    result['wall_seconds'] = round(time.perf_counter()-start, 3)
    return result


if __name__ == '__main__':
    print(json.dumps(run(), sort_keys=True))
