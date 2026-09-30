from copy import deepcopy
import json
import unittest

import theory333_uniform as native


class UniformComparisonTests(unittest.TestCase):
    def test_mixed_kernel_exact_decomposition_three_primes(self):
        for ell in (2, 3, 5):
            packet = native.fixture()
            packet["ell"] = ell
            result = native.analyze(packet)["result"]
            self.assertTrue(result["class_in_comparison_kernel"])
            for row in result["exact_probe_decomposition"]:
                self.assertEqual(native.arithmetic._add(row["p"], row["splitting"], ell, -1), row["support_part"])
                if row["parameter"] == "infinity":
                    self.assertEqual(row["eventual_c"], [])

    def test_support_and_selection_are_independent(self):
        packet = native.fixture()
        packet["selection_scale"] = 0
        support = native.analyze(packet)["result"]
        self.assertTrue(support["support_component_nonzero"])
        self.assertFalse(support["selection_component_nonzero"])
        packet = native.fixture()
        packet["support_scale"] = 0
        selection = native.analyze(packet)["result"]
        self.assertFalse(selection["support_component_nonzero"])
        self.assertTrue(selection["selection_component_nonzero"])
        self.assertFalse(selection["selection_hostile"]["global_discrete_continuity"])

    def test_zero_kernel_family_not_promoted_to_nonzero(self):
        packet = native.fixture()
        packet.update(selection_scale=0, support_scale=0)
        self.assertFalse(native.analyze(packet)["result"]["uniform_H1_class_nonzero"])

    def test_inner_projection_is_actual_quotient_A_linear(self):
        rows = [{"copy_index": 0, "terms": [[-3, 2], [-1, 1]]},
                {"copy_index": 4, "terms": [[-2, 1]]}]
        for cutoff in (0, 2, 5):
            for power in range(5):
                self.assertEqual(native.project(native.times_x(rows, power), cutoff),
                                 native.times_x(native.project(rows, cutoff), power))
        self.assertEqual(native.times_x(rows, 3), [])

    def test_surjective_lift_triangular_remainder(self):
        for ell in (2, 3, 5):
            packet = native.fixture("surjective-lift")
            packet["ell"] = ell
            packet["inner_offset"] = 2
            packet["moving_D_vector"] = [{"copy_index": 3, "terms": [[-2, 1], [-1, 1]]}]
            packet["limit_D_vector"] = [{"copy_index": 7, "terms": [[-1, 1]]}]
            result = native.analyze(packet)["result"]
            for row in result["exact_probe_lift"]:
                self.assertEqual(native.arithmetic._add(row["u"], row["Ww_remainder"], ell), row["q"])
                if row["parameter"] == "infinity" or row["parameter"] <= row["outer"]:
                    self.assertEqual(row["Ww_remainder"], [])
            self.assertTrue(result["same_weak_H1_class"])
            self.assertFalse(result["uniform_lift_linear_or_canonical_claimed"])

    def test_surjective_row_stabilization_bound(self):
        packet = native.fixture("surjective-lift")
        packet["probe_outer_indices"] = [0, 4, 12]
        packet["probe_parameters"] = [0, 4, 12, 32, "infinity"]
        result = native.analyze(packet)["result"]
        bounds = {row["outer"]: row for row in result["bounds"]}
        for row in result["exact_probe_lift"]:
            t = row["parameter"]
            if type(t) is int and t >= bounds[row["outer"]]["uniform_row_stable_from_parameter"]:
                self.assertEqual(row["u"], [])

    def test_periodic_verdict_requires_whole_tail(self):
        packet = native.fixture("surjective-lift")
        self.assertTrue(native.analyze(packet)["result"]["weak_H1_class_nonzero_for_this_periodic_family"])
        packet["moving_period"] = [1]
        self.assertFalse(native.analyze(packet)["result"]["weak_H1_class_nonzero_for_this_periodic_family"])
        packet["moving_period"] = [0]
        packet["limit_D_vector"] = [{"copy_index": 0, "terms": [[-1, 1]]}]
        packet["limit_period"] = [0, 1]
        self.assertTrue(native.analyze(packet)["result"]["weak_H1_class_nonzero_for_this_periodic_family"])

    def test_threshold_is_not_kernel_despite_pointwise_invisibility(self):
        result = native.analyze(native.fixture("hostile-threshold"))["result"]
        self.assertTrue(result["every_point_old_H1_class_zero"])
        self.assertFalse(result["class_in_comparison_kernel"])
        self.assertFalse(result["forced_eventual_c_in_Xw"])

    def test_symbolic_hostiles_use_entered_bounds(self):
        packet = native.fixture()
        packet.update(claimed_outer_bound=23, claimed_discrete_tail_cutoff=29)
        result = native.analyze(packet)["result"]
        self.assertEqual(result["support_hostile"]["outer"], 29)
        self.assertEqual(result["selection_hostile"]["parameter"], 29)

    def test_fixed_guards_and_bool_unknowns_raise(self):
        for key, value in (("ell", True), ("category", "solid"), ("projection", "outer-truncation"),
                           ("topologies", "all-discrete"), ("unknown", 1), ("selection_scale", True)):
            packet = native.fixture()
            packet[key] = value
            with self.assertRaises(ValueError):
                native.analyze(packet)
        for key, value in (("D_vector", []), ("probe_outer_indices", [0, 0]),
                           ("probe_parameters", [False]), ("inner_offset", -1)):
            packet = native.fixture()
            packet[key] = value
            with self.assertRaises(ValueError):
                native.analyze(packet)

    def test_canonical_negative_quotient_and_period_guards(self):
        for terms in ([[0, 1]], [[-1, 1], [-1, 1]]):
            packet = native.fixture()
            packet["D_vector"][0]["terms"] = terms
            with self.assertRaises(ValueError):
                native.analyze(packet)
        for period in ([], [True], [2]):
            packet = native.fixture("surjective-lift")
            packet["moving_period"] = period
            with self.assertRaises(ValueError):
                native.analyze(packet)

    def test_no_mutation_and_json_replay(self):
        for mode in ("kernel-split", "surjective-lift", "hostile-threshold"):
            packet = native.fixture(mode)
            before = deepcopy(packet)
            result = native.analyze(packet)
            self.assertEqual(result, native.receive_packet(packet))
            result["input"]["ell"] = 5
            self.assertEqual(packet, before)
            json.dumps(result)
        receipt = native.certificate()
        self.assertEqual(receipt["automatic_promotions"], 0)
        self.assertTrue(json.loads(json.dumps(receipt))["written_theorem"]["comparison_H1_surjective"])


if __name__ == "__main__":
    unittest.main()
