from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
from september_pilot_checks import check_02778


class SeptemberLocalChecks(unittest.TestCase):
    def test_complete_source_fiber_and_height_certificate(self):
        result = check_02778()
        self.assertEqual(len(result["fiber_monomials"]), 5)
        self.assertEqual(sorted(map(len, result["components"])), [1, 4])
        self.assertEqual(result["Pstar_decompositions"], [])
        self.assertTrue(all(value == 0 for value in result["height_sum"].values()))
        self.assertEqual(result["automatic_promotions"], 0)
