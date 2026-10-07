"""Focused independent full-map tests for whole-carrier integral transport."""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as F
import cmath
import json
import unittest

import theory350_geometry as previous
import theory351_geometry as inherited
import theory352_geometry as g


def key(factors):
    out = []
    for factor in factors:
        vertices = [(F(v['u']), F(v['exponent']), F(v['phase'])) for v in factor]
        if all(u == 0 for u, _, _ in vertices):
            out.append(('pole', 0)); continue
        if all(u == 1 for u, _, _ in vertices):
            out.append(('pole', 1)); continue
        phase = vertices[0][2]
        integer_shift = phase.numerator//phase.denominator
        out.append(('complete-map', tuple(u for u, _, _ in vertices),
                    tuple(e for _, e, _ in vertices),
                    tuple(a-integer_shift for _, _, a in vertices)))
    return (len(factors[0])-1, *out)


def collect(rows):
    out = defaultdict(int)
    for row in rows:
        out[key(row['factor_affine_vertex_values'])] += row['coefficient']
    return {k: v for k, v in out.items() if v}


def boundary(rows):
    out = defaultdict(int)
    for row in rows:
        factors = row['factor_affine_vertex_values']
        for i in range(row['dimension']+1):
            face = [factor[:i]+factor[i+1:] for factor in factors]
            out[key(face)] += row['coefficient']*(-1)**i
    return {k: v for k, v in out.items() if v}


def independent_expansion(descriptor):
    """Reconstruct lattice paths recursively, independently of combinations."""
    out = []
    for term in descriptor['terms']:
        for a in term['first_factor_chain']:
            for b in term['second_factor_chain']:
                first, second = a['affine_vertex_values'], b['affine_vertex_values']
                def visit(i, j, coefficient, left, right):
                    if i == a['dimension'] and j == b['dimension']:
                        out.append({'coefficient': coefficient,
                                    'dimension': a['dimension']+b['dimension'],
                                    'factor_affine_vertex_values': [left, right]})
                        return
                    if i < a['dimension']:
                        visit(i+1, j, coefficient*(-1)**j,
                              left+[first[i+1]], right+[second[j]])
                    if j < b['dimension']:
                        visit(i, j+1, coefficient,
                              left+[first[i]], right+[second[j+1]])
                visit(0, 0, term['coefficient']*a['coefficient']*b['coefficient'],
                      [first[0]], [second[0]])
    return out


def evaluate(row, weights):
    factors = []
    for factor in row['factor_affine_vertex_values']:
        u, e, phase = [sum(float(F(v[name]))*w for v, w in zip(factor, weights))
                       for name in ('u', 'exponent', 'phase')]
        factors.append(((1-u)**e, u**e*cmath.exp(2j*cmath.pi*phase)))
    (a,b),(c,d) = factors
    return (2*a*c, 2*b*d, a*d-b*c, a*d+b*c)


def multiply(a, b):
    return [[sum(x*y for x, y in zip(row, column)) for column in zip(*b)] for row in a]


class WholeQuadricIntegralTransport(unittest.TestCase):
    def test_new_five_chain_bounds_whole_carrier_at_focused_powers(self):
        omega = previous.encode_chain(g.fundamental_cycle())
        self.assertEqual(len(omega), 96)
        self.assertEqual(collect(omega), collect(previous.encode_chain(inherited.fundamental_quadric_cycle())))
        self.assertFalse(boundary(omega))
        for powers in ((1,1), (2,3), (3,2), (9,1)):
            rows = previous.encode_chain(g.degree_correction(powers))
            target = previous.encode_chain(g.correction_boundary(powers))
            self.assertEqual(boundary(rows), collect(target))
            self.assertFalse(boundary(target))
            self.assertTrue(all(row['dimension'] == 5 for row in rows))
        self.assertFalse(g.degree_correction((1,1)))

    def test_six_filler_and_independent_recursive_shuffle_expansion(self):
        # Both four-fillers and the mixed BxB term occur in this new control.
        powers, after = (2,2), (2,3)
        terms = g.composition_terms(powers, after)
        self.assertTrue(all(first and second for _, first, second in terms))
        independently_expanded = independent_expansion(g.encode_terms(terms))
        residual = previous.encode_chain(g.composition_residual(powers, after))
        self.assertEqual(boundary(independently_expanded), collect(residual))
        self.assertEqual(collect(independently_expanded),
                         collect(previous.encode_chain(g.composition_six_filler(powers, after))))
        self.assertFalse(boundary(residual))
        self.assertTrue(collect(residual))
        self.assertTrue(all(row['dimension'] == 6 for row in independently_expanded))
        wrong_mixed_sign = deepcopy(g.encode_terms(terms))
        wrong_mixed_sign['terms'][-1]['coefficient'] *= -1
        self.assertNotEqual(boundary(independent_expansion(wrong_mixed_sign)), collect(residual))

    def test_caps_product_sign_and_shuffle_orientation_are_necessary(self):
        powers = (2,3)
        rows = previous.encode_chain(g.degree_correction(powers))
        correct = boundary(rows)
        capless = [row for row in rows
                   if all(len(set(v['u'] for v in factor)) > 1
                          for factor in row['factor_affine_vertex_values'])]
        self.assertNotEqual(boundary(capless), correct)
        bad_sign = deepcopy(rows)
        bad_sign[0]['coefficient'] *= -1
        self.assertNotEqual(boundary(bad_sign), correct)
        first = g.sphere_correction(2)
        second = g.factor_power(g.sphere_cycle(), 3)
        product = previous.encode_chain(g.shuffle_product(first, second))
        # Each pair of factor simplices has ten (3,2) shuffles. Erase only
        # their alternating orientation, preserving both factor coefficients.
        flat = deepcopy(product)
        for pair in range(len(first)*len(second)):
            a = first[pair//len(second)][0]
            b = second[pair%len(second)][0]
            for row in flat[10*pair:10*(pair+1)]:
                row['coefficient'] = a*b
        self.assertNotEqual(boundary(flat), boundary(product))

    def test_complete_nonlinear_maps_on_quadric_and_vertex_only_hostile(self):
        rows = previous.encode_chain(g.degree_correction((2,3)))
        for row in rows[::max(1,len(rows)//17)]:
            for factor in row['factor_affine_vertex_values']:
                for vertex in factor:
                    self.assertTrue(0 <= F(vertex['u']) <= 1)
                    self.assertGreater(F(vertex['exponent']), 0)
            point = evaluate(row, [1/6]*6)
            self.assertGreater(max(abs(x) for x in point), 0)
            self.assertLess(abs(point[0]*point[1]+point[2]**2-point[3]**2), 1e-11)
        original = previous.encode_chain(g.fundamental_cycle())[0]
        hostile = deepcopy(original)
        hostile['factor_affine_vertex_values'][0][1]['phase'] = '2'
        # Each u is a pole at every vertex; nevertheless the affine phase
        # functions, hence the complete simplex maps, differ in the interior.
        self.assertNotEqual(key(original['factor_affine_vertex_values']),
                            key(hostile['factor_affine_vertex_values']))

    def test_full_integral_grading_variance_and_projection_pairings(self):
        result = g.graded_transport((2,3))
        homology, cohomology = result['homology'], result['cohomology']
        self.assertEqual([homology[str(d)]['rank'] for d in range(5)], [1,0,2,0,1])
        self.assertEqual(homology['0']['pushforward'], [[1]])
        self.assertEqual(homology['4']['pushforward'], [[6]])
        self.assertEqual(cohomology['0']['pullback'], [[1]])
        self.assertEqual(cohomology['4']['pullback'], [[6]])
        self.assertEqual(cohomology['0']['gysin'], [[6]])
        self.assertEqual(cohomology['4']['gysin'], [[1]])
        p = homology['2']['pushforward']
        self.assertEqual(p, cohomology['2']['pullback'])
        j = result['PD_L1_L2_to_x_y']
        self.assertEqual(multiply(multiply(j, p), j), cohomology['2']['gysin'])
        r = result['flat_divisor_pullback_L1_L2']
        self.assertNotEqual(p, r)
        self.assertEqual(multiply(p,j), multiply(j,r))
        self.assertEqual(multiply(multiply(r,j),r), [[0,6],[6,0]])

    def test_integer_ambient_choice_transport_has_actual_five_witness(self):
        for multiple in (-2,0,1):
            construction = g.receive_packet(g.fixture(g.MODES[2], ambiguity_multiple=multiple))['analysis']['result']['construction']
            self.assertEqual(construction['transported_ambient_H4_choice_coordinate'], 6*multiple)
            lhs = construction['actual_alternate_postcomposed_four_filler']
            rhs = construction['actual_canonical_class_adjusted_four_filler']
            difference = lhs+[dict(row,coefficient=-row['coefficient']) for row in rhs]
            self.assertEqual(boundary(construction['actual_integral_five_choice_witness']), collect(difference))
            self.assertEqual(boundary(lhs), boundary(construction['actual_chosen_postcomposed_four_filler']))
            self.assertEqual(construction['same_first_ruling_extensions']['H4_pushforward'], [2,4])

    def test_actual_postcomposition_and_mathematical_derived_arithmetic(self):
        e = g.degree_correction((2,3))
        twice = previous._power_chain(previous._power_chain(e,(3,2)),(2,3))
        once = previous._power_chain(e,(6,6))
        self.assertEqual(twice, once)
        self.assertEqual(boundary(previous.encode_chain(once)),
                         collect(previous.encode_chain(previous._power_chain(g.correction_boundary((2,3)),(6,6)))))
        # Nine is derived/admissible mathematically but not a supplied input.
        self.assertEqual(g.actual_map((9,1))['finite_flat_degree'], 9)
        with self.assertRaises(ValueError):
            g.receive_packet(g.fixture(powers=[9,1]))

    def test_native_roundtrip_and_all_boundary_guards(self):
        for mode in g.MODES:
            packet = json.loads(json.dumps(g.fixture(mode)))
            received = g.receive_packet(packet)
            self.assertTrue(received['accepted'])
            self.assertEqual(received['analysis']['input'], packet)
            self.assertEqual(received['analysis']['result']['output_sort'], g.OUTPUT_SORT)
            self.assertEqual(received['analysis']['result']['mode'], mode)
            self.assertEqual(received['automatic_promotions'], 0)
            if mode == g.MODES[1]:
                construction = received['analysis']['result']['construction']
                self.assertTrue(construction['complete_map_boundary_verified'])
                self.assertFalse(construction['literal_strict_E_coherence'])
        for powers in ([0,2],[-1,2],[True,2],[2.0,3],['2',3],[9,2]):
            with self.assertRaises(ValueError):
                g.receive_packet(g.fixture(powers=powers))
        for field, value in (('coefficient','F4'),('receiver','original Work2'),
                             ('domain','ruling only'),('orientation','negative product'),
                             ('chain_convention','normalized singular chains'),
                             ('ambient_extension','ruling restriction p_m'),
                             ('automatic_promotions',True),('ambiguity_multiple',True),
                             ('ambiguity_multiple',9),('after_powers',[2,0]),
                             ('filler_cover_degrees',[2,9])):
            packet = g.fixture(); packet[field] = value
            with self.assertRaises(ValueError):
                g.receive_packet(packet)
        packet = g.fixture(); packet['unproved_global_extension'] = True
        with self.assertRaises(ValueError):
            g.receive_packet(packet)


if __name__ == '__main__':
    unittest.main()
