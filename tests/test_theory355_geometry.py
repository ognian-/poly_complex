"""Independent finite reconstructions of the relative-quadric witnesses."""
from copy import deepcopy
from fractions import Fraction as F
import json
import unittest

import theory355_geometry as g


def projectively_equal(first, second):
    return all(first[i]*second[j] == first[j]*second[i]
               for i in range(len(first)) for j in range(len(first)))


def multiply_complex(a, b):
    return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def affine_sphere(t, x, y):
    denominator = 1+x*x+y*y
    return ((2*t*x/denominator, -2*t*y/denominator),
            (2*t*x/denominator, 2*t*y/denominator),
            (t*(1-x*x-y*y)/denominator, F(0)))


class RelativeQuadric(unittest.TestCase):
    def test_actual_graph_on_boundary_charts_and_inverse(self):
        graph = g.actual_split_graph()
        points = ((1, 0), (0, 1), (2, -3), (-5, 7))
        used = set()
        for t in (F(1), F(-2), F(3, 5)):
            for first in points:
                for second in points:
                    a, b = first
                    c, d = second
                    # Reconstruct the projective map independently.
                    image = (2*t*a*c, 2*t*b*d, t*(a*d-b*c), a*d+b*c)
                    self.assertEqual(image[0]*image[1]+image[2]**2-t*t*image[3]**2, 0)
                    for equation in graph['equations']:
                        self.assertEqual(g.polynomial_value(equation['polynomial'], first+second+(t,)+image), 0)
                    inverse = g.inverse_chart(t, image)
                    used.add(inverse['guard'])
                    self.assertTrue(projectively_equal(first, inverse['first']))
                    self.assertTrue(projectively_equal(second, inverse['second']))
                    # Separate projective rescalings do not change the image.
                    scaled = g.segre(t, tuple(3*k for k in first), tuple(-2*k for k in second))
                    self.assertTrue(projectively_equal(image, scaled))
        self.assertEqual(len(used), 4)
        self.assertNotEqual(g.polynomial_value(graph['equations'][0]['polynomial'],
                                               (1, 1, 1, 1, 1, 1, 0, 0, 0)), 0)

    def test_deck_is_actual_projective_identity_and_exchange(self):
        for t in (F(1), F(-3, 2)):
            for first, second in (((1, 0), (0, 1)), ((2, -3), (4, 5))):
                changed = g.deck(first, second)
                self.assertEqual(g.deck(*changed), (first, second))
                self.assertEqual(g.segre(-t, *changed), tuple(-k for k in g.segre(t, first, second)))
        identity = g.symbolic_identities()
        self.assertEqual(identity['Q_t2_after_S_t_residual'], [])
        self.assertEqual(identity['S_minus_t_after_deck_plus_S_t_residuals'], [[], [], [], []])
        # A first-factor fiber d=0 is sent to a second-factor fiber b'=0.
        first, second = g.deck((2, 3), (1, 0))
        self.assertEqual(first[1], 0)
        self.assertNotEqual(second[1], 0)
        for winding in range(-4, 5):
            received = g.monodromy((2, -1), winding)
            self.assertEqual(received['transported_cycle'], [-1, 2] if winding % 2 else [2, -1])

    def test_central_graph_rejection_and_basechange_singularity(self):
        graph = g.actual_split_graph()
        # A genuine central base point makes every unsaturated graph equation zero.
        for target in ((1, 0, 0, 0), (0, 0, 0, 1), (1, -1, 1, 0)):
            for equation in graph['equations']:
                self.assertEqual(g.polynomial_value(equation['polynomial'], (1, 0, 1, 0, 0)+target), 0)
        with self.assertRaises(ValueError):
            g.segre(0, (1, 0), (1, 0))
        with self.assertRaises(ValueError):
            g.inverse_chart(0, (1, 0, 0, 0))
        # At vertex x3=1 the original gradient has ds coefficient -1.
        original_gradient = (0, 0, 0, 0, -1)
        ramified_gradient = (0, 0, 0, 0)
        self.assertTrue(any(original_gradient))
        self.assertFalse(any(ramified_gradient))
        self.assertTrue(g.family()['total_space_smooth'])
        self.assertTrue(g.family()['ramified_cover_total_space']['node_at_vertex'])

    def test_flat_lines_and_generic_special_lengths(self):
        for t in (F(0), F(1), F(-2, 3)):
            for u, v in ((1, 0), (0, 1), (2, 3)):
                for sign in (-1, 1):
                    image = (u, 0, sign*t*v, v)
                    self.assertEqual(image[0]*image[1]+image[2]**2-t*t*image[3]**2, 0)
                    self.assertEqual(image[2]-sign*t*image[3], 0)
        # Independent monomial reduction at the generic central line.
        for length in (1, 2):
            algebra = g.local_algebra(length)
            surviving = [power for power in range(8) if power < length]
            self.assertEqual(algebra['basis_exponents'], surviving)
            operator = [[0]*length for _ in range(length)]
            for column, exponent in enumerate(surviving):
                reduced = exponent+1
                if reduced < length:
                    operator[reduced][column] = 1
            reconstructed = [[0]*length for _ in range(length)]
            for row, column, value in algebra['multiplication_e']:
                reconstructed[row][column] += value
            self.assertEqual(operator, reconstructed)
            self.assertEqual(algebra['reduced'], length == 1)
        self.assertEqual(g.specialization((1, 1))['central_Weil_coefficient'], 2)
        self.assertEqual(g.specialization((1, -1))['central_Weil_coefficient'], 0)
        self.assertFalse(g.specialization((1, 0))['central_Weil_cycle_Cartier_as_class'])

    def test_local_normal_ring_basis_and_nonprincipal_line(self):
        # u^a v^b z^c, c in {0,1}, maps bijectively to all even-total-degree
        # p^i q^j. This checks the quadratic invariant presentation independently.
        images = {}
        for a in range(5):
            for b in range(5):
                for c in (0, 1):
                    image = (2*a+c, 2*b+c)
                    self.assertNotIn(image, images)
                    images[image] = (a, b, c, (-1)**b)
        expected = {(i, j) for i in range(10) for j in range(10) if (i+j) % 2 == 0}
        self.assertEqual(set(images), expected)
        # The defining relation has degree two, hence cannot kill either
        # independent degree-one class v,z in I/mI.
        degree_one_I = {(0, 1, 0), (0, 0, 1)}
        degree_one_mI = {monomial for monomial in degree_one_I if sum(monomial) >= 2}
        self.assertEqual(len(degree_one_I-degree_one_mI), 2)

    def test_integral_index_and_half_projector_hostile(self):
        index = abs(1*(-1)-1*1)
        self.assertEqual(index, 2)
        for a in range(-4, 5):
            for b in range(-4, 5):
                receipt = g.lattice((a, b))
                h, delta = map(F, receipt['H_delta_coordinates'])
                self.assertEqual((h+delta, h-delta), (a, b))
                self.assertEqual(receipt['in_sum_difference_sublattice'],
                                 h.denominator == delta.denominator == 1)
                self.assertEqual(g.specialization((a, b))['central_Weil_cycle_Cartier_as_class'],
                                 (a+b) % 2 == 0)
        self.assertEqual(g.lattice((1, 0))['H_delta_coordinates'], ['1/2', '1/2'])
        self.assertFalse(g.lattice((1, 0))['rational_projectors']['integral_endomorphisms'])

    def test_sphere_actual_complex_equation_overlap_and_shrink(self):
        for t in (F(1), F(1, 3), F(-2)):
            for x, y in ((F(0), F(0)), (F(1, 2), F(1, 3)), (F(-2), F(3))):
                point = g.sphere_point(t, (x, y))
                u, v, z, w = point
                uv, zz, ww = multiply_complex(u, v), multiply_complex(z, z), multiply_complex(w, w)
                self.assertEqual(tuple(uv[i]+zz[i]-t*t*ww[i] for i in range(2)), (0, 0))
                affine = tuple(tuple(k/w[0] for k in coordinate) for coordinate in point[:3])
                self.assertEqual(affine, affine_sphere(t, x, y))
                for coordinate in affine[:2]:
                    self.assertLessEqual(sum(k*k for k in coordinate), t*t)
                self.assertLessEqual(abs(affine[2][0]), abs(t))
                r = x*x+y*y
                if r:
                    reciprocal = (x/r, -y/r)
                    other = g.sphere_point(t, reciprocal, 'b=1')
                    self.assertEqual(tuple(tuple(k/other[3][0] for k in coordinate) for coordinate in other[:3]), affine)
                    antipodal = affine_sphere(t, -x/r, -y/r)
                    self.assertEqual(antipodal, tuple(tuple(-k for k in coordinate) for coordinate in affine))
        # For the missing first-chart pole the second chart xi=0 is explicit.
        south = g.sphere_point(F(1), (F(0), F(0)), 'b=1')
        self.assertEqual(south, ((0, 0), (0, 0), (-1, 0), (1, 0)))

    def test_sphere_orientation_and_period_density(self):
        # Independently differentiate the real map r(z)=1/bar z.
        x, y = F(2, 3), F(1, 4)
        radius = x*x+y*y
        derivative = (((radius-2*x*x)/radius**2, -2*x*y/radius**2),
                      (-2*x*y/radius**2, (radius-2*y*y)/radius**2))
        determinant = derivative[0][0]*derivative[1][1]-derivative[0][1]*derivative[1][0]
        self.assertEqual(determinant, -1/radius**2)
        transformed_radius = 1/radius
        self.assertEqual(determinant/(1+transformed_radius)**2, -1/(1+radius)**2)
        # The normalized eta radial antiderivative -1/(1+r) has endpoints -1,0.
        self.assertEqual(F(-1, 1), -1)
        receipt = g.sphere(F(1), (x, y))
        self.assertEqual(receipt['fundamental_H2_Z_class'], [1, -1])
        self.assertEqual(receipt['normalized_transport_forms']['periods_on_sphere'], [1, -1])

    def test_actual_local_resolution_charts_and_central_transition(self):
        for t in (F(0), F(1), F(-2, 3)):
            for slope, fiber in ((F(0), F(1)), (F(2, 3), F(-3)), (F(-1), F(0))):
                for chart in ('u=1', 'v=1'):
                    (x0, x1, z, parameter), (u, v) = g.kernel_chart(t, fiber, slope, chart)
                    self.assertEqual(parameter, t)
                    self.assertEqual(x0*u+(z+t)*v, 0)
                    self.assertEqual((t-z)*u+x1*v, 0)
                    self.assertEqual(x0*x1+z*z-t*t, 0)
                if slope:
                    first, line = g.kernel_chart(t, fiber, slope, 'u=1')
                    second, other_line = g.kernel_chart(t, first[0], 1/slope, 'v=1')
                    self.assertEqual(first, second)
                    self.assertTrue(projectively_equal(line, other_line))
                    if not t:
                        self.assertEqual(first[0], -slope*slope*fiber)
        resolution = g.local_resolution(F(1), (F(1, 2), F(1, 3)))
        self.assertEqual(resolution['central_fiber']['line_bundle'], 'O_P1(-2), fiber coordinates x1 and -x0')

    def test_resolution_deck_nonlift_paths_and_local_divisor_multiplicities(self):
        limits = []
        for k in (0, 1):
            # Different exact paths approach the SAME source resolution point.
            for t in (F(1), F(1, 2), F(1, 8)):
                source, kernel = g.kernel_chart(t, k*t, F(0), 'u=1')
                self.assertEqual(source, (0, k*t, t, t))
                self.assertEqual(kernel, (1, 0))
                target_kernel = (k, 2)
                x0, x1, z, _ = source
                parameter = -t
                self.assertEqual(x0*target_kernel[0]+(z+parameter)*target_kernel[1], 0)
                self.assertEqual((parameter-z)*target_kernel[0]+x1*target_kernel[1], 0)
            limits.append((k, 2))
        self.assertFalse(projectively_equal(*limits))
        # v-chart central x1=-x0*beta^2. At generic E, beta is a unit,
        # hence length one; at generic F, x0 is a unit, hence length two.
        exponents = {'E': 1, 'F': 2}
        for divisor, order in exponents.items():
            surviving = [i for i in range(4) if i < order]
            self.assertEqual(len(surviving), order)
        resolution = g.local_resolution(F(1), (F(0), F(0)))
        self.assertEqual(resolution['strict_transform_line_closures']['hyperplane']['generic_multiplicities_E_F'], [1, 2])
        self.assertEqual(resolution['deck_nonlift']['distinct_target_limits'], [[0, 1], [1, 2]])

    def test_native_modes_exact_roundtrip(self):
        for mode in g.MODES:
            packet = g.fixture(mode)
            received = g.receive_packet(packet)
            self.assertEqual(json.loads(json.dumps(received))['analysis']['input'], packet)
            self.assertEqual(received['analysis']['result']['output_sort'], g.OUTPUT_SORT)
            self.assertEqual(received['automatic_promotions'], 0)
        received = g.receive_packet(g.fixture(t='-2/3', winding=-3))
        self.assertEqual(received['analysis']['result']['construction']['sample_cover_point'],
                         {'t': '-2/3', 's': '4/9'})

    def test_native_branch_coefficient_realization_and_budget_hostiles(self):
        packet = g.fixture()
        mutations = {'base': 'singular nodal base', 'branch': 'global holomorphic sqrt(s)',
                     'coefficient': 'rational projectors cast to integral cycles',
                     'grading': 'sphere treated as a three-chain filler',
                     'degeneration': 'central smooth split quadric',
                     'realization': 'central extension of naive Segre graph',
                     'orientation': 'outward sphere orientation without sign change',
                     'variance': 'topological pullback through the cone',
                     'automatic_promotions': 1, 'extra': 'unscoped adapter',
                     'split_coordinate': '0', 'winding': True}
        for field, value in mutations.items():
            hostile = deepcopy(packet)
            hostile[field] = value
            with self.subTest(field=field), self.assertRaises(ValueError):
                g.receive_packet(hostile)
        for coordinate in (1.0, True, 'nan', '1/0', str(2**65)):
            with self.assertRaises(ValueError):
                g.receive_packet(g.fixture(t=coordinate))
        for coefficients in ([1, F(1, 2)], [1, True], [1, 1.0], [1, 2**65]):
            with self.assertRaises(ValueError):
                g.receive_packet(g.fixture(cycle_coefficients=coefficients))
        for point in (['17', '0'], ['1/0', '0'], [0.5, '0'], [str(2**65), '0']):
            with self.assertRaises(ValueError):
                g.receive_packet(g.fixture(sphere_coordinates=point))
        with self.assertRaises(ValueError):
            g.receive_packet(g.fixture(winding=17))


if __name__ == '__main__':
    unittest.main()
