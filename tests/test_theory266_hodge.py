import copy
import unittest

from theory266_hodge import ident, inverse, isotropic_hostile, join_packet, mm, pilot, polarized_retraction, transfer_detector


class RetractionTests(unittest.TestCase):
    def test_construct_and_transfer(self):
        for shear in (-3, 0, 2, 7):
            for exponent in (-2, 0, 1):
                r = pilot(shear, exponent)
                self.assertEqual(r['image_test']['nonzero_target_coinvariant'], exponent != 0)
                self.assertTrue(r['image_test']['source_fixed_by_transport'])

    def test_isotropic_injective_hostile(self):
        self.assertTrue(isotropic_hostile()['target_image_coinvariant_zero'])

    def test_non_equivariant(self):
        d = pilot()['input']
        d['source_transport'][0][0] = '2'
        with self.assertRaisesRegex(ValueError, 'intertwine'):
            polarized_retraction(**d)

    def test_non_isometric(self):
        d = pilot()['input']
        d['target_transport'][4][4] = '2'
        with self.assertRaisesRegex(ValueError, 'preserve'):
            polarized_retraction(**d)

    def test_false_detector(self):
        with self.assertRaisesRegex(ValueError, 'annihilate'):
            transfer_detector(retraction_packet=pilot()['retraction'], source_detector=[[1, 0, 0, 0]],
                              source_vector=[0, 0, 0, 1])

    def test_forged_retraction(self):
        d = copy.deepcopy(pilot()['retraction'])
        d['retraction'][3][4] = '999'
        with self.assertRaisesRegex(ValueError, 'forged'):
            transfer_detector(retraction_packet=d, source_detector=[[0, 0, 0, 1]], source_vector=[0, 0, 0, 1])

    def test_bad_shapes_and_numbers(self):
        for value in ([], [[]], [[True]], [[0.5]], [[None]], 'injection'):
            with self.assertRaises((ValueError, TypeError)):
                polarized_retraction(injection=value, source_transport=[[1]], target_transport=[[1]], target_pairing=[[1]])

    def test_named_join_grading(self):
        p = join_packet()
        self.assertEqual(p['target_higher_Chow'], [3, 1])
        self.assertEqual(p['source_H1_tensor_dimension'], 1764)
        self.assertEqual(p['ambient_primitive_H4_dimension'], 14707)
        self.assertFalse(p['Sasaki_residue_dimension_guard'])
        self.assertFalse(p['ambient_semistable_resolution_constructed'])
        self.assertFalse(join_packet(unit_exponent=0)['native_nearby_coinvariant_nonzero'])
        with self.assertRaises(ValueError):
            join_packet(family='arbitrary-octic')


if __name__ == '__main__':
    unittest.main()
