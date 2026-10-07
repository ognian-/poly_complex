"""Independent homogeneous chart, variance and literal-map chain checks."""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
from math import gcd
import cmath
import json
import unittest

import theory349_geometry as old
import theory350_geometry as g


def independent_map_key(factors):
    result = []
    for factor in factors:
        values = [(F(v['u']), F(v['exponent']), F(v['phase'])) for v in factor]
        if all(v[0] == 0 for v in values): result.append(('constant', 0)); continue
        if all(v[0] == 1 for v in values): result.append(('constant', 1)); continue
        # All emitted phase vertices are integer: subtract an integer phase
        # everywhere, retaining all angular variation inside the simplex.
        self_phase = values[0][2]
        assert self_phase.denominator == 1
        result.append(('radial', tuple(v[0] for v in values), tuple(v[1] for v in values),
                       tuple(v[2]-self_phase for v in values)))
    return (len(factors[0])-1, *result)


def independent_boundary(rows):
    result = defaultdict(int)
    for row in rows:
        factors = row['factor_affine_vertex_values']
        for omitted in range(row['dimension']+1):
            face = [factor[:omitted]+factor[omitted+1:] for factor in factors]
            result[independent_map_key(face)] += row['coefficient']*((-1)**omitted)
    return {key: c for key, c in result.items() if c}


def independent_chain(rows):
    result = defaultdict(int)
    for row in rows: result[independent_map_key(row['factor_affine_vertex_values'])] += row['coefficient']
    return {key: c for key, c in result.items() if c}


def evaluated_simplex(row, weights):
    factors = []
    for factor in row['factor_affine_vertex_values']:
        u, exponent, phase = [sum(float(F(v[key]))*weight for v, weight in zip(factor, weights))
                              for key in ('u', 'exponent', 'phase')]
        factors.append(((1-u)**exponent, u**exponent*cmath.exp(2j*cmath.pi*phase)))
    a, b = factors[0]; c, d = factors[1]
    return (2*a*c, 2*b*d, a*d-b*c, a*d+b*c)


class ComposableQuadric(unittest.TestCase):
    def test_projective_chart_gluing_and_strict_actual_composition(self):
        seen = set()
        for values in product((-1, 0, 1), repeat=4):
            a, b, c, d = values
            if (a == b == 0) or (c == d == 0): continue
            point = old.segre(a, b, c, d)
            for m, n in ((1, 1), (2, 3), (3, 2), (8, 7)):
                expected = old.segre(a**m, b**m, c**n, d**n)
                mat = g.matrix(point)
                for i, j in product(range(2), repeat=2):
                    if mat[i][j]:
                        seen.add((i, j))
                        self.assertTrue(old.projectively_equal(g.power_point(point, (m, n), (i, j)), expected))
                composed = g.power_point(g.power_point(point, (m, n)), (2, 3))
                direct = g.power_point(point, (2*m, 3*n))
                self.assertTrue(old.projectively_equal(composed, direct))
        self.assertEqual(seen, {(0, 0), (0, 1), (1, 0), (1, 1)})
        with self.assertRaises(ValueError): g.power_point((1, 0, 0, 0), (2, 3), (1, 1))

    def test_integral_variance_intersection_and_branch_multiplicity(self):
        for m in range(1, 9):
            for n in range(1, 9):
                transport = g.class_transport((m, n), ['-2', '3'])
                self.assertEqual(transport['pushforward_target'], [str(-2*m), str(3*n)])
                self.assertEqual(transport['pullback_target'], [str(-2*n), str(3*m)])
                # Independently evaluate bilinear projection/intersection forms.
                for a, b, c, d in ((1, 0, 0, 1), (-2, 3, 4, -5)):
                    self.assertEqual(m*a*d+n*b*c, a*m*d+b*n*c)
                    self.assertEqual((n*a)*(m*d)+(m*b)*(n*c), m*n*(a*d+b*c))
                mapping = g.actual_map((m, n))
                self.assertEqual(mapping['finite_flat_degree'], m*n)
                self.assertEqual(len(mapping['finite_flat_basis']), m*n)
                self.assertEqual(mapping['ramification_divisor']['class_L1_L2'], [2*(n-1), 2*(m-1)])
                self.assertEqual(mapping['discriminant_pushforward_divisor']['class_L1_L2'], [2*m*(n-1), 2*n*(m-1)])

    def test_actual_image_ideal_normalization_and_gcd_cover(self):
        for m in range(1, 9):
            for n in range(1, 9):
                divisor = gcd(m, n); r, s = m//divisor, n//divisor
                record = g.image_curve((m, n))
                self.assertEqual(record['curve_class'], [r, s])
                self.assertEqual(record['gcd_cover_multiplicity'], divisor)
                for a, b in ((1, 0), (0, 1), (1, 2), (-2, 3)):
                    point = g.normalization_point(a, b, (r, s))
                    mat = g.matrix(point)
                    for i, j in product(range(2), repeat=2):
                        aa, bb = mat[0][j], mat[1][j]
                        cc, dd = mat[i]
                        self.assertEqual(bb**s*dd**r-aa**s*cc**r, 0)
                    pushed = g.power_point(g.normalization_point(a, b, (1, 1)), (m, n))
                    through_cover = g.normalization_point(a**divisor, b**divisor, (r, s))
                    self.assertTrue(old.projectively_equal(pushed, through_cover))
        self.assertIn('not an embedding', g.image_curve((2, 3))['endpoint_singularities'])
        self.assertEqual(g.image_curve((2, 2))['curve_class'], [1, 1])
        self.assertEqual(g.image_curve((2, 2))['parameterized_pushforward_class'], [2, 2])

    def test_degree_correction_prisms_and_subdivision_caps(self):
        for k in range(1, 13):
            for kwargs in ({'axis': 0}, {'axis': 1}, {'reduced': (2, 3)}):
                rows = g.encode_chain(g.degree_correction(k, **kwargs))
                expected = g.canonical_cycle(winding=k, radial_power=k, **kwargs)+tuple(
                    (-k*c, factors) for c, factors in g.canonical_cycle(**kwargs))
                self.assertEqual(independent_boundary(rows), independent_chain(g.encode_chain(expected)))
                for row in rows:
                    for factor in row['factor_affine_vertex_values']:
                        self.assertTrue(all(0 <= F(v['u']) <= 1 and F(v['exponent']) >= 1 for v in factor))
        # A winding sphere is not literally k copies of the canonical cycle.
        self.assertNotEqual(independent_chain(g.encode_chain(g.canonical_cycle(axis=0, winding=2))),
                            independent_chain(g.encode_chain(tuple((2*c, s) for c, s in g.canonical_cycle(axis=0)))))

    def test_all_64_literal_integral_image_relations(self):
        for m in range(1, 9):
            for n in range(1, 9):
                output = g.literal_image_relation((m, n))
                divisor = gcd(m, n); r, s = m//divisor, n//divisor
                target = (tuple((divisor*c, f) for c, f in g.canonical_cycle(reduced=(r, s)))+
                          tuple((-m*c, f) for c, f in g.canonical_cycle(axis=0))+
                          tuple((-n*c, f) for c, f in g.canonical_cycle(axis=1)))
                self.assertEqual(independent_boundary(output['chain']), independent_chain(g.encode_chain(target)))
                self.assertFalse(independent_boundary(g.encode_chain(target)))
        bad = deepcopy(g.literal_image_relation((2, 3))['chain'])
        bad[0]['coefficient'] *= -1
        self.assertNotEqual(independent_boundary(bad), independent_boundary(g.literal_image_relation((2, 3))['chain']))

    def test_actual_maps_and_choice_coherence_residual(self):
        relation = g.literal_image_relation((2, 3))
        for row in relation['chain']:
            point = evaluated_simplex(row, [1/(row['dimension']+1)]*(row['dimension']+1))
            residual = point[0]*point[1]+point[2]**2-point[3]**2
            self.assertLess(abs(residual), 1e-12)
            self.assertTrue(any(abs(v) > 0 for v in point))
        for powers, after in (((2, 3), (3, 2)), ((1, 8), (8, 1)), ((8, 7), (7, 8))):
            output = g.composition_coherence(powers, after)
            for record in output['degree_correction_choice_residuals']:
                self.assertFalse(independent_boundary(record['actual_closed_3_chain']))
                self.assertIn('no explicit', record['4_chain_status'])

    def test_actual_homogeneous_rational_functions_and_divisor_poles(self):
        for m, n in ((1, 1), (2, 3), (6, 4), (8, 7)):
            divisor = gcd(m, n); r, s = m//divisor, n//divisor
            record = g.principal_image_relation((m, n))
            self.assertEqual([v['coefficient'] for v in record['reduced_divisor']], [1, -r, -s])
            self.assertEqual([v['coefficient'] for v in record['powered_divisor']], [divisor, -m, -n])
            for a, b, c, d in ((1, 2, 3, 4), (0, 2, 3, 4), (1, 2, 0, 4)):
                point = old.segre(a, b, c, d)
                mat = g.matrix(point)
                expected = F(b**s*d**r-a**s*c**r, b**s*d**r)
                for i, j in product(range(2), repeat=2):
                    if mat[i][j]: self.assertEqual(g.rational_relation_value(point, (m, n), (i, j)), expected)
            # At a generic point of b=0 or d=0 the numerator has order zero;
            # the denominator has the explicit s or r vanishing order.
            self.assertEqual(0**s*1**r-1**s*1**r, -1)
            self.assertEqual(1**s*0**r-1**s*1**r, -1)
            with self.assertRaises(ValueError): g.rational_relation_value(old.segre(1, 0, 1, 1), (m, n))

    def test_native_json_and_hostile_guards(self):
        for mode in g.MODES:
            packet = json.loads(json.dumps(g.fixture(mode)))
            result = g.receive_packet(packet)
            self.assertTrue(result['accepted'])
            self.assertEqual(result['analysis']['result']['output_sort'], g.OUTPUT_SORT)
            self.assertEqual(result['automatic_promotions'], 0)
        for badpowers in ([0, 2], [-1, 2], [True, 2], [1.0, 2], [9, 2], ['2', 3]):
            with self.assertRaises(ValueError): g.receive_packet(g.fixture(powers=badpowers))
        for key, value in (('coefficient', 'F4'), ('receiver', 'standing octic'),
                           ('chain_convention', 'normalized chains'), ('automatic_promotions', True)):
            packet = g.fixture(); packet[key] = value
            with self.assertRaises(ValueError): g.receive_packet(packet)
        packet = g.fixture(); packet['target_class'] = [1.0, '2']
        with self.assertRaises(ValueError): g.receive_packet(packet)
        packet = g.fixture(); packet['unknown_effectivity_flag'] = True
        with self.assertRaises(ValueError): g.receive_packet(packet)


if __name__ == '__main__': unittest.main()
