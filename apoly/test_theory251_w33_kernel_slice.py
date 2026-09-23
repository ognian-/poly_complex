#!/usr/bin/env python3
"""Independent cheap invariants of the pinned W(3,3) slice receipt."""
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class KernelSliceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.row = json.loads((ROOT / "theory251-w33-kernel-slice.json").read_text())["exact"]

    def test_graph_and_two_rank_routes(self):
        slice_ = self.row["slice"]
        self.assertEqual(slice_["edges"] - slice_["vertices"] + slice_["components"], 3)
        self.assertEqual(1 - slice_["fixed_vertices"] + slice_["fixed_edges"], 1)
        self.assertEqual((slice_["H1_rank"] - slice_["k_H1_trace"]) // 2, 1)
        self.assertEqual(slice_["independent_rational_cycle_matrix_rank"], 1)

    def test_integral_witness_boundary(self):
        terms = self.row["explicit_witness"]["terms"]
        balance = {}
        for (point, line), coefficient in terms:
            balance[("P", point)] = balance.get(("P", point), 0) - coefficient
            balance[("L", line)] = balance.get(("L", line), 0) + coefficient
        self.assertTrue(terms)
        self.assertEqual(set(balance.values()), {0})
        self.assertEqual(len(terms), 8)

    def test_guards_and_scope(self):
        self.assertTrue(all(self.row["guards"].values()))
        self.assertEqual(self.row["kernel_size"], 4)
        self.assertEqual(self.row["ambient_k_H1_trace"], 9)


if __name__ == "__main__":
    unittest.main()
