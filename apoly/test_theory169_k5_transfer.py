#!/usr/bin/env python3
import unittest
from theory169_k5_transfer import build_panel,jsonable

class Theory169K5TransferTests(unittest.TestCase):
    def test_nonvacuous_K5(self):
        panel=jsonable(build_panel());self.assertEqual(panel["failures"],0)
        self.assertEqual(panel["operations"]["4"]["nonzero_input_words"],20)
        self.assertEqual(panel["K5"]["nontrivial_boundaries"],120)
        self.assertEqual(len(panel["missing_Koszul_control"]["failures"]),48)

if __name__=="__main__":unittest.main()
