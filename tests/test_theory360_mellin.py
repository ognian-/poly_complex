import copy
import unittest
from fractions import Fraction
import theory360_mellin as m


class MellinReceiverTests(unittest.TestCase):
    def test_actual_positive_contour_coefficient(self):
        out = m.construct(m.fixture())
        self.assertEqual(out['contour_L1_upper'], '25/9')
        self.assertEqual(out['logarithmic_second_derivative_bound'], '3/2')
        self.assertEqual(out['tail_prefactor_over_pi'], '25/384')
        self.assertEqual(out['exact_power_factor'], {'base': '9/4', 'exponent': '-1'})
        self.assertFalse(out['foxh_identification'])

    def test_full_moment_strip_and_endpoints(self):
        for x, admitted in [('-2', False), ('-3/2', True), ('0', True), ('1/3', True), ('1/2', False), ('1', False)]:
            p = m.fixture(); p['moment_exponent'] = [x, '7/3']
            self.assertEqual(m.construct(p)['absolute_moment_finite'], admitted)

    def test_fractional_time_rounding_is_safe(self):
        p = m.fixture(); p.update(time='3/2', contour='1/4')
        self.assertEqual(m.construct(p)['contour_L1_upper'], '20/3')

    def test_open_contour_and_clock_guard(self):
        for key, value in [('contour', '0'), ('contour', '2'), ('time', '0'), ('cutoff', '0'), ('clock', 'stable-clock')]:
            p = m.fixture(); p[key] = value
            with self.assertRaises(ValueError): m.construct(p)

    def test_zero_sector_is_literal(self):
        out = m.construct(m.fixture('zero-scalar'))
        self.assertEqual(out['exact_scalar_value'], '1')
        self.assertEqual(out['scalar_tail_bound'], '0')
        self.assertFalse(out['inverse_power_at_zero_used'])

    def test_actual_metric_gap_and_trace_boundary(self):
        p = m.fixture('snc-operator'); p.update(time='3', contour='3/4')
        out = m.construct(p)
        self.assertGreater(Fraction(out['spectral_gap_lower']), 0)
        self.assertFalse(out['hilbert_trace_class'])
        self.assertTrue(out['normalized_volume_state_preserved'])
        self.assertEqual(out['exact_power_factor']['base'], out['spectral_gap_lower'])
        p['metric']['metric'] = 'determinant-only'
        with self.assertRaises(ValueError): m.construct(p)

    def test_strict_fields_and_canonical_numbers(self):
        for change in [{'time': True}, {'contour': '2/2'}, {'automatic_promotions': False}, {'source_card': True}]:
            p = copy.deepcopy(m.fixture()); p.update(change)
            with self.assertRaises(ValueError): m.construct(p)


if __name__ == '__main__': unittest.main()
