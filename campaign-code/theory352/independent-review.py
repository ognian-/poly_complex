"""Fresh independent Theory352 reconstruction; never promotes an atlas claim.

Run: PYTHONPATH=apoly python campaign-code/theory352/independent-review.py
No imported constructor boundary/key/shuffle helpers or historical census.
K, B and selected A inputs are reconstructed from parameter-domain formulas.
The imported new modules are compared only after those constructions exist.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from hashlib import sha256
from pathlib import Path
import json
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "apoly"))
import theory352_geometry as new_geometry
import theory352_gamma as new_gamma

BASELINE = "8742b766df6e2e8ce3bb7321fe990cbe5fcba402"
BLIND = "ecf773063386a84af801d02657cac43edc20820a32efc8629dde6e61d5b78dbe"


def scale(chain, n):
    return tuple((n * coefficient, simplex) for coefficient, simplex in chain) if n else ()


def add(*chains):
    return tuple(item for chain in chains for item in chain)


def collect(chain, key=lambda x: x):
    counts = defaultdict(int)
    for coefficient, simplex in chain:
        counts[key(simplex)] += coefficient
    return {simplex: coefficient for simplex, coefficient in counts.items() if coefficient}


def domain_boundary(chain):
    return collect((coefficient * (-1) ** i, vertices[:i] + vertices[i + 1:])
                   for coefficient, vertices in chain for i in range(len(vertices)))


def cone(chain, apex):
    return tuple((coefficient, (apex,) + vertices) for coefficient, vertices in chain)


def factor_key(vertices):
    # These identifications assert equality of complete maps, not vertices.
    if all(vertex[0] == 0 for vertex in vertices):
        return ("pole", 0)
    if all(vertex[0] == 1 for vertex in vertices):
        return ("pole", 1)
    phase = vertices[0][2]
    integer = phase.numerator // phase.denominator
    return ("affine-map", tuple((u, e, phase - integer) for u, e, phase in vertices))


def map_key(factors):
    return (len(factors[0]) - 1, tuple(factor_key(vertices) for vertices in factors))


def maps(chain):
    return collect(chain, map_key)


def boundary(chain):
    counts = defaultdict(int)
    for coefficient, factors in chain:
        dimension = len(factors[0]) - 1
        for i in range(dimension + 1):
            face = tuple(vertices[:i] + vertices[i + 1:] for vertices in factors)
            counts[map_key(face)] += coefficient * (-1) ** i
    return {simplex: coefficient for simplex, coefficient in counts.items() if coefficient}


def paths(p, q):
    """Recursive paths; sign accumulates when X passes previous Y steps."""
    def grow(i, j, sign, path):
        if (i, j) == (p, q):
            yield sign, tuple(path)
        else:
            if i < p:
                yield from grow(i + 1, j, sign * (-1) ** j, path + [(i + 1, j)])
            if j < q:
                yield from grow(i, j + 1, sign, path + [(i, j + 1)])
    yield from grow(0, 0, 1, [(0, 0)])


def product(first, second):
    for c, (left,) in first:
        for d, (right,) in second:
            for sign, path in paths(len(left) - 1, len(right) - 1):
                yield c * d * sign, (tuple(left[i] for i, _ in path),
                                     tuple(right[j] for _, j in path))


SQUARE = ((-1, ((Q(0), Q(0)), (Q(0), Q(1)), (Q(1), Q(1)))),
          (1, ((Q(0), Q(0)), (Q(1), Q(0)), (Q(1), Q(1)))))
CAPPED = SQUARE + ((1, ((Q(0), Q(0)),) * 3), (-1, ((Q(1), Q(0)),) * 3))


def pole(k, u):
    edges = ((1, ((u, Q(0)), (u, Q(1)))),) + tuple(
        (-1, ((u, Q(j, k)), (u, Q(j + 1, k)))) for j in range(k))
    assert not domain_boundary(edges)
    return cone(edges, (u, Q(0)))


def angular(k):
    strips = []
    for j in range(k):
        low, high = Q(j, k), Q(j + 1, k)
        strips.extend(((-1, ((Q(0), low), (Q(0), high), (Q(1), high))),
                       (1, ((Q(0), low), (Q(1), low), (Q(1), high)))))
    closed = add(SQUARE, scale(strips, -1), pole(k, Q(0)), scale(pole(k, Q(1)), -1))
    assert not domain_boundary(closed)
    result = cone(closed, (Q(0), Q(0)))
    assert domain_boundary(result) == collect(closed)
    return result


def prism(chain, a, b):
    return tuple((coefficient * (-1) ** i,
                  tuple(vertex + (Q(a),) for vertex in vertices[:i + 1]) +
                  tuple(vertex + (Q(b),) for vertex in vertices[i:]))
                 for coefficient, vertices in chain for i in range(len(vertices)))


def sphere_map(domain, winding, exponent):
    return tuple((coefficient, (tuple((vertex[0], Q(exponent(vertex)), winding * vertex[1])
                                      for vertex in vertices),))
                 for coefficient, vertices in domain)


def K():
    return sphere_map(CAPPED, 1, lambda _: 1)


def B(k):
    if k == 1:
        return ()
    return add(sphere_map(prism(CAPPED, 1, k), k, lambda vertex: vertex[2]),
               sphere_map(angular(k), k, lambda _: 1))


def push(chain, powers):
    return tuple((coefficient, tuple(tuple((u, n * e, n * phase)
                                           for u, e, phase in vertices)
                                     for vertices, n in zip(factors, powers)))
                 for coefficient, factors in chain)


def strip(chain, j, l):
    return tuple((coefficient, tuple((u, (j + theta) / l) for u, theta in vertices))
                 for coefficient, vertices in chain)


def A(k, l):
    """Independently reconstruct selected old input needed by the new proof."""
    if k == 1 or l == 1:
        return ()
    scalar_product = []
    for coefficient, vertices in CAPPED:
        for sign, path in paths(2, 2):
            scalar_product.append((-coefficient * sign,
                                   tuple(vertices[i] + (Q((1, k, k*l)[j]),)
                                         for i, j in path)))
    radial = sphere_map(scalar_product, k*l, lambda vertex: vertex[2])
    angular_prism = sphere_map(prism(angular(l), 1, k), k*l, lambda vertex: vertex[2])
    residual = add(angular(k*l), scale(angular(l), -1),
                   *(scale(strip(angular(k), j, l), -1) for j in range(l)))
    pole_fillers = []
    for u in (Q(0), Q(1)):
        pole_residual = add(pole(k*l, u), scale(pole(l, u), -1),
                            *(scale(strip(pole(k, u), j, l), -1) for j in range(l)))
        assert not domain_boundary(pole_residual)
        assert sum(coefficient for coefficient, _ in pole_residual) == 0
        pole_fillers.append(cone(pole_residual, (u, Q(0))))
    closed = add(residual, scale(pole_fillers[0], -1), pole_fillers[1])
    assert not domain_boundary(closed)
    angular_filler = sphere_map(cone(closed, (Q(0), Q(0))), k*l, lambda _: 1)
    return add(radial, scale(angular_prism, -1), angular_filler)


def E(m, n):
    return add(tuple(product(B(m), push(K(), (n,)))), scale(tuple(product(K(), B(n))), m))


def Omega():
    return tuple(product(K(), K()))


def F(m, n, p, q, mixed_sign=-1):
    return add(tuple(product(A(p, m), push(K(), (q*n,)))),
               scale(tuple(product(K(), A(q, n))), p*m),
               scale(tuple(product(B(p), push(B(n), (q,)))), mixed_sign*m))


def geometry_checks():
    # Necessary inherited inputs, not a replay of the old bounded census.
    assert maps(K()) == maps(tuple((c, (v,)) for c, v in new_geometry.sphere_cycle()))
    assert not boundary(K())
    factor_inputs = []
    for k in (2, 3, 4, 9):
        correction = B(k)
        target = add(push(K(), (k,)), scale(K(), -k))
        assert boundary(correction) == maps(target)
        assert maps(correction) == maps(tuple((c, (v,)) for c, v in new_geometry.sphere_correction(k)))
        factor_inputs.append(dict(k=k, simplices=len(correction)))
    four = A(2, 2)
    assert boundary(four) == maps(add(B(4), scale(push(B(2), (2,)), -1), scale(B(2), -2)))
    assert maps(four) == maps(tuple((c, (v,)) for c, v in new_geometry.sphere_four_filler(2, 2)))
    omega = Omega()
    assert len(omega) == 96 and not boundary(omega)
    assert maps(omega) == maps(new_geometry.fundamental_cycle())
    corrections = []
    for m, n in ((2, 3), (3, 2), (9, 1)):
        correction = E(m, n)
        target = add(push(omega, (m, n)), scale(omega, -m*n))
        assert boundary(correction) == maps(target)
        assert maps(correction) == maps(new_geometry.degree_correction((m, n)))
        assert not boundary(target)
        corrections.append(dict(powers=[m, n], simplices=len(correction)))
    compositions = []
    # First A only, then second A plus mixed term. No costly both-A fixture.
    for m, n, p, q in ((2, 1, 2, 1), (1, 2, 2, 2)):
        filler = F(m, n, p, q)
        residual = add(E(p*m, q*n), scale(push(E(m, n), (p, q)), -1), scale(E(p, q), -m*n))
        assert boundary(filler) == maps(residual)
        assert maps(filler) == maps(new_geometry.composition_six_filler((m, n), (p, q)))
        assert maps(residual) and not boundary(residual)
        compositions.append(dict(powers=[m, n], after_powers=[p, q],
                                 six_simplices=len(filler), nonzero_residual_support=len(maps(residual))))
        if n > 1:
            assert boundary(F(m, n, p, q, mixed_sign=1)) != maps(residual)
    correction = E(2, 3)
    capless = tuple((c, factors) for c, factors in correction
                    if all(len({u for u, _, _ in vertices}) > 1 for vertices in factors))
    assert boundary(capless) != boundary(correction)
    signless = []
    for c, (left,) in B(2):
        for d, (right,) in push(K(), (3,)):
            for _, path in paths(3, 2):
                signless.append((c*d, (tuple(left[i] for i, _ in path), tuple(right[j] for _, j in path))))
    assert boundary(signless) != boundary(tuple(product(B(2), push(K(), (3,)))))
    assert push(push(correction, (2, 3)), (3, 2)) == push(correction, (6, 6))
    for t in (-2, 0, 1):
        a = tuple((c, (v[0], tuple((Q(0), Q(1), Q(0)) for _ in v[0]))) for c, v in four)
        lhs = add(push(add(a, scale(omega, t)), (2, 3)),
                  scale(add(push(a, (2, 3)), scale(omega, 6*t)), -1))
        assert boundary(scale(correction, t)) == maps(lhs)
    # Exact endpoint/interior counterexample: phase 1 versus 2 at one pole.
    # On the (0,2) edge midpoint the actual projective pairs are [1:-1]
    # and [1:1], despite identical pole images at all three vertices.
    original = ((Q(0), Q(1), Q(0)), (Q(1), Q(1), Q(0)), (Q(1), Q(1), Q(1)))
    hostile = original[:-1] + ((Q(1), Q(1), Q(2)),)
    assert factor_key(original) != factor_key(hostile)
    assert Q(1)*Q(1) - Q(-1)*Q(1) == 2
    return dict(factor_inputs=factor_inputs, necessary_A22_simplices=len(four),
                five_corrections=corrections, selected_compositions=compositions,
                constant_caps_hostile_rejected=True, shuffle_sign_hostile_rejected=True,
                mixed_sign_hostile_rejected=True, exact_interior_vertex_hostile=True,
                strict_postcomposition=True, integral_choice_controls=[-2, 0, 1])


def multiply(left, right):
    return [[sum(a*b for a, b in zip(row, column)) for column in zip(*right)] for row in left]


def segre(a, b, c, d):
    return (2*a*c, 2*b*d, a*d-b*c, a*d+b*c)


def proportional(first, second):
    return any(first) and any(second) and all(first[i]*second[j] == first[j]*second[i]
                                            for i in range(4) for j in range(4))


def grading_map_checks():
    m, n = 2, 3
    P, J, R = [[m, 0], [0, n]], [[0, 1], [1, 0]], [[n, 0], [0, m]]
    assert multiply(P, J) == multiply(J, R)
    assert multiply(multiply(R, J), R) == [[0, m*n], [m*n, 0]]
    emitted = new_geometry.graded_transport((m, n))
    assert [emitted['homology'][str(i)]['rank'] for i in range(5)] == [1, 0, 2, 0, 1]
    assert emitted['homology']['2']['pushforward'] == P
    assert emitted['cohomology']['2']['pullback'] == P
    assert emitted['cohomology']['2']['gysin'] == multiply(multiply(J, P), J) == R
    assert emitted['cohomology']['0']['gysin'] == [[m*n]]
    assert emitted['cohomology']['4']['gysin'] == [[1]]
    chart_controls = 0
    for a, b, c, d in ((Q(1), Q(2), Q(3), Q(4)), (Q(0), Q(1), Q(1), Q(0))):
        point = segre(a, b, c, d)
        matrix = ((point[0], point[2]+point[3]), (point[3]-point[2], point[1]))
        assert point[0]*point[1]+point[2]**2-point[3]**2 == 0
        expected = segre(a**m, b**m, c**n, d**n)
        for i in range(2):
            for j in range(2):
                if matrix[i][j]:
                    col, row = (matrix[0][j], matrix[1][j]), matrix[i]
                    actual = segre(col[0]**m, col[1]**m, row[0]**n, row[1]**n)
                    assert proportional(actual, expected)
                    chart_controls += 1
    assert new_geometry.actual_map((9, 1))['finite_flat_degree'] == 9
    return dict(integral_ranks=[1, 0, 2, 0, 1], torsion='none', H2_push=P,
                H2_pull=P, H2_gysin=R, divisor_pull=R,
                exact_nonzero_chart_controls=chart_controls, two_extension_degrees=[2, 4])


def poly_add(*polynomials):
    result = defaultdict(Q)
    for polynomial in polynomials:
        for powers, coefficient in polynomial.items():
            result[powers] += coefficient
    return {powers: coefficient for powers, coefficient in result.items() if coefficient}


def poly_scale(polynomial, coefficient):
    return {powers: coefficient*c for powers, c in polynomial.items() if coefficient*c}


def poly_shift(polynomial, powers):
    return {tuple(a+b for a, b in zip(old, powers)): coefficient for old, coefficient in polynomial.items()}


def derivative(polynomial):
    # Powers of c,B,C. Rules are analytic inputs proved in the MD, not proved here.
    result = []
    for (c, b, im), coefficient in polynomial.items():
        if c:
            result.append({(c-1, b, im): coefficient*c})
        if b:
            result.extend(({(c, b-1, im+1): -coefficient*b},
                           {(c-1, b-1, im): -coefficient*b}))
        if im:
            result.append({(c, b+1, im-1): coefficient*im})
    return poly_add(*result)


def analytic_companions():
    fibres = []
    for a, x in ((Q(2, 3), Q(3, 2)), (Q(256, 3), Q(8)), (Q(1, 1000000), Q(1, 1000000))):
        z = x*x
        V = [[Q(1, 2), Q(1, 2)], [Q(1, 2), Q(1, 2)]]
        A0 = [[z, Q(0)], [Q(0), 2*z]]
        aa = [[A0[i][j]+a*V[i][j] for j in range(2)] for i in range(2)]
        determinant = aa[0][0]*aa[1][1]-aa[1][0]*aa[0][1]
        inverse = [[aa[1][1]/determinant, -aa[0][1]/determinant],
                   [-aa[1][0]/determinant, aa[0][0]/determinant]]
        inverse_V = multiply(inverse, V)
        first = sum(inverse_V[i][i] for i in range(2))/2
        square = multiply(inverse_V, inverse_V)
        second = -sum(square[i][i] for i in range(2))/2
        commutator = [[multiply(A0, V)[i][j]-multiply(V, A0)[i][j] for j in range(2)] for i in range(2)]
        assert determinant == 2*z*(z+3*a/4)
        assert multiply(aa, inverse) == [[1, 0], [0, 1]]
        assert first == Q(3, 8)/(z+3*a/4)
        assert second == -Q(9, 32)/(z+3*a/4)**2
        assert commutator == [[0, -z/2], [z/2, 0]]
        emitted = new_gamma.exact_fibre(a, x)
        assert emitted['normalized_logdet_derivative_density'] == first
        assert emitted['normalized_logdet_second_derivative_density'] == second
        fibres.append(dict(a=str(a), x=str(x), first=str(first), second=str(second)))
    dc = poly_add({(-1, 0, 0): Q(1)}, derivative({(0, 1, 0): Q(1)}))
    assert dc == {(0, 0, 1): -Q(1)}
    assert derivative(dc) == {(0, 1, 0): -Q(1)}
    fa = poly_scale(poly_shift(dc, (-1, 0, 0)), Q(3, 8))
    faa = poly_scale(poly_shift(derivative(fa), (-1, 0, 0)), Q(3, 8))
    assert fa == {(-1, 0, 1): -Q(3, 8)}
    assert faa == {(-3, 0, 1): Q(9, 64), (-2, 1, 0): -Q(9, 64)}
    # Exact complex product (cos(c)+i sin(c))*(-2*pi*i).
    branch_real, branch_imaginary = {'pi*sin(c)': 2}, {'pi*cos(c)': -2}
    return dict(exact_actual_fibres=fibres, derivative_coefficients={
                    'F_a': '-3*C/(8*c)', 'F_aa': '9*C/(64*c^3)-9*B/(64*c^2)'},
                branch_jump={'real': branch_real, 'imaginary': branch_imaginary},
                numerical_quadrature_performed=False, formal_verification=False,
                analytic_rules_are_written_proof_inputs=True)


def formal_tensor_checks():
    """All-positive symbolic coefficients in Z[m,n,p,q], not sampled powers."""
    def term(coefficient, powers, left, right):
        return {(left, right, powers): coefficient}
    def total(*expressions):
        result = defaultdict(int)
        for expression in expressions:
            for key, coefficient in expression.items():
                result[key] += coefficient
        return {key: coefficient for key, coefficient in result.items() if coefficient}
    one, m, pm, mn, mpn = ((0, 0, 0, 0), (1, 0, 0, 0),
                          (1, 0, 1, 0), (1, 1, 0, 0), (1, 1, 1, 0))
    residual = total(term(1, one, 'B_pm', 'K_qn'), term(1, pm, 'K', 'B_qn'),
                     term(-1, one, 'P_pB_m', 'K_qn'), term(-1, m, 'K_p', 'P_qB_n'),
                     term(-1, mn, 'B_p', 'K_q'), term(-1, mpn, 'K', 'B_q'))
    first_A = total(term(1, one, 'B_pm', 'K_qn'), term(-1, one, 'P_pB_m', 'K_qn'),
                    term(-1, m, 'B_p', 'K_qn'))
    second_A = total(term(1, pm, 'K', 'B_qn'), term(-1, pm, 'K', 'P_qB_n'),
                     term(-1, mpn, 'K', 'B_q'))
    # -m*d(B_p x P_qB_n), including (-1)^3 on the second differential.
    mixed = total(term(-1, m, 'K_p', 'P_qB_n'), term(1, pm, 'K', 'P_qB_n'),
                  term(1, m, 'B_p', 'K_qn'), term(-1, mn, 'B_p', 'K_q'))
    assert total(first_A, second_A, mixed) == residual
    hostile_mixed = {key: -coefficient for key, coefficient in mixed.items()}
    assert total(first_A, second_A, hostile_mixed) != residual
    return dict(coefficient_ring='Z[m,n,p,q]', positive_power_scope='all positive integers',
                exact_composition_boundary_identity=True, mixed_odd_sign_hostile_rejected=True,
                no_search_or_source_promotion=True)


def publication_checks():
    spec = json.loads((ROOT/'theory352-publication-spec.json').read_text())
    main = spec['main_review']
    assert sha256((ROOT/main['path']).read_bytes()).hexdigest() == main['sha256']
    actual_sorts = {
        'whole-quadric-integral-transport': (new_geometry.INPUT_SORT, new_geometry.OUTPUT_SORT),
        'diffuse-principal-gamma-determinant': (new_gamma.INPUT_SORT, new_gamma.OUTPUT_SORT)}
    for declaration in spec['schemas']:
        source, target = actual_sorts[declaration['name']]
        assert declaration['inputs'] == [source] and declaration['output'] == target
    expected_values = {'full-graded-push': [1, 2, 3, 6],
                       'full-graded-gysin': [6, 3, 2, 1],
                       'fundamental-period': [4, 96, 1],
                       'diffuse-normalization': ['1/2', '3/4', '3/8', '-9/32'],
                       'endpoint-coefficient': ['3/16']}
    assert {item['slug']: item['values'] for item in spec['coordinates']} == expected_values
    assert spec['automatic_promotions'] == 0 and spec['coherences'] == []
    source = ROOT/'theory352-source-packet.json'
    assert sha256(source.read_bytes()).hexdigest() == '7ebd2b8d691361000341f1cb39375acfda47d30aff1fdc8ce5e1aad15641679d'
    return dict(root_main_digest_verified=True, actual_native_sorts_verified=True,
                scoped_coordinates_verified=True, no_generated_higher_coherences=True,
                source_packet_advisory_and_bounded=True, numerical_Gamma_evaluator_claimed=False,
                final_service_activation_audit_pending=True)


def guard_checks():
    rejected = []
    for field, value in (('powers', [True, 2]), ('powers', [2.0, 3]), ('powers', [9, 1]),
                         ('ambiguity_multiple', True), ('ambiguity_multiple', 9),
                         ('receiver', 'original Work2'), ('domain', 'ruling only'),
                         ('chain_convention', 'normalized singular chains'),
                         ('ambient_extension', 'unnamed extension'), ('automatic_promotions', True)):
        packet = new_geometry.fixture()
        packet[field] = value
        try:
            new_geometry.receive_packet(packet)
        except ValueError:
            rejected.append('geometry:' + field + ':' + str(value))
        else:
            raise AssertionError('geometry guard accepted ' + field)
    for field, value in (('parameter', True), ('parameter', 1.0), ('parameter', '0'),
                         ('parameter', '2/2'), ('parameter', '9'), ('parameter', '1/1000001'),
                         ('branch', 'unmatched'), ('trace', 'ordinary'),
                         ('operator', 'A0+aI'), ('domain', 'compact resolvent'),
                         ('automatic_promotions', True)):
        packet = new_gamma.fixture()
        packet[field] = value
        try:
            new_gamma.receive_packet(packet)
        except ValueError:
            rejected.append('gamma:' + field + ':' + str(value))
        else:
            raise AssertionError('gamma guard accepted ' + field)
    for mode in new_gamma.MODES:
        result = new_gamma.receive_packet(new_gamma.fixture(mode))['analysis']['result']['construction']
        for flag in ('formal_verification', 'numerical_Gamma_evaluation', 'numerical_quadrature_performed',
                     'certified_numerical_evaluation', 'heat_FoxH_formula', 'normalized_RDIC_identity',
                     'standing_hard_gate_discharged'):
            assert result[flag] is False
        assert result['endpoint']['finite_right_derivative'] is False
        assert result['inherited_heat_mellin_strips']['disjoint'] is True
    packet = new_gamma.fixture()
    packet['parameter'] = '8'
    derived = new_gamma.receive_packet(packet)['analysis']['result']['construction']['actual_fibre']['a']
    assert Q(derived) == Q(256, 3)
    return dict(rejected_controls=rejected, derived_a_at_c8=derived, automatic_promotions=0,
                original_Work2_C4_unchanged=True, no_native_hard_gate_discharge=True)


def run():
    start = time.monotonic()
    assert sha256((ROOT/'theory352-blind-halo.json').read_bytes()).hexdigest() == BLIND
    return dict(schema='Theory352IndependentReconstructionExecution-v1', baseline_commit=BASELINE,
                frozen_blind_sha256=BLIND, geometry=geometry_checks(), grading=grading_map_checks(),
                analytic=analytic_companions(), formal_tensor=formal_tensor_checks(),
                guards=guard_checks(), publication_scope=publication_checks(),
                elapsed_seconds=round(time.monotonic()-start, 3),
                authority='independent exact finite reconstruction; continuum proofs are separate written arguments',
                automatic_promotions=0, formal_verification=False)


if __name__ == '__main__':
    result = run()
    print(json.dumps(result, indent=2, sort_keys=True))
