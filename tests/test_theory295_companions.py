import unittest
import theory295_solid as solid
import theory295_mellin as mellin
import theory295_work2 as work2
import theory295_circulation as circulation
import theory295_periods as periods

class Companions(unittest.TestCase):
    def test_native_words(self):self.assertTrue(solid.audit()['noncentral_power_hostile_rejected'])
    def test_uniform_collision(self):self.assertTrue(mellin.audit()['two_poles_required'])
    def test_reject_second_pole_crossing(self):self.assertFalse(mellin.contour_guard(1,1,2,'1/10','1/2'))
    def test_secondary(self):self.assertFalse(work2.audit()['T_nonzero_proved'])
    def test_envelope(self):self.assertEqual(circulation.audit()['automatic_promotions'],0)
    def test_compact_periods(self):self.assertEqual(periods.audit()['projective_primitive_rank'],14707)

if __name__=='__main__':unittest.main()
