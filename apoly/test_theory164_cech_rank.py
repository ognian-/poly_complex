#!/usr/bin/env python3
import unittest
from theory164_cech_rank import compute_census,cech_operator_chart

class CechRankTests(unittest.TestCase):
 def test_obstruction_and_refinement(self):
  p=compute_census();self.assertEqual(p["affine"]["cokernel_dimension"],1);self.assertEqual(p["quadratic_seam"]["obstruction"],2);self.assertEqual(p["quadratic"]["cokernel_dimension"],0)
 def test_coefficients(self):
  p=compute_census();self.assertEqual(p["modular"]["F2_quadratic_obstruction"],0);self.assertNotEqual(p["modular"]["F3_quadratic_obstruction"],0)
 def test_curvature(self):
  p=compute_census();self.assertTrue(p["commutator"]["variation_equals_obstruction"]);self.assertTrue(p["commutator"]["transition_exact"])
 def test_charts(self):
  self.assertFalse(cech_operator_chart(1).boundary_square_failures());self.assertFalse(cech_operator_chart(2).boundary_square_failures())
if __name__=="__main__":unittest.main()
