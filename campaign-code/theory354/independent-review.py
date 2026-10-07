"""Independent exact reconstruction of Theory354 mathematical constructions.

The field, exterior matrices, incidences, shell-count polynomial, sparse
conjugation and local polynomial quotients here do not call the corresponding
producer algorithms.  Native outputs are compared after reconstruction.
Use --probe while campaign sources are changing; --freeze pins final sources
and writes a new advisory receipt without overwriting any evidence.
"""
from argparse import ArgumentParser
from fractions import Fraction as F
from functools import reduce
from hashlib import sha256
from itertools import combinations, product
from math import comb, lcm
from pathlib import Path
import json
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'apoly'))
import theory354_clock as clock
import theory354_geometry_v2 as geometry
import theory348_integral as integral

BASELINE = '9ef0e2609e53f266b7eb6433288313f7a7193581'
VERTICES = tuple(product(range(3), repeat=4))
POSITION = {v: i for i, v in enumerate(VERTICES)}
AXES = tuple(tuple(combinations(range(4), p)) for p in range(5))
SELECTED_CHARACTERS = ((0, 0, 0, 0), (1, 0, 0, 0), (2, 0, 0, 0),
                       (1, 2, 0, 0), (2, 1, 1, 0), (1, 2, 1, 2))
SELECTED_VERTICES = ((0, 0, 0, 0), (2, 0, 1, 2), (1, 2, 2, 0), (2, 2, 2, 2))
ZERO, ONE, ZETA = (F(0), F(0)), (F(1), F(0)), (F(0), F(1))


def add(a, b):
    return a[0]+b[0], a[1]+b[1]


def scale(c, a):
    return c*a[0], c*a[1]


def mul(a, b):
    # Reduce the degree-two polynomial using zeta^2=-1-zeta.
    return a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0]-a[1]*b[1]


def conjugate(a):
    return a[0]-a[1], -a[1]


def qsum(values):
    result = ZERO
    for value in values:
        result = add(result, value)
    return result


ROOTS = (ONE, ZETA, (-F(1), -F(1)))


def character(chi, vertex):
    return ROOTS[sum(a*b for a, b in zip(chi, vertex)) % 3]


def weight(vertex):
    return sum(bool(a) for a in vertex)


def zero_matrix(rows, columns):
    return [[ZERO for _ in range(columns)] for _ in range(rows)]


def identity(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def matrix_add(a, b):
    return [[add(x, y) for x, y in zip(row, other)] for row, other in zip(a, b)]


def matrix_scale(c, a):
    return [[scale(c, x) for x in row] for row in a]


def matrix_product(a, b):
    return [[qsum(mul(x, y) for x, y in zip(row, column))
             for column in zip(*b)] for row in a]


def matrix_adjoint(a):
    return [[conjugate(x) for x in column] for column in zip(*a)]


def matrix_vector(a, x):
    return [qsum(mul(c, v) for c, v in zip(row, x)) for row in a]


def native_matrix(matrix):
    return [[(x.a, x.b) for x in row] for row in matrix]


def exterior_d(chi, p):
    """Insert a bit into a square-free monomial; sign counts lower bits."""
    result = zero_matrix(len(AXES[p+1]), len(AXES[p]))
    target_positions = {sum(1 << j for j in axes): i
                        for i, axes in enumerate(AXES[p+1])}
    for column, axes in enumerate(AXES[p]):
        mask = sum(1 << j for j in axes)
        for axis in range(4):
            if mask & (1 << axis):
                continue
            sign = (-1)**(mask & ((1 << axis)-1)).bit_count()
            delta = add(ROOTS[chi[axis]], scale(-1, ONE))
            result[target_positions[mask | (1 << axis)]][column] = scale(sign, delta)
    return result


def laplacian(chi, p, retained=True):
    n = len(AXES[p])
    result = zero_matrix(n, n)
    if p:
        d = exterior_d(chi, p-1)
        result = matrix_add(result, matrix_product(d, matrix_adjoint(d)))
    if p < (3 if retained else 4):
        d = exterior_d(chi, p)
        result = matrix_add(result, matrix_product(matrix_adjoint(d), d))
    return result


def boundary_cell(vertex, axes):
    result = {}
    for place, axis in enumerate(axes):
        face = axes[:place]+axes[place+1:]
        shifted = tuple((a+int(i == axis)) % 3 for i, a in enumerate(vertex))
        for v, sign in ((shifted, (-1)**place), (vertex, -(-1)**place)):
            key = v, face
            result[key] = result.get(key, 0)+sign
    return {key: value for key, value in result.items() if value}


def addressed(chain):
    return {POSITION[v]*len(AXES[len(axes)])+AXES[len(axes)].index(axes): value
            for (v, axes), value in chain.items()}


def boundary_chain(chain):
    result = {}
    for (v, axes), coefficient in chain.items():
        for key, value in boundary_cell(v, axes).items():
            result[key] = result.get(key, 0)+coefficient*value
    return {key: value for key, value in result.items() if value}


def fourier_chain(chain, chi, p):
    return [scale(F(1, 81), qsum(scale(coefficient, conjugate(character(chi, v)))
                for (v, cell_axes), coefficient in chain.items() if cell_axes == axes))
            for axes in AXES[p]]


def top_torus(axes):
    return {(tuple(values.get(j, 0) for j in range(4)), axes): 1
            for positions in product(range(3), repeat=3)
            for values in (dict(zip(axes, positions)),)}


def clock_checks():
    incidence = blocks = full_koszul = cycle_blocks = 0
    for vertex in SELECTED_VERTICES:
        for p in range(1, 4):
            for axes in AXES[p]:
                column = boundary_cell(vertex, axes)
                a = POSITION[vertex]*len(AXES[p])+AXES[p].index(axes)
                assert addressed(column) == integral.boundary(p, {a: 1})
                assert not boundary_chain(column)
                for chi in SELECTED_CHARACTERS:
                    actual_row = [qsum(scale(c, character(chi, v))
                              for (v, face), c in column.items() if face == target)
                                  for target in AXES[p-1]]
                    expected = [mul(character(chi, vertex), x)
                                for x in exterior_d(chi, p-1)[AXES[p].index(axes)]]
                    assert actual_row == expected
                    incidence += 1
    for chi in SELECTED_CHARACTERS:
        eigenvalue = 3*weight(chi)
        for p in range(5):
            assert laplacian(chi, p, False) == matrix_scale(eigenvalue, identity(len(AXES[p])))
            full_koszul += 1
        for p in range(4):
            lap = laplacian(chi, p)
            assert lap == native_matrix(clock.fourier_block(chi, p)['actual_Laplacian'])
            projection = matrix_scale(F(1, eigenvalue), lap) if eigenvalue else zero_matrix(len(AXES[p]), len(AXES[p]))
            assert matrix_product(projection, projection) == projection
            assert matrix_adjoint(projection) == projection
            assert qsum(projection[i][i] for i in range(len(projection))) == ((F(3 if p == 3 else len(AXES[p])), F(0)) if eigenvalue else ZERO)
            homotopy = zero_matrix(len(AXES[p]), len(AXES[p]))
            if eigenvalue:
                if p:
                    d = exterior_d(chi, p-1)
                    homotopy = matrix_add(homotopy, matrix_scale(F(1, eigenvalue), matrix_product(d, matrix_adjoint(d))))
                if p < 3:
                    d = exterior_d(chi, p)
                    homotopy = matrix_add(homotopy, matrix_scale(F(1, eigenvalue), matrix_product(matrix_adjoint(d), d)))
            assert homotopy == projection
            blocks += 1
    cycles = [('B0', boundary_cell(VERTICES[0], (0, 1, 2, 3))),
              ('B79', boundary_cell(VERTICES[79], (0, 1, 2, 3))),
              ('B80', boundary_cell(VERTICES[80], (0, 1, 2, 3)))]
    cycles += [('T'+''.join(map(str, axes)), top_torus(axes)) for axes in AXES[3]]
    for label, cycle in cycles:
        assert not boundary_chain(cycle)
        for chi in SELECTED_CHARACTERS:
            transformed = fourier_chain(cycle, chi, 3)
            assert matrix_vector(matrix_adjoint(exterior_d(chi, 2)), transformed) == [ZERO]*6
            assert matrix_vector(laplacian(chi, 3), transformed) == [ZERO]*4
            if label == 'B0' and weight(chi):
                assert any(transformed)
                assert matrix_vector(laplacian(chi, 3, False), transformed) == [scale(3*weight(chi), x) for x in transformed]
            cycle_blocks += 1
    relation = {}
    for v in VERTICES:
        for key, value in boundary_cell(v, (0, 1, 2, 3)).items():
            relation[key] = relation.get(key, 0)+value
    assert not any(relation.values())
    assert integral.top_coordinates(addressed(cycles[0][1])) == {('boundary', 0): 1}
    assert addressed(cycles[1][1]) == integral.boundary(4, {79: 1}, integral.COMPLETED)
    return dict(selected_characters=[list(x) for x in SELECTED_CHARACTERS],
        independently_reconstructed_actual_incidence_Fourier_rows=incidence,
        independent_full_exterior_identity_blocks=full_koszul,
        independent_retained_projection_homotopy_blocks=blocks,
        selected_actual_cycles=[label for label, _ in cycles], selected_cycle_character_checks=cycle_blocks,
        primitive_top_coordinates=84, entered_top_period_rows=85, entered_relation='sum_v B_v=0',
        completed_hostile_actual_B0_terms=[[a, c] for a, c in sorted(addressed(cycles[0][1]).items())],
        top_lattice_authority='independent integral tensor-chain argument in review; selected native cycle checks',
        g_zero='finite-spectrum value0; positive-u right limit infinite; no continuous extension')


def polynomial_multiply(a, b):
    result = {}
    for (i, j), c in a.items():
        for (k, l), d in b.items():
            result[i+k, j+l] = result.get((i+k, j+l), 0)+c*d
    return result


def shell_polynomial(i):
    result = {(0, 0): 1}
    # x counts target shell, y counts displacement shell.
    for factor in ([{(0, 0): 1, (1, 1): 2}]*(4-i)+
                   [{(1, 0): 1, (0, 1): 1, (1, 1): 1}]*i):
        result = polynomial_multiply(result, factor)
    return result


def vertex_projector(s, vertex):
    total = qsum(character(chi, vertex) for chi in VERTICES if weight(chi) == s)
    assert total[1] == 0
    return total[0]/81


def radial_checks():
    sizes = tuple(comb(4, i)*2**i for i in range(5))
    pi = tuple(F(n, 81) for n in sizes)
    counts = [[[shell_polynomial(i).get((j, h), 0) for h in range(5)]
               for j in range(5)] for i in range(5)]
    assert counts == [[list(row) for row in table] for table in clock.radial_counts()]
    projectors = []
    for s in range(5):
        kernels = [vertex_projector(s, (1,)*h+(0,)*(4-h)) for h in range(5)]
        e = [[(sum(counts[i][j][h]*kernels[h] for h in range(5)), F(0))
              for j in range(5)] for i in range(5)]
        assert e == native_matrix(clock.radial_projector(s))
        assert qsum(e[i][i] for i in range(5)) == ONE
        assert [qsum(row) for row in e] == [ONE if s == 0 else ZERO]*5
        assert all(scale(pi[i], e[i][j]) == scale(pi[j], e[j][i]) for i in range(5) for j in range(5))
        projectors.append(e)
    for s in range(5):
        for t in range(5):
            assert matrix_product(projectors[s], projectors[t]) == (projectors[s] if s == t else zero_matrix(5, 5))
    reconstructed = zero_matrix(5, 5)
    for s, e in enumerate(projectors):
        reconstructed = matrix_add(reconstructed, matrix_scale(3*s, e))
    expected = [[(F(8-i if i == j else -2*(4-i) if j == i+1 else -i if j == i-1 else 0), F(0))
                 for j in range(5)] for i in range(5)]
    assert reconstructed == expected
    assert projectors[0] == [[(p, F(0)) for p in pi] for _ in range(5)]
    assert expected[0][1] != expected[1][0]
    assert scale(pi[0], expected[0][1]) == scale(pi[1], expected[1][0])
    # Two vertices in the same shell give different downward rates after
    # changing the first axis rate from1 to2.
    anisotropic_weights = (2, 1, 1, 1)
    down = [sum(rate for a, rate in zip(v, anisotropic_weights) if a)
            for v in ((1, 0, 0, 0), (0, 1, 0, 0))]
    assert down == [2, 1]
    construction = clock.radial_construction(F(1))
    assert construction['stationary_weights'] == pi
    assert construction['stationary_fixed_dimension'] == 1
    return dict(independent_shell_count_generating_polynomial='(1+2xy)^(4-i)(x+y+xy)^i',
        shell_sizes=sizes, stationary_weights=[str(x) for x in pi],
        independent_radial_projector_pairs_checked=25, polynomial_count_entries_compared=125,
        ordinary_Laplacian=[[str(x[0]) for x in row] for row in expected],
        uniform_metric_hostile_entries=['L01=-8', 'L10=-1'],
        anisotropy_hostile_downward_rates=down,
        functional_calculus_authority='exact spectral intertwining plus written invariant-subspace proof',
        independent_all_origin_census_replayed=False)


def shift_indices(i, v):
    return POSITION[tuple((a+b) % 3 for a, b in zip(VERTICES[i], v))]


def sparse_conjugation(v, matrix):
    return {(shift_indices(i, v), shift_indices(j, v)): coefficient
            for (i, j), coefficient in matrix.items()}


def sparse_add(a, b, factor=F(1)):
    result = dict(a)
    for key, value in b.items():
        result[key] = add(result.get(key, ZERO), scale(factor, value))
    return {key: value for key, value in result.items() if value != ZERO}


def sparse_inner(a, b):
    return scale(F(1, 81), qsum(mul(conjugate(value), b.get(key, ZERO)) for key, value in a.items()))


def quantum_checks():
    witness = {(0, 2): (F(1), F(2)), (17, 61): (F(2), F(0)), (60, 60): (F(3, 2), F(-1))}
    native = {key: clock.Q3(*value) for key, value in witness.items()}
    pieces = []
    for s in range(5):
        part = {}
        for v in VERTICES:
            part = sparse_add(part, sparse_conjugation(v, witness), vertex_projector(s, v))
        produced = clock.quantum_projector(s, native)
        assert part == {key: (value.a, value.b) for key, value in produced.items()}
        pieces.append(part)
    assert sparse_add(sparse_add(sparse_add(sparse_add(pieces[0], pieces[1]), pieces[2]), pieces[3]), pieces[4]) == witness
    coefficients = []
    for s in range(1, 5):
        spectral = sparse_inner(witness, pieces[s])
        norm = sparse_inner(pieces[s], pieces[s])
        quadratic = ZERO
        for v in VERTICES[1:]:
            diff = sparse_add(sparse_conjugation(v, witness), witness, F(-1))
            quadratic = add(quadratic, scale(-vertex_projector(s, v)/2, sparse_inner(diff, diff)))
        assert spectral == norm == quadratic
        assert spectral[1] == 0 and spectral[0] >= 0
        coefficients.append(str(spectral[0]))
    for v in SELECTED_VERTICES:
        assert sparse_conjugation(v, pieces[0]) == pieces[0]
        native_trace = clock.normalized_trace(clock.conjugate(v, native))
        assert (native_trace.a, native_trace.b) == (F(3, 2)/81, -F(1)/81)
    # Two distinct displacement orbits have disjoint supports and are fixed.
    basis_supports = [{(shift_indices(i, v), i) for i in range(81)} for v in SELECTED_VERTICES]
    assert all(not (a & b) for i, a in enumerate(basis_supports) for b in basis_supports[i+1:])
    return dict(actual_carrier='M81(C)', normalized_trace='Tr81/81',
        independent_sparse_witness=[[i, j, [str(c) for c in value]] for (i, j), value in sorted(witness.items())],
        independent_quadratic_Psi_coefficients=coefficients,
        whole_fixed_algebra_dimension=81, diagonal_fixed_dimension=1,
        single_u_zero_fixed_dimension=6561, semigroup_fixed_dimension=81,
        CP_authority='positive mass1 actual law and unitary Kraus family; written proof',
        positive_rate_authority='integral h_t(v)k(t)>0 with min(1,8t) majorant',
        entropy_primitive_or_RDIC_promotion=False)


def reduce_quotient(poly, powers, unit):
    result = {}
    for (i, j), value in poly.items():
        if unit:
            key = i % powers[0], j % powers[1]
        elif i >= powers[0] or j >= powers[1]:
            continue
        else:
            key = i, j
        result[key] = result.get(key, 0)+value
    return {key: value for key, value in result.items() if value}


def quotient_multiply(a, b, powers, unit):
    return reduce_quotient(polynomial_multiply(a, b), powers, unit)


def form_density(k, t):
    return F(k*k)*t**(k-1)/(1+t**k)**2


def potential_derivative(k, t):
    return F(k)*t**(k-1)/(1+t**k)-F(k)/(1+t)


def potential_second(k, t):
    if k == 1:
        return F(0)
    return F(k)*((k-1)*t**(k-2)-t**(2*k-2))/(1+t**k)**2+F(k)/(1+t)**2


def ring_product(a, b):
    masks = (0, 1, 2, 3)
    result = [0]*4
    for i, c in zip(masks, a):
        for j, d in zip(masks, b):
            if not i & j:
                result[i | j] += c*d
    return tuple(result)


def geometry_checks():
    matrix_columns = graph_values = derivative_points = 0
    for powers in ((1, 1), (2, 5), (5, 3)):
        m, n = powers
        graph = geometry.actual_graph(powers)
        for a, b, c, d in ((1, 0, 1, 0), (0, 1, 0, 1), (2, -3, -5, 7)):
            coordinates = (a, b, c, d, a**m, b**m, c**n, d**n)
            for equation in graph['equations']:
                value = sum(term['coefficient']*reduce(
                    lambda x, y: x*y, (coordinate**exponent for coordinate, exponent in zip(coordinates, term['exponents'])), 1)
                    for term in equation['polynomial'])
                assert value == 0
                graph_values += 1
        for unit in (False, True):
            algebra = geometry.fiber_algebra(powers, unit)
            basis = [tuple(pair) for pair in algebra['basis_exponents']]
            assert basis == [(i, j) for i in range(m) for j in range(n)]
            assert algebra['length'] == m*n
            assert algebra['geometric_support_count'] == (m*n if unit else 1)
            assert algebra['local'] == (not unit or m*n == 1)
            for axis, label in enumerate(('z', 'w')):
                entries = {(row, col): value for row, col, value in algebra['multiplication_matrices'][label]}
                for column, monomial in enumerate(basis):
                    multiplier = {(1, 0) if axis == 0 else (0, 1): 1}
                    image = quotient_multiply({monomial: 1}, multiplier, powers, unit)
                    assert [entries.get((row, column), 0) for row in range(m*n)] == [image.get(pair, 0) for pair in basis]
                    matrix_columns += 1
            if unit:
                jacobian = {(m-1, n-1): m*n}
                inverse = {(1, 1): F(1, m*n)}
                assert quotient_multiply(jacobian, inverse, powers, True) == {(0, 0): F(1)}
    for first in ((1, 0), (0, 1), (2, -3)):
        a, b = first
        point = (2*a, 0, -b, b)
        assert point[0]*point[1]+point[2]**2-point[3]**2 == 0
        assert point[1] == point[2]+point[3] == 0
    for second in ((1, 0), (0, 1), (-2, 5)):
        c, d = second
        point = (2*c, 0, d, d)
        assert point[0]*point[1]+point[2]**2-point[3]**2 == 0
        assert point[1] == point[2]-point[3] == 0
    pairs = ((1, 2, -3, 4), (0, -1, 5, 2), (2, 0, 0, -3))
    powers = (3, 5)
    pull = (1, 3, 5, 15)
    gysin = (15, 5, 3, 1)
    for a in pairs:
        for b in pairs:
            assert ring_product(a, b) == geometry.cup(a, b)
            pulled_a = tuple(c*x for c, x in zip(pull, a))
            left = tuple(c*x for c, x in zip(gysin, ring_product(pulled_a, b)))
            right = ring_product(a, tuple(c*x for c, x in zip(gysin, b)))
            assert left == right
    cycle = (2, -3, 5, 7)
    square = geometry.form_cycle_square(cycle, powers)
    x, y, u, v = map(F, square['point'])
    t, s = x*x+y*y, u*u+v*v
    for k, radius in ((3, t), (5, s)):
        assert potential_derivative(k, radius)+radius*potential_second(k, radius) == form_density(k, radius)-k*form_density(1, radius)
        derivative_points += 1
    assert square['pi_times_degree_two_difference'] == {
        '0,1': str(5*(form_density(3, t)-3*form_density(1, t))),
        '2,3': str(-3*(form_density(5, s)-5*form_density(1, s)))}
    assert square['pi_squared_times_degree_four_difference'] == {
        '0,1,2,3': str(7*(form_density(3, t)*form_density(5, s)-15*form_density(1, t)*form_density(1, s)))}
    h, k = potential_derivative(3, t)/2, potential_derivative(5, s)/2
    assert square['pi_times_degree_one_primitive'] == {
        '0': str(-5*y*h), '1': str(5*x*h), '2': str(3*v*k), '3': str(-3*u*k)}
    assert square['pi_squared_times_degree_three_primitive'] == {
        '0,1,2': str(-7*3*form_density(1, t)*v*k),
        '0,1,3': str(7*3*form_density(1, t)*u*k),
        '0,2,3': str(-7*y*h*form_density(5, s)),
        '1,2,3': str(7*x*h*form_density(5, s))}
    alpha, beta = F(2, 7), F(-3, 5)
    denominator = lcm(alpha.denominator, beta.denominator)
    rational = geometry.rational_cycle(alpha, beta)
    assert denominator == 35 and rational['integral_cycle_coefficients_Q_L1_L2_P'] == [0, -21, 10, 0]
    assert rational['integral_cycle_class'] == ['0', '10', '-21', '0']
    assert rational['integral_realization_of_original_class'] is False
    derived = geometry.actual_fibers((8, 8), (8, 8))['composition']['derived_zero_fiber']
    assert derived['powers'] == [64, 64] and derived['exact_length'] == 4096
    assert derived['allocated'] is False and 'zero_fiber' not in derived
    return dict(independent_graph_equation_values=graph_values,
        independent_quotient_operator_columns=matrix_columns,
        quotient_powers=[[1, 1], [2, 5], [5, 3]], identity_unit_fiber_local=True,
        independent_weighted_U_derivative_points=derivative_points,
        independent_weighted_U_W_difference_checked=True,
        rational_denominator=denominator, integral_numerator_cycle=[0, -21, 10, 0],
        division_receiver='CH^1(Q) tensor Q; no integral division',
        derived_scheme_dimension=4096, derived_scheme_allocated=False,
        Chow_authority='projective bundle formula twice over Q, independently checked written argument; not inferred from CW',
        integral_lattice_authority='product integral CW plus actual normalized periods',
        filtration_receiver='complex de Rham cohomology; Tate factors explicit, no new integral filtration subgroup',
        Gysin_variance='PD of actual proper pushforward; flat pullback is separate',
        integral_chain_fillings_from_U_W=False)


def encode(value):
    if type(value) is F:
        return str(value)
    if type(value) is dict:
        return {str(k): encode(v) for k, v in value.items()}
    if type(value) in (tuple, list):
        return [encode(v) for v in value]
    return value


def build_review(extra_pins):
    mandatory = ['AGENTS.md', 'theory354-scope.md', 'theory354-baseline.json',
        'theory354-blind-halo.json', 'theory354-source-packet.json',
        'theory354-source-reading.md', 'campaign-code/theory354/source-controls.py',
        'apoly/theory354_clock.py', 'theory354-clock.md', 'theory354-clock-evidence.json',
        'tests/test_theory354_clock.py',
        'apoly/theory354_geometry.py', 'theory354-geometry.md', 'theory354-geometry-evidence.json',
        'tests/test_theory354_geometry.py',
        'apoly/theory354_geometry_v2.py', 'theory354-geometry_v2.md', 'theory354-geometry_v2-evidence.json',
        'tests/test_theory354_geometry_v2.py',
        'theory354-geometry-correction.json', 'campaign-code/theory354/geometry-correction.py',
        'theory354-main-integration.md', 'theory354-publication-spec.json',
        'theory354-mechanism-contracts.json', 'theory354-mathematical-tests.json',
        'campaign-code/theory354/chow-premise.py', 'theory354-independent-review.md',
        'apoly/theory348_integral.py', 'apoly/theory353_geometry.py',
        'theory353-levy.md', 'apoly/theory353_levy.py']
    pins = [{'path': p, 'sha256': sha256((ROOT/p).read_bytes()).hexdigest()}
            for p in dict.fromkeys(mandatory+extra_pins)]
    by_path = {row['path']: row['sha256'] for row in pins}
    assert by_path['theory354-blind-halo.json'] == '536d997013d5d5f5adc0e76b754a6ecfc1761e6a06179fe0dcc96edb910f1148'
    assert by_path['theory354-source-packet.json'] == 'bad3e67785ec4c78055ca4de55ad21c64695893363b63f4b1d4ccbb50d17a7cf'
    specification = json.loads((ROOT/'theory354-publication-spec.json').read_text())
    assert type(specification['automatic_promotions']) is int and specification['automatic_promotions'] == 0
    assert specification['main_review'] == {'path': 'theory354-main-integration.md', 'sha256': by_path['theory354-main-integration.md']}
    assert {row['executor'] for row in specification['schemas']} == {'gamma-clock-finite-carrier', 'fixed-quadric-filtered-cycle-period'}
    assert all(row['proof'] == 'theory354-geometry_v2.md' for row in specification['components'] if row['slug'] in ('filtered-cycle', 'rational-cycle', 'scheme-fibers'))
    reconstruction = {'clock': clock_checks(), 'radial': radial_checks(),
                      'quantum': quantum_checks(), 'geometry': geometry_checks()}
    clock.verify_dependencies()
    for row in pins:
        assert sha256((ROOT/row['path']).read_bytes()).hexdigest() == row['sha256'], row['path']
    return dict(schema='Theory354IndependentMathematicalReview-v1', baseline=BASELINE, status='PASS',
        producer={'path': str(Path(__file__).relative_to(ROOT)), 'sha256': sha256(Path(__file__).read_bytes()).hexdigest()},
        pins=pins, reconstruction=reconstruction,
        root_specification_review='current geometry_v2 proofs and literal schemas selected; mathematical guards and residuals agree',
        primary_premise_check={'url': 'https://stacks.math.columbia.edu/tag/02TX',
             'selected_scope': 'rank-two projective bundle Chow group formula; apply to trivial bundles twice over Q',
             'authority': 'official page independently inspected; receiver-local ring identification separate'},
        authority='fresh advisory independent exact reconstruction and written universal proofs; root sole adjudicator',
        automatic_promotions=0, formal_kernel_checked=False, runtime_audit=False,
        owner_censuses_replayed=False, mathematical_family_count=1,
        issues_found_and_resolved=[{'issue': 'identity unit fiber Q was incorrectly tagged nonlocal',
                                   'resolution': 'local exactly when zero fiber or unit fiber has length1'},
                                  {'issue': 'g_u zero must not claim continuous positive-side extension',
                                   'resolution': 'finite-spectrum convention; positive-u limit infinite'}],
        residuals=['derived scheme allocation beyond64', 'numerical Gamma evaluation or sampling',
            'entropy theorem relative to actual conditional expectation', 'normalized diffuse RDIC',
            'nonabelian/infinite carrier', 'original norm or period-radius improvement',
            'general five/seven fillers and generic filtered/Floer/cochain producers',
            'all15 standing gates'],
        reopening=['changed carrier, incidence, cell metric or integral quotient',
            'changed Gamma normalization, branch, law or trace',
            'changed cycle field, orientation, variance or saturation',
            'new actual relative-family, entropy or allocation producer'])


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--probe', action='store_true')
    parser.add_argument('--freeze', action='store_true')
    parser.add_argument('--pin', action='append', default=[])
    args = parser.parse_args()
    if args.probe == args.freeze:
        parser.error('choose exactly one of --probe or --freeze')
    if args.probe:
        print(json.dumps(encode(dict(clock=clock_checks(), radial=radial_checks(),
                         quantum=quantum_checks(), geometry=geometry_checks())), indent=2, sort_keys=True))
    else:
        receipt = build_review(args.pin)
        target = ROOT/'theory354-independent-review.json'
        with target.open('x') as stream:
            stream.write(json.dumps(encode(receipt), indent=2, sort_keys=True)+'\n')
        print(json.dumps({'path': target.name, 'sha256': sha256(target.read_bytes()).hexdigest(),
                          'automatic_promotions': 0}, sort_keys=True))
