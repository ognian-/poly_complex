import unittest
from fractions import Fraction as F
from theory328_spectral import *


class NearZeroTests(unittest.TestCase):
    def test_linear(self):
        p=fixture();p['operator']['request']['coupling']='1/4096'
        r=receive_packet(p)
        self.assertGreater(F(r['actual_internal_gap_lower']),0)
        self.assertLess(F(r['actual_internal_gap_lower']),F('1/4096'))
    def test_zero(self):
        p=fixture();p['operator']['request']['coupling']='0'
        r=receive_packet(p);self.assertIsNone(r['reduced_ground_green_L2_upper'])
        self.assertEqual(r['actual_internal_gap_lower'],'0')
    def test_actual_metric_guard(self):
        p=fixture();p['output_norm']='unknown K3 Ricci-flat metric'
        with self.assertRaises(ValueError):receive_packet(p)


if __name__=='__main__':unittest.main()
