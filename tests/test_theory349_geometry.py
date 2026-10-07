"""Independent exact map, orientation and unnormalized singular-chain checks."""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import unittest
import theory349_geometry as g


def gauss_add(x, y): return (x[0]+y[0], x[1]+y[1])
def gauss_scale(x, q): return (q*x[0], q*x[1])
def gauss_mul(x, y): return (x[0]*y[0]-x[1]*y[1], x[0]*y[1]+x[1]*y[0])


def independent_point(r, s, quarter):
    phase = ((1, 0), (0, 1), (-1, 0), (0, -1))[quarter % 4]
    inverse = (phase[0], -phase[1])
    ac, bd = ((1-r)*(1-s), 0), (r*s, 0)
    ad, bc = gauss_scale(inverse, (1-r)*s), gauss_scale(phase, r*(1-s))
    return (gauss_scale(ac, 2), gauss_scale(bd, 2),
            gauss_add(ad, gauss_scale(bc, -1)), gauss_add(ad, bc))


def independent_faces(chain):
    out = defaultdict(int)
    for c, s in chain:
        for i in range(len(s)):
            face = s[:i]+s[i+1:]
            if len(set(v for v, _ in face)) == 1:
                face = ((face[0][0], 0),)*len(face)
            elif len(set(angle for _, angle in face)) == 1:
                face = tuple((v, 0) for v, _ in face)
            out[face] += c*(-1)**i
    return {s: c for s, c in out.items() if c}


class ActualQuadric(unittest.TestCase):
    def test_actual_segre_identity_and_all_inverse_charts(self):
        charts = set()
        for a, b, c, d in product((-2, -1, 0, 1, 2), repeat=4):
            if (a == b == 0) or (c == d == 0): continue
            x = g.segre(a, b, c, d)
            self.assertEqual(x[0]*x[1]+x[2]**2-x[3]**2, 0)
            left, right = g.inverse_segre(x)
            self.assertTrue(g.projectively_equal(left, (a, b)))
            self.assertTrue(g.projectively_equal(right, (c, d)))
            self.assertTrue(g.projectively_equal(g.segre(*left, *right), x))
            matrix = ((x[0], x[2]+x[3]), (-x[2]+x[3], x[1]))
            charts.add(next((i, j) for i in range(2) for j in range(2) if matrix[i][j]))
        self.assertEqual(charts, {(0, 0), (0, 1), (1, 0), (1, 1)})
        self.assertEqual(g.segre_certificate()['quadric_substitution_residual'], [])

    def test_literal_three_tetrahedra_and_closed_capped_cycles(self):
        # Independent product-prism shuffle reconstruction, including signs.
        rows = []
        for vertical in range(3):
            path = tuple([(v, 0) for v in range(vertical+1)] +
                         [(v, 1) for v in range(vertical, 3)])
            rows.append((-(-1)**(2-vertical), path))
        self.assertEqual(tuple(rows), g.PRISM)
        boundary = independent_faces(rows)
        self.assertEqual(boundary, g.mapped_boundary())
        cycles = {'C': g.capped_cycle(1, 2, -1),
                  'L1': g.capped_cycle(0, 1, 1), 'L2': g.capped_cycle(0, 2, -1)}
        combined = defaultdict(int)
        for name, sign in (('C', 1), ('L1', -1), ('L2', -1)):
            self.assertFalse(independent_faces(cycles[name]))
            for c, s in cycles[name]: combined[s] += sign*c
        self.assertEqual({s: c for s, c in combined.items() if c}, boundary)
        # Without caps a cylinder is NOT a literal closed singular cycle.
        self.assertEqual(len(independent_faces(g.edge_product(0, 1))), 2)
        self.assertFalse(independent_faces(tuple((c, s) for s, c in boundary.items())))
        reversed_one = list(rows)
        reversed_one[0] = (-reversed_one[0][0], reversed_one[0][1])
        self.assertNotEqual(independent_faces(reversed_one), boundary)

    def test_maps_land_on_quadric_and_endpoint_ideals_orientation(self):
        for r, s in ((Q(0), Q(0)), (Q(1), Q(0)), (Q(0), Q(1)),
                     (Q(1, 4), Q(1, 3)), (Q(2, 5), Q(3, 5))):
            for k in range(4):
                x = independent_point(r, s, k)
                residual = gauss_add(gauss_mul(x[0], x[1]),
                                     gauss_add(gauss_mul(x[2], x[2]), gauss_scale(gauss_mul(x[3], x[3]), -1)))
                self.assertEqual(residual, (0, 0))
                self.assertTrue(any(v != (0, 0) for v in x))
        u = Q(2, 5)
        for k in range(4):
            conic = independent_point(1-u, u, k)
            self.assertEqual(conic[1], conic[0])
            plus = independent_point(0, u, k)
            self.assertEqual(plus[1], (0, 0)); self.assertEqual(plus[2], plus[3])
            minus = independent_point(u, 0, k)
            self.assertEqual(minus[1], (0, 0)); self.assertEqual(minus[2], gauss_scale(minus[3], -1))
        self.assertLess(-1/u**2, 0)  # edge12 radius decreases
        self.assertGreater(1/(1-u)**2, 0)  # both other radii increase
        # Endpoint periodicity must never collapse nonconstant angular maps.
        self.assertNotEqual(independent_point(Q(1, 4), Q(1, 4), 0),
                            independent_point(Q(1, 4), Q(1, 4), 1))

    def test_actual_blowup_charts_and_three_projection_fibres(self):
        for t, x2, z in product((-2, 0, 1), (-1, 0, 2), (-2, 0, 1)):
            x = (1, -x2*x2*(1+t*z*z), x2, x2*z)
            y = (-x2*(1+t*z*z), 1, z)
            self.assertEqual(x[0]*x[1]+x[2]**2+t*x[3]**2, 0)
            self.assertEqual(x[0]*y[0]+x[2]*y[1]+t*x[3]*y[2], 0)
            self.assertTrue(all(x[i+1]*y[j]-x[j+1]*y[i] == 0 for i in range(3) for j in range(3)))
        for t, x3, w in product((-2, 0, 1), (-1, 0, 2), (-2, 0, 1)):
            x = (1, -x3*x3*(w*w+t), x3*w, x3)
            y = (-x3*(w*w+t), w, 1)
            self.assertEqual(x[0]*x[1]+x[2]**2+t*x[3]**2, 0)
            self.assertEqual(x[0]*y[0]+x[2]*y[1]+t*x[3]*y[2], 0)
        for t, y in ((-1, (1, 2, 3)), (1, (0, 1, 1)), (-1, (0, 1, 1)), (0, (0, 0, 1))):
            kind, data = g.projection_fibre(t, y)
            if kind == 'point':
                self.assertEqual(data[0]*data[1]+data[2]**2+t*data[3]**2, 0)
                self.assertEqual(data[0]*y[0]+data[2]*y[1]+t*data[3]*y[2], 0)
            else:
                for a, b in product((-1, 0, 1), repeat=2):
                    if a == b == 0: continue
                    x = (a, 0, b*y[1], b*y[2])
                    self.assertEqual(x[0]*x[1]+x[2]**2+t*x[3]**2, 0)
        self.assertEqual(g.branched_family()['central_line_multiplicity'], 2)

    def test_full_integral_comparison_and_signed_cycle_compiler(self):
        gram = g.smooth_classes()['intersection_Gram']
        self.assertEqual(gram[0][0]*gram[1][1]-gram[0][1]*gram[1][0], -1)
        self.assertEqual(g.compile_cycle(['1', '-1'])['full_pairings'], ['-1', '1'])
        self.assertFalse(g.compile_cycle(['1', '-1'])['effective'])
        self.assertTrue(g.compile_cycle(['1', '-1'])['integral'])
        self.assertEqual(g.compile_cycle(['1/2', '-2/3'])['denominators'], [2, 3])
        self.assertEqual(g.smooth_classes()['hyperplane_primitive_lattice_index'], 2)
        family = g.branched_family()
        self.assertEqual(family['deck_action']['class_matrix'], [[0, 1], [1, 0]])
        self.assertNotEqual(family['smooth_fibre_difference_nonzero'], [0, 0])

    def test_literal_scope_and_homogeneous_graph_guards(self):
        for mode in g.MODES:
            self.assertTrue(g.receive_packet(g.fixture(mode))['accepted'])
        for key, value in (('central_multiplicity', 1), ('prism_coefficients', [1, 1, -1]),
                           ('coefficient', 'F4'), ('receiver', 'standing octic'), ('automatic_promotions', True)):
            bad = deepcopy(g.fixture()); bad[key] = value
            with self.assertRaises(ValueError): g.receive_packet(bad)
        bad = g.fixture(); bad['target_class'] = [1.0, -1]
        with self.assertRaises(ValueError): g.receive_packet(bad)
        self.assertEqual(len(g.incidence()['homogeneous_graph_equations']), 6)
        self.assertEqual(g.incidence()['graph_multidegree'], [1, 1, 1])


if __name__ == '__main__': unittest.main()
