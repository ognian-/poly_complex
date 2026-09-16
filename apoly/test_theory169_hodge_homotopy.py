#!/usr/bin/env python3
import unittest
from theory169_hodge_homotopy import build_panel,jsonable

class Theory169HodgeHomotopyTests(unittest.TestCase):
    def test_corrected_naturality(self):
        panel=jsonable(build_panel());self.assertEqual(panel["failures"],0)
        self.assertEqual(len(panel["groupoid"]["arrows"]),9);self.assertEqual(len(panel["groupoid"]["composable_triangles"]),27)
        self.assertEqual(set(panel["correction"]["wrong_dK_only_residual"]),{"u0","u1"})

if __name__=="__main__":unittest.main()
