import unittest
from fractions import Fraction
from sage.all import CyclotomicField
import theory360_complex_support as c


class ComplexSupportTests(unittest.TestCase):
    def test_complex_entangled_rank_deficiency_and_noncommutation(self):
        out = c.construct(c.fixture())
        self.assertEqual(out['pure_density_rank'], 1)
        self.assertEqual(out['expected_density_rank'], 81)
        self.assertEqual(out['common_ambient_kernel_dimension'], 81)
        self.assertEqual(out['entangled_schmidt_rank'], 2)
        self.assertTrue(out['commutator_with_expectation'])
        self.assertEqual(out['initial_right_entropy_production'], '+infinity')

    def test_all_finite_addresses_remain_sparse(self):
        p = c.fixture(65537); p['amplitudes'] = ['2', '1/3', '5/4']
        out = c.construct(p)
        self.assertEqual(out['dimension'], 81*65537)
        self.assertFalse(out['dense_identity_allocated'])
        self.assertTrue(all(r['row'] < out['dimension'] for r in out['density']))
        self.assertEqual(out['gamma_density_rank'], 81)

    def test_spectrum_entropy_weights_and_block_counts(self):
        out = c.construct(c.fixture()); K = CyclotomicField(12)
        decode = lambda v: K(list(map(Fraction, v)))
        terms = out['expected_density_positive_spectrum']
        self.assertEqual(sum(decode(t['rho_log_sigma_weight']) for t in terms), 1)
        self.assertEqual(sum(t['multiplicity']*decode(t['sigma_eigenvalue']) for t in terms), 162)
        self.assertEqual(out['coherence_pair_counts'], [81, 648, 1944, 2592, 1296])
        self.assertEqual(len(out['fourier_frames']), 81)

    def test_zero_time_support_and_different_displacement(self):
        p = c.fixture(3); p.update(time='0', displacement=[1, 2, 0, 1])
        self.assertEqual(c.construct(p)['gamma_density_rank'], 1)

    def test_literal_support_and_receiver_guards(self):
        for change in [{'n': True}, {'n': 1}, {'displacement': [0, 0, 0, 0]},
                       {'amplitudes': ['1', '0', '1']}, {'clock': 'scalar-refresh'},
                       {'epsilon': '1'}, {'source_card_cast': True}, {'automatic_promotions': False}]:
            p = c.fixture(); p.update(change)
            with self.assertRaises(ValueError): c.construct(p)


if __name__ == '__main__': unittest.main()
