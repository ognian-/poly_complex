import sys
from pathlib import Path
import unittest
from itertools import combinations, product
from fractions import Fraction as Q

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
from theory263_leaf_information import (GuardError, construct, enumeration_information, enumerated_masses,
    expected_rank, factor_information, fixture_weights, joint_cumulant, vertex_information)


class LeafInformationTests(unittest.TestCase):
    def test_all_proper_leaf_sets_through_five_vertices(self):
        cases = 0
        for n in range(2, 6):
            weights = fixture_weights(n)
            for size in range(n):
                for leaves in combinations(range(n), size):
                    leaves = list(leaves)
                    fast = factor_information(n, leaves, weights)
                    independent = enumeration_information(n, leaves, weights)
                    for key in ("partition", "mean", "covariance", "rank"):
                        self.assertEqual(fast[key], independent[key], (n, leaves, key))
                    self.assertEqual(independent["basis_count"], (n-size)**(n-2))
                    cases += 1
        self.assertEqual(cases, 56)

    def test_six_vertex_nontrivial_core(self):
        fast = factor_information(6, [0, 1], fixture_weights(6))
        direct = enumeration_information(6, [0, 1], fixture_weights(6))
        self.assertEqual(fast["covariance"], direct["covariance"])
        self.assertEqual(fast["rank"], 11)
        self.assertEqual(fast["nullity"], 4)

    def test_exact_small_core_and_empty_leaf_cases(self):
        for n, leaves, target in ((2, [], 0), (2, [0], 0), (4, [0, 1, 2], 0),
                                   (4, [0, 1], 2), (4, [], 5)):
            panel = factor_information(n, leaves, fixture_weights(n))
            self.assertEqual(panel["rank"], target)
            self.assertEqual(len(panel["nullspace_basis"]), n*(n-1)//2-target)
        self.assertEqual(expected_rank(1, 7), 0)

    def test_independent_block_probabilities(self):
        n, leaves, weights = 5, [0, 1], fixture_weights(5)
        fast = factor_information(n, leaves, weights)
        _, masses = enumerated_masses(n, leaves, [[Q(x) for x in row] for row in weights])
        z = sum(m for _, m in masses)
        blocks = [set(b["indices"]) for b in fast["blocks"]]
        marginal = [{} for _ in blocks]
        for chosen, mass in masses:
            for i, block in enumerate(blocks):
                value = tuple(sorted(set(chosen) & block))
                marginal[i][value] = marginal[i].get(value, Q(0)) + mass/z
        for chosen, mass in masses:
            joint = Q(1)
            for i, block in enumerate(blocks):
                joint *= marginal[i][tuple(sorted(set(chosen) & block))]
            self.assertEqual(joint, mass/z)

    def test_cross_block_covariance_and_third_cumulants(self):
        n, leaves, weights = 5, [0, 1], fixture_weights(5)
        fast = factor_information(n, leaves, weights)
        _, masses = enumerated_masses(n, leaves, [[Q(x) for x in row] for row in weights])
        labels = {i: b for b, block in enumerate(fast["blocks"]) for i in block["indices"]}
        for index in fast["suppressed_loop_indices"]:
            labels[index] = -1
        for a, b in product(range(len(fast["edges"])), repeat=2):
            if labels[a] != labels[b]:
                self.assertEqual(fast["covariance"][a][b], 0)
        for triple in product(range(len(fast["edges"])), repeat=3):
            if len({labels[i] for i in triple}) > 1 or -1 in {labels[i] for i in triple}:
                self.assertEqual(joint_cumulant(masses, triple), 0)
        for gauge in fast["nullspace_basis"]:
            for a, b in product(range(len(fast["edges"])), repeat=2):
                self.assertEqual(sum(joint_cumulant(masses, (i, a, b)) for i in gauge["support"]), 0)

    def test_scale_gauges_leave_entire_law_unchanged(self):
        n, leaves, weights = 5, [0, 1], fixture_weights(5)
        panel = factor_information(n, leaves, weights)
        changed = [r[:] for r in weights]
        for index, block in enumerate(panel["blocks"]):
            for edge_index in block["indices"]:
                a, b = panel["edges"][edge_index]
                changed[a][b] = changed[b][a] = str(Q(changed[a][b]) * (index + 2))
        a, b = panel["edges"][panel["suppressed_loop_indices"][0]]
        changed[a][b] = changed[b][a] = "999"
        second = factor_information(n, leaves, changed)
        self.assertEqual(panel["mean"], second["mean"])
        self.assertEqual(panel["covariance"], second["covariance"])
        _, first = enumerated_masses(n, leaves, [[Q(x) for x in row] for row in weights])
        _, last = enumerated_masses(n, leaves, [[Q(x) for x in row] for row in changed])
        z, zz = sum(x for _, x in first), sum(x for _, x in last)
        self.assertEqual([(t, w/z) for t, w in first], [(t, w/zz) for t, w in last])

    def test_vertex_log_parameter_rank_is_different(self):
        panel = vertex_information(4, [], [1, 2, 3, 5])
        self.assertEqual((panel["edge_rank_before_pullback"], panel["rank"]), (5, 3))
        panel = vertex_information(5, [0, 1], [1, 2, 3, 5, 7])
        self.assertEqual((panel["edge_rank_before_pullback"], panel["rank"]), (6, 2))
        self.assertEqual(vertex_information(2, [], [2, 3])["rank"], 0)
        self.assertEqual(vertex_information(4, [0, 1, 2], [2, 3, 5, 7])["rank"], 0)

    def test_nonpositive_input_rejected_even_if_partition_positive(self):
        for bad in (0, -1):
            weights = fixture_weights(3); weights[0][1] = weights[1][0] = bad
            with self.assertRaises(GuardError):
                factor_information(3, [], weights)
        signed = [[0, Q(2), Q(3)], [Q(2), 0, Q(-1)], [Q(3), Q(-1), 0]]
        _, masses = enumerated_masses(3, [], signed)
        self.assertEqual(sum(m for _, m in masses), 1)
        self.assertTrue(any(m < 0 for _, m in masses))
        with self.assertRaises(GuardError):
            joint_cumulant(masses, (0, 1))

    def test_zero_support_changes_rank_at_boundary(self):
        boundary = [[0, Q(1), Q(1)], [Q(1), 0, Q(0)], [Q(1), Q(0), 0]]
        _, masses = enumerated_masses(3, [], boundary)
        self.assertEqual(sum(m > 0 for _, m in masses), 1)
        self.assertEqual(expected_rank(3, 0), 2)
        with self.assertRaises(GuardError):
            factor_information(3, [], [[str(x) for x in row] for row in boundary])

    def test_shape_and_domain_guards(self):
        weights = fixture_weights(3)
        for leaves in ([0, 1, 2], [0, 0], [3], [True]):
            with self.assertRaises(GuardError): factor_information(3, leaves, weights)
        with self.assertRaises(GuardError): factor_information(1, [], [[0]])
        with self.assertRaises(GuardError): factor_information(11, [], fixture_weights(11))
        for bad in (0.5, True, "1/0"):
            changed = [r[:] for r in weights]; changed[0][1] = changed[1][0] = bad
            with self.assertRaises(GuardError): factor_information(3, [], changed)
        changed = [r[:] for r in weights]; changed[0][1] = "101"
        with self.assertRaises(GuardError): factor_information(3, [], changed)
        changed = [r[:] for r in weights]; changed[0][0] = 1
        with self.assertRaises(GuardError): factor_information(3, [], changed)
        with self.assertRaises(GuardError): construct({"n": 3, "leaves": [], "weights": weights, "signed": True})


if __name__ == "__main__":
    unittest.main()
