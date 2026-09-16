#!/usr/bin/env python3
import unittest

from theory168_naturality_nerve import build


class Theory168NaturalityNerveTests(unittest.TestCase):
    def test_exact_comparison_complex(self):
        panel, matrix, nerve, independent, formal = build()
        self.assertEqual(panel["failures"], 0)
        self.assertEqual(len(matrix["rows"]), 15)
        self.assertEqual(len(nerve["defective_horns"]), 6)
        self.assertTrue(nerve["chain_complex"]["d1_d2_zero"])
        self.assertTrue(nerve["chain_complex"]["d2_d3_zero"])
        self.assertEqual(independent["failures"], 0)
        self.assertEqual(formal["failures"], 0)


if __name__ == "__main__": unittest.main()
