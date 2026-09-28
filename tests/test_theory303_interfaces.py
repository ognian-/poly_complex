import copy
import json
import unittest

from theory303_probe import fixtures, hostiles, example_payloads
from theory303_interfaces import coordinate_service, projective_service, curvature_service, RULES


class Interfaces(unittest.TestCase):
    def test_orbit_projection_retains_external_pairing_debt(self):
        result = coordinate_service(fixtures()[0][4])
        self.assertEqual(result['result']['cycle_coefficients'], ['1', '-1/2', '0', '-1/12'])
        self.assertEqual(result['result']['class_scope'], 'orbit-projection-only')
        self.assertTrue(result['result']['external_pairing_provenance_debt'])
        self.assertFalse(result['result']['orbit_membership_verified_by_construction'])

    def test_explicit_native_combination_supplies_real_membership(self):
        packet = copy.deepcopy(fixtures()[0][4])
        packet['membership'] = {'receiver': 'native-orbit-cycle-combination',
                                'coefficients': ['1', '-1/2', 0, '-1/12']}
        result = coordinate_service(packet)['result']
        self.assertEqual(result['class_scope'], 'whole-explicit-native-orbit-class')
        self.assertTrue(result['orbit_membership_verified_by_construction'])
        self.assertTrue(result['intrinsic_pairings_verified_for_supplied_class'])
        self.assertFalse(result['external_pairing_provenance_debt'])

    def test_short_orbit_and_coordinate_service_bounds(self):
        packet = copy.deepcopy(fixtures()[0][4])
        packet.update(character=[4, 4], pairings=['1/8'], membership=None)
        self.assertEqual(coordinate_service(packet)['result']['cycle_coefficients'], ['1'])
        packet['character'] = [4]*18
        with self.assertRaises(ValueError):
            coordinate_service(packet)

    def test_projective_infinity_is_native_but_not_all_fibers_smooth(self):
        result = projective_service(fixtures()[1][4])['result']
        self.assertTrue(result['is_boundary_of_finite_chart'])
        self.assertEqual(result['component'], 'minus')
        self.assertFalse(result['all_fibers_smooth'])
        self.assertFalse(result['defined_over_Q'])
        self.assertIn('a^4=2', result['algebraic_constants']['relations'])

    def test_curvature_is_a_constructed_scoped_obstruction(self):
        result = curvature_service(fixtures()[2][4])['result']
        self.assertEqual(result['quotient_residual'], '-1/u')
        self.assertFalse(result['restricted_correction_possible'])
        self.assertFalse(result['all_filtered_K_sections_excluded'])

    def test_all_hostile_controls(self):
        self.assertEqual(len(hostiles()), 18)
        for _, name, fn, value in hostiles():
            with self.subTest(name=name), self.assertRaises(ValueError):
                fn(value)

    def test_literal_json_no_implicit_promotions(self):
        for row, fn in zip(fixtures(), (coordinate_service, projective_service, curvature_service)):
            result = json.loads(json.dumps(fn(row[4])))
            self.assertEqual(result['automatic_promotions'], 0)
            given, request, goal = example_payloads(row)
            self.assertEqual(request['interface'], row[1])
            self.assertEqual(given[0]['type'], row[2])
            self.assertEqual(goal['output_type'], row[3])
        self.assertEqual(len(RULES), 3)

    def test_nonliteral_membership_and_hidden_fields_rejected(self):
        for membership in ('verified', {'source_record': 'same-Hodge-class'},
                           {'receiver': 'native-orbit-cycle-combination', 'coefficients': [True, 0, 0, 0]}):
            packet = copy.deepcopy(fixtures()[0][4])
            packet['membership'] = membership
            with self.assertRaises(ValueError):
                coordinate_service(packet)
        for row, fn in zip(fixtures(), (coordinate_service, projective_service, curvature_service)):
            packet = {**row[4], 'automatic_promotions': 1}
            with self.assertRaises(ValueError):
                fn(packet)


if __name__ == '__main__':
    unittest.main()
