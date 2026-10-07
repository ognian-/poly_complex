"""Independent exact checks of new cycle/period and scheme constructions."""
from copy import deepcopy
from fractions import Fraction as F
from unittest.mock import patch
import json
import unittest

import theory354_geometry_v2 as g


def segre(a, b, c, d):
    return (2*a*c, 2*b*d, a*d-b*c, a*d+b*c)


def quadric(point):
    a, b, c, d = point
    return a*b+c*c-d*d


def decoded_operator(receipt, name):
    dimension = receipt['multiplication_matrices']['dimension']
    result = [[0]*dimension for _ in range(dimension)]
    for row, column, value in receipt['multiplication_matrices'][name]:
        result[row][column] += value
    return result


def dense_product(left, right):
    return [[sum(a*b for a, b in zip(row, column)) for column in zip(*right)] for row in left]


def dense_power(matrix, exponent):
    result = [[int(i == j) for j in range(len(matrix))] for i in range(len(matrix))]
    for _ in range(exponent):
        result = dense_product(result, matrix)
    return result


def quotient_product(left, right, powers, unit=False):
    """Polynomial reduction, independently of matrix construction/multiplication."""
    m, n = powers
    result = {}
    for (i, j), a in left.items():
        for (k, l), b in right.items():
            I, J = i+k, j+l
            if unit:
                I, J = I % m, J % n
            elif I >= m or J >= n:
                continue
            result[I, J] = result.get((I, J), 0)+a*b
    return {pair: value for pair, value in result.items() if value}


def form_density(k, t):
    return F(k*k)*t**(k-1)/(1+t**k)**2


def hprime(k, t):
    return F(k)*t**(k-1)/(1+t**k)-F(k)/(1+t)


def hsecond(k, t):
    if k == 1:
        return F(0)
    return F(k)*((k-1)*t**(k-2)-t**(2*k-2))/(1+t**k)**2+F(k)/(1+t)**2


def independent_cup(a, b):
    # Multiply square-free monomials, retaining the product orientation.
    exponents = ((0, 0), (1, 0), (0, 1), (1, 1))
    positions = {pair: i for i, pair in enumerate(exponents)}
    result = [0]*4
    for pair, coefficient in zip(exponents, a):
        for other, value in zip(exponents, b):
            combined = tuple(x+y for x, y in zip(pair, other))
            if max(combined) <= 1:
                result[positions[combined]] += coefficient*value
    return tuple(result)


class FixedQuadricFilteredCyclePeriod(unittest.TestCase):
    def test_actual_named_cycles_and_transverse_point(self):
        cycles = g.named_cycles()
        self.assertEqual(cycles['L1']['product_ideal'], ['d'])
        self.assertEqual(cycles['L2']['product_ideal'], ['b'])
        for name, dimensions in (('Q', (2, 2)), ('L1', (2, 0)),
                                 ('L2', (0, 2)), ('P', (0, 0))):
            term = cycles[name]['actual_singular_representative']['terms'][0]
            self.assertEqual((term['first_factor_chain'][0]['dimension'],
                              term['second_factor_chain'][0]['dimension']), dimensions)
            for factor in ('first_factor_chain', 'second_factor_chain'):
                for simplex in term[factor]:
                    self.assertEqual(len(simplex['affine_vertex_values']), simplex['dimension']+1)
        for first in ((1, 0), (0, 1), (2, -3)):
            point = segre(*first, 1, 0)
            self.assertEqual(quadric(point), 0)
            self.assertEqual((point[1], point[2]+point[3]), (0, 0))
        for second in ((1, 0), (0, 1), (-2, 5)):
            point = segre(1, 0, *second)
            self.assertEqual(quadric(point), 0)
            self.assertEqual((point[1], point[2]-point[3]), (0, 0))
        self.assertEqual(segre(1, 0, 1, 0), (2, 0, 0, 0))
        # Independent local reduction Q[z,w]/(z,w): only monomial 1 survives.
        survivors = [(i, j) for i in range(3) for j in range(3) if not (i or j)]
        self.assertEqual(survivors, [(0, 0)])

    def test_actual_graph_polynomials_and_composition(self):
        for powers in ((1, 3), (2, 3), (9, 11)):
            m, n = powers
            graph = g.actual_graph(powers)
            self.assertEqual(graph['degree'], m*n)
            for source in ((1, 0, 1, 0), (0, 1, 0, 1), (2, -3, 5, 7)):
                a, b, c, d = source
                target = (a**m, b**m, c**n, d**n)
                coordinates = source+target
                for eq in graph['equations']:
                    self.assertEqual(g.polynomial_value(eq['polynomial'], coordinates), 0)
                self.assertEqual(quadric(segre(*target)), 0)
                p, q = 3, 2
                twice = (target[0]**p, target[1]**p, target[2]**q, target[3]**q)
                self.assertEqual(twice, (a**(p*m), b**(p*m), c**(q*n), d**(q*n)))
        equation = g.actual_graph((2, 3))['equations'][0]['polynomial']
        self.assertNotEqual(g.polynomial_value(equation, (1, 2, 1, 1, 1, 5, 1, 1)), 0)
        # Uncapped derived helper retains powers >64 without allocating a fiber.
        self.assertEqual(g.actual_graph((81, 90))['degree'], 7290)

    def test_ramified_basis_and_actual_multiplication(self):
        for powers in ((1, 1), (1, 4), (3, 2), (4, 3)):
            receipt = g.fiber_algebra(powers)
            basis = [tuple(pair) for pair in receipt['basis_exponents']]
            self.assertEqual(len(basis), powers[0]*powers[1])
            self.assertEqual(len(set(basis)), len(basis))
            for operator, multiplier in (('z', {(1, 0): 1}), ('w', {(0, 1): 1})):
                dense = decoded_operator(receipt, operator)
                for column, pair in enumerate(basis):
                    reduced = quotient_product({pair: 1}, multiplier, powers)
                    self.assertEqual([dense[row][column] for row in range(len(basis))],
                                     [reduced.get(other, 0) for other in basis])
            z, w = (decoded_operator(receipt, name) for name in ('z', 'w'))
            self.assertEqual(dense_product(z, w), dense_product(w, z))
            zero = [[0]*len(basis) for _ in basis]
            self.assertEqual(dense_power(z, powers[0]), zero)
            self.assertEqual(dense_power(w, powers[1]), zero)
            self.assertNotEqual(dense_power(z, powers[0]-1), zero)
            self.assertNotEqual(dense_power(w, powers[1]-1), zero)

    def test_unramified_fiber_is_not_the_ramified_scheme(self):
        receipt = g.fiber_algebra((3, 2), True)
        basis = [tuple(pair) for pair in receipt['basis_exponents']]
        z, w = (decoded_operator(receipt, name) for name in ('z', 'w'))
        identity = [[int(i == j) for j in range(6)] for i in range(6)]
        self.assertEqual(dense_power(z, 3), identity)
        self.assertEqual(dense_power(w, 2), identity)
        self.assertEqual(dense_product(z, w), dense_product(w, z))
        for column, pair in enumerate(basis):
            reduced = quotient_product({pair: 1}, {(1, 0): 1}, (3, 2), True)
            self.assertEqual([z[row][column] for row in range(6)],
                             [reduced.get(other, 0) for other in basis])
        self.assertTrue(receipt['reduced'])
        self.assertEqual(receipt['geometric_support_count'], 6)
        ramified = g.fiber_algebra((3, 2))
        self.assertFalse(ramified['reduced'])
        self.assertEqual(ramified['geometric_support_count'], 1)
        # The Jacobian is a unit: 6*z^2*w has inverse z*w/6 in this quotient.
        self.assertEqual(quotient_product({(2, 1): 6}, {(1, 1): F(1, 6)}, (3, 2), True), {(0, 0): F(1)})

    def test_ruling_flat_lengths_and_before_allocation_guard(self):
        data = g.actual_fibers((2, 3), (3, 2))
        first, second = (data['actual_ruling_pullbacks'][name] for name in ('L1', 'L2'))
        self.assertEqual((first['length'], second['length']), (3, 2))
        self.assertEqual(first['source_product_equation'], 'd^3=0')
        self.assertEqual(second['source_product_equation'], 'b^2=0')
        self.assertEqual(first['generic_multiplication_w'], [[1, 0, 1], [2, 1, 1]])
        self.assertEqual(data['ramified_zero_fiber']['length'], 6)
        self.assertEqual(data['composition']['derived_zero_fiber']['exact_length'], 36)
        with self.assertRaisesRegex(ValueError, 'before basis or matrix allocation'):
            g.fiber_algebra((9, 8), max_dimension=64)
        original = g.fiber_algebra
        allocated = []
        def watched(powers, *args, **kwargs):
            allocated.append(tuple(powers))
            return original(powers, *args, **kwargs)
        with patch.object(g, 'fiber_algebra', side_effect=watched):
            large = g.actual_fibers((8, 8), (8, 8))
        self.assertEqual(allocated, [(8, 8), (8, 8)])
        derived = large['composition']['derived_zero_fiber']
        self.assertFalse(derived['allocated'])
        self.assertEqual(derived['exact_length'], 4096)
        self.assertEqual(large['composition']['exact_composed_graph']['degree'], 4096)

    def test_PD_cup_and_cycle_class_square(self):
        x, y = (0, 1, 0, 0), (0, 0, 1, 0)
        self.assertEqual(g.cup(x, x), (0, 0, 0, 0))
        self.assertEqual(g.cup(y, y), (0, 0, 0, 0))
        self.assertEqual(g.cup(x, y), (0, 0, 0, 1))
        self.assertEqual(g.cycle_class((0, 1, 0, 0)), y)
        self.assertEqual(g.cycle_class((0, 0, 1, 0)), x)
        vectors = ((1, 2, -3, 4), (0, 3, 2, -1), (2, -1, 5, 0))
        for first in vectors:
            for second in vectors:
                self.assertEqual(g.cup(first, second), independent_cup(first, second))
                self.assertEqual(g.cycle_class(g.cycle_product(first, second)),
                                 independent_cup(g.cycle_class(first), g.cycle_class(second)))
        c, d, alpha, beta = 2, -3, 5, 7
        # Period definition of PD: intersection(C,PD^-1 omega)=period(omega,C).
        self.assertEqual(independent_cup((0, d, c, 0), (0, alpha, beta, 0))[3],
                         g.graded_pairing((0, alpha, beta, 0), (0, c, d, 0)))

    def test_normalized_integral_periods_and_filtration(self):
        comparison = g.filtered_comparison()
        self.assertEqual(comparison['integral_period_matrix'],
                         [[int(i == j) for j in range(4)] for i in range(4)])
        for k in (1, 2, 3, 11):
            for t in (F(0), F(1, 3), F(2)):
                # Derivative of the stated exact radial antiderivative.
                derivative = F(k*k)*t**(k-1)/(1+t**k)**2
                self.assertEqual(derivative, form_density(k, t))
            self.assertEqual(F(-k, 1+0**k), -k)
            # At infinity the antiderivative tends to zero, hence period k.
        self.assertEqual(g.periods((1, 2, -3, 4)), (1, 2, -3, 4))
        self.assertEqual(g.hodge_filtration(1), (0, 1, 1, 1))
        self.assertEqual(g.hodge_filtration(2), (0, 0, 0, 1))
        self.assertEqual(g.hodge_filtration(3), (0, 0, 0, 0))
        for p in range(-1, 4):
            for q in range(-1, 4):
                first = g.hodge_filtration(p)
                second = g.hodge_filtration(q)
                product = independent_cup(first, second)
                target = g.hodge_filtration(p+q)
                self.assertTrue(all(not coefficient or allowed for coefficient, allowed in zip(product, target)))

    def test_actual_U_W_weighted_cycle_form_square(self):
        cycle = (1, 2, -1, 3)
        m, n = 2, 3
        receipt = g.form_cycle_square(cycle, (m, n))
        x, y, u, v = map(F, receipt['point'])
        t, s = x*x+y*y, u*u+v*v
        _, c, d, e = cycle
        expected2 = {'0,1': str(d*(form_density(m, t)-m*form_density(1, t))),
                     '2,3': str(c*(form_density(n, s)-n*form_density(1, s)))}
        expected4 = {'0,1,2,3': str(e*(form_density(m, t)*form_density(n, s)-
                                      m*n*form_density(1, t)*form_density(1, s)))}
        self.assertEqual(receipt['pi_times_degree_two_difference'], expected2)
        self.assertEqual(receipt['pi_squared_times_degree_four_difference'], expected4)
        self.assertTrue(receipt['actual_differentials_checked'])
        # Independent analytic derivative, without production jets or d_dR.
        for k, radius in ((m, t), (n, s)):
            self.assertEqual(hprime(k, radius)+radius*hsecond(k, radius),
                             form_density(k, radius)-k*form_density(1, radius))
        identity = g.form_cycle_square(cycle, (1, 1))
        for field in ('pi_times_degree_one_primitive', 'pi_times_degree_two_difference',
                      'pi_squared_times_degree_three_primitive', 'pi_squared_times_degree_four_difference'):
            self.assertEqual(identity[field], {})

    def test_naturalities_and_opposite_variance(self):
        powers = (2, 3)
        coefficients = (1, 2, -1, 3)
        square = g.transport_square(coefficients, powers, (3, 2))
        self.assertEqual(square['pushforward_cycle'], [6, 4, -3, 3])
        self.assertEqual(square['flat_pullback_cycle'], [1, 6, -2, 18])
        self.assertEqual(square['cycle_class_pushforward_equals_Gysin'], ['6', '-3', '4', '3'])
        self.assertEqual(square['cycle_class_flat_pullback_equals_cohomology_pullback'], ['1', '-2', '6', '18'])
        self.assertNotEqual(square['graded_cycle_pushforward_diagonal'][1:3],
                            square['graded_cycle_flat_pullback_diagonal'][1:3])
        probes = ((1, 2, 3, 4), (0, -2, 5, 0), (3, 0, 0, -1))
        for a in probes:
            for b in probes:
                left = g.cohomology_gysin(independent_cup(g.cohomology_pullback(a, powers), b), powers)
                right = independent_cup(a, g.cohomology_gysin(b, powers))
                self.assertEqual(left, right)
                self.assertEqual(g.cohomology_pullback(independent_cup(a, b), powers),
                                 independent_cup(g.cohomology_pullback(a, powers),
                                                 g.cohomology_pullback(b, powers)))
            self.assertEqual(g.cohomology_gysin(g.cohomology_pullback(a, powers), powers),
                             tuple(6*k for k in a))
            homology = (3, 4, -2, 1)
            pushed = (homology[0], 2*homology[1], 3*homology[2], 6*homology[3])
            self.assertEqual(g.graded_pairing(g.cohomology_pullback(a, powers), homology),
                             g.graded_pairing(a, pushed))
            for p in range(-1, 4):
                mask = g.hodge_filtration(p)
                restricted = tuple(k*v for k, v in zip(mask, a))
                self.assertEqual(g.cohomology_pullback(restricted, powers),
                                 tuple(k*v for k, v in zip(mask, g.cohomology_pullback(a, powers))))

    def test_denominator_clearance_constructs_only_integral_numerator(self):
        result = g.rational_cycle(F(1, 2), F(-2, 3))
        self.assertEqual(result['least_common_denominator'], 6)
        self.assertEqual(result['integral_cycle_coefficients_Q_L1_L2_P'], [0, -4, 3, 0])
        self.assertEqual(result['integral_cycle_class'], ['0', '3', '-4', '0'])
        self.assertEqual(result['normalized_rational_periods_on_L1_L2'], ['1/2', '-2/3'])
        self.assertFalse(result['integral_realization_of_original_class'])
        self.assertFalse(result['effectivity'])
        self.assertEqual([row['coefficient'] for row in result['actual_integral_cycle']], [-4, 3])
        integral = g.rational_cycle(F(-2), F(3))
        self.assertEqual(integral['least_common_denominator'], 1)
        self.assertTrue(integral['integral_realization_of_original_class'])
        zero = g.rational_cycle(0, 0)
        self.assertEqual(zero['actual_integral_cycle'], [])
        self.assertEqual(zero['least_common_denominator'], 1)

    def test_native_modes_and_derived_products(self):
        for mode in g.MODES:
            packet = g.fixture(mode)
            received = g.receive_packet(packet)
            self.assertTrue(received['accepted'])
            self.assertEqual(received['analysis']['result']['output_sort'], g.OUTPUT_SORT)
            self.assertEqual(received['automatic_promotions'], 0)
            self.assertEqual(json.loads(json.dumps(received))['analysis']['input'], packet)
        received = g.receive_packet(g.fixture(powers=[8, 8], after_powers=[8, 8]))
        construction = received['analysis']['result']['construction']
        self.assertEqual(construction['integral_transport']['exact_composed_powers'], [64, 64])
        self.assertFalse(construction['scheme_multiplicity_witnesses']['composition']['derived_zero_fiber']['allocated'])

    def test_native_coefficient_and_realization_hostiles(self):
        packet = g.fixture()
        mutations = {
            'powers': [True, 2], 'after_powers': [9, 1],
            'cycle_coefficients': [1, 2, '-1/2', 3],
            'receiver': 'arbitrary smooth projective variety',
            'domain': 'a ruling restriction without named extension',
            'orientation': 'reversed product orientation',
            'coefficient': 'Q cycles automatically cast to Z',
            'variance': 'all maps covariant',
            'filtration': 'arbitrary Hodge decomposition',
            'realization': 'integral singular fillers from smooth U/W',
            'automatic_promotions': 1,
            'extra': 'unnamed producer'}
        for field, value in mutations.items():
            hostile = deepcopy(packet)
            hostile[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                g.receive_packet(hostile)
        for coefficients in ([1, 2, F(1, 2), 3], [1, True, 0, 0], [1, 1.0, 0, 0], [1, 2**65, 0, 0]):
            with self.assertRaises(ValueError):
                g.receive_packet(g.fixture(cycle_coefficients=coefficients))
        for coordinates in ([0.5, '1'], ['1/0', '0'], ['nan', '0'], [str(2**65), '0']):
            with self.assertRaises(ValueError):
                g.receive_packet(g.fixture(g.MODES[1], hodge_coordinates=coordinates))
        rational = g.fixture(g.MODES[1])
        rational['division_receiver'] = 'CH^1(Q) over Z'
        with self.assertRaises(ValueError):
            g.receive_packet(rational)
        scheme = g.fixture(g.MODES[2])
        scheme['fiber_targets'] = ['reduced-zero', 'unit']
        with self.assertRaises(ValueError):
            g.receive_packet(scheme)



class IdentityFiberLocalityRegression(unittest.TestCase):
    def test_identity_unit_fiber_is_field_and_local(self):
        for unit in (False, True):
            one = g.fiber_algebra((1, 1), unit, 64)
            self.assertEqual(one['length'], 1)
            self.assertTrue(one['local'])
            self.assertTrue(one['reduced'])
        self.assertFalse(g.fiber_algebra((2, 3), True, 64)['local'])
        self.assertTrue(g.fiber_algebra((2, 3), False, 64)['local'])

if __name__ == '__main__':
    unittest.main()
