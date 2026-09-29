from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory319_fold as f


class ParallelFoldTests(unittest.TestCase):
    def test_native_period_survives_fold(self):
        out = f.receive_packet(f.fixture())
        self.assertEqual(out["folded_values"], [["2/3"], ["1"]])
        self.assertEqual(out["weighted_harmonic_representative"], [["-2/3"], ["1/3"]])
        self.assertEqual(out["transported_metric"], [["3", "0"], ["0", "2/3"]])
        self.assertEqual(out["cohomology_coordinate_ranks"], [1, 1])
        self.assertEqual(out["forgetful_single_edge_loses_H1_rank"], 1)

    def test_all_small_parallel_counts_and_nonuniform_weights(self):
        for m in range(2, 9):
            p = f.fixture()
            p.update(edge_labels=[f"edge-{i}" for i in range(m)],
                     edge_weights=[str(i+1) for i in range(m)],
                     edge_values=[str(i*i-3) for i in range(m)])
            out = f.receive_packet(p)
            self.assertEqual(out["cohomology_coordinate_ranks"], [1, m-1])
            self.assertEqual(out["source_corner_cohomology_trace_dimensions"], ["1024", str(1024*(m-1))])
            ff = [[F(x) for x in row] for row in out["fold"]]
            inv = [[F(x) for x in row] for row in out["unfold"]]
            self.assertEqual(f.multiply(inv, ff), f.identity(m))

    def test_exact_cycles_have_zero_period(self):
        p = f.fixture()
        p["edge_values"] = ["7", "7"]
        out = f.receive_packet(p)
        self.assertEqual(out["folded_values"], [["7"], ["0"]])
        self.assertEqual(out["weighted_harmonic_representative"], [["0"], ["0"]])

    def test_law_associator_not_erased_by_chain_equivalence(self):
        out = f.receive_packet(f.fixture())
        self.assertTrue(out["all_five_parenthesized_law_maps_intertwine_fold"])
        self.assertFalse(out["retained_law"]["ordinary_composites_equal_at_input"])
        self.assertFalse(out["ordinary_associativity_claimed"])

    def test_strict_guards(self):
        for key, value in [("edge_labels", ["same", "same"]), ("edge_labels", ["only"]),
                           ("edge_labels", ["a", "bad label"]), ("edge_weights", ["0", "1"]),
                           ("edge_weights", ["-1", "1"]), ("edge_weights", [True, "1"]),
                           ("edge_values", ["1"]), ("edge_values", ["2/2", "1"]),
                           ("receiver", "collapsed-unlabelled-graph")]:
            p = f.fixture()
            p[key] = value
            with self.assertRaises(ValueError):
                f.receive_packet(p)
        p = f.fixture()
        p["corner"]["coefficient_indices"] = [1, 2, 1, 1]
        with self.assertRaisesRegex(ValueError, "nonzero"):
            f.receive_packet(p)

    def test_claim_injection_and_input_mutation(self):
        p = f.fixture()
        p["ordinary_associativity"] = True
        with self.assertRaises(ValueError):
            f.receive_packet(p)
        p = f.fixture()
        original = deepcopy(p)
        out = f.receive_packet(p)
        out["input"]["edge_labels"][0] = "changed"
        self.assertEqual(p, original)


if __name__ == "__main__":
    unittest.main()
