#!/usr/bin/env python3
import unittest
from theory164_bridges import compute_bridges

class BridgeTests(unittest.TestCase):
 def test_nodal(self):
  h=compute_bridges()["higher_Chow_nearby"];self.assertTrue(h["normalization_pushforward"]["zero"]);self.assertFalse(h["geometric_comparison"]["constructed_nearby_cycle_functor"])
 def test_apartment(self):
  p=compute_bridges();self.assertTrue(p["A2"]["six_cycle"]);self.assertTrue(p["A2"]["S3_orientation_is_sign"]);self.assertTrue(all(x["orientation_cycle"] for x in p["type_A"]))
 def test_coefficients(self):
  c=compute_bridges()["coefficients"];self.assertTrue(c["condensed"]["multiplicity_stabilization_preserved"]);self.assertFalse(c["solid"]["unrestricted_solidification_computed"]);self.assertTrue(all(all(x["exact"] for x in t["rows"]) for t in c["towers"]))
if __name__=="__main__":unittest.main()
