import unittest
import sympy as s
from theory297_circulation import packet

class NativeCirculationTests(unittest.TestCase):
    def test_square(self):
        p=packet(4)
        self.assertEqual(p['full_spectrum'],{'2':2,'4':2})
        self.assertEqual(p['full_laplacian'].det(),64)
        self.assertTrue(p['filler_lift_checked'])
    def test_pentagon(self):
        p=packet(5)
        self.assertEqual(p['full_laplacian'].det(),125)
        self.assertEqual(p['full_trace'],15)
        self.assertEqual(len(p['native']['parallel_paths']),2)
    def test_response_and_metric_memory(self):
        for n in (4,5):
            p=packet(n)
            self.assertEqual(p['full_characteristic_polynomial'],p['response_identity'])
            self.assertNotEqual(p['full_trace'],p['naive_reduced_trace'])

if __name__=='__main__':unittest.main()
