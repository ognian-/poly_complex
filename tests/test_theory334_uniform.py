from copy import deepcopy
import json
import unittest

import theory334_uniform as native


class CompactProductTests(unittest.TestCase):
    def test_native_escape_residual_three_primes(self):
        for ell in (2, 3, 5):
            packet = native.fixture()
            packet["ell"] = ell
            result = native.analyze(packet)["result"]
            j = result["witness_inner"]
            residual = {row["copy_index"]: row["terms"] for row in result["full_entered_quotient_residual"]}
            self.assertEqual(residual[j], [[-1, 1]])
            self.assertGreater(j, result["uniform_inner_bound_at_witness"])
            self.assertGreater(j, result["diagonal_inner_bound"])

    def test_one_entire_symbolic_point_not_probewise_choice(self):
        packet = native.fixture()
        packet["uniform_inner_bounds"] = {"prefix": [64, 0], "tail_slope": 4, "tail_shift": 17}
        result = native.analyze(packet)["result"]
        bounds = result["normalized_bounds"]
        for r in range(150):
            t = native.escape_point_coordinate(bounds, r)
            self.assertEqual(t, 1+max(native.bound_at(bounds, r), r))
            self.assertGreater(t, r)
        self.assertEqual(native.escape_point_coordinate(bounds, 0), 65)

    def test_entered_cutoffs_determine_exact_offending_row(self):
        packet = native.fixture()
        packet.update(weak_outer_support_bound=23, requested_min_outer=41,
                      diagonal_at_escape_point=[{"copy_index": 31, "terms": [[-2, 1]]}])
        result = native.analyze(packet)["result"]
        self.assertEqual(result["witness_outer"], 41)
        self.assertGreater(result["witness_inner"], 41)

    def test_zero_diagonal_and_uniform_row_are_allowed(self):
        packet = native.fixture()
        packet.update(uniform_row_at_witness=[], diagonal_at_escape_point=[])
        result = native.analyze(packet)["result"]
        self.assertEqual(result["diagonal_inner_bound"], -1)
        self.assertTrue(result["escape_coordinate_residual_nonzero"])

    def test_inconsistent_supplied_uniform_support_bound_rejected(self):
        packet = native.fixture()
        packet["uniform_inner_bounds"] = {"prefix": [], "tail_slope": 0, "tail_shift": 0}
        packet["uniform_row_at_witness"] = [{"copy_index": 1, "terms": [[-1, 1]]}]
        with self.assertRaises(ValueError):
            native.analyze(packet)

    def test_actual_weak_row_and_cylinder_components(self):
        result = native.analyze(native.fixture("weak-row"))["result"]
        self.assertEqual(result["actual_q_row_value"], [{"copy_index": 7, "terms": [[-1, 1]]}])
        self.assertTrue(result["q_r_in_Xw"])
        self.assertFalse(result["q_r_in_Xu"])
        self.assertEqual(result["inner_component_checks"][-1]["component"], [[-1, 1]])

    def test_infinity_and_affine_product_points(self):
        packet = native.fixture("weak-row")
        packet["product_point"] = {"prefix": [], "tail": {"kind": "infinity"}}
        self.assertEqual(native.analyze(packet)["result"]["actual_q_row_value"], [])
        packet["product_point"] = {"prefix": [], "tail": {"kind": "affine-finite", "slope": 3, "shift": 4}}
        self.assertEqual(native.analyze(packet)["result"]["parameter_coordinate"], 10)

    def test_shared_coordinate_diagonal_is_not_false_nonimage(self):
        for family in ("shared-coordinate", "fixed-inner"):
            packet = native.fixture("hostile-diagonal")
            packet["family"] = family
            result = native.analyze(packet)["result"]
            self.assertTrue(result["weak_H1_class_zero"])
            self.assertTrue(result["uniform_zero_lift_exists"])
            self.assertFalse(result["independent_product_coordinate_escape_applies"])

    def test_wrong_topology_parameter_axes_category_claims_raise(self):
        for key, value in (("parameter", "T=omega+1"), ("topologies", "all-discrete"),
                           ("category", "solid"), ("axes", "outer=inner"),
                           ("output", "universal-impossibility"), ("unknown", 0), ("ell", True)):
            packet = native.fixture()
            packet[key] = value
            with self.assertRaises(ValueError):
                native.analyze(packet)

    def test_nested_literal_and_principal_part_guards(self):
        for key, value in (("principal_part", []), ("principal_part", [[0, 1]]),
                           ("principal_part", [[-1, 1], [-1, 1]]),
                           ("uniform_inner_bounds", {"prefix": [True], "tail_slope": 1, "tail_shift": 0}),
                           ("probe_outer_indices", [0, 0]), ("weak_outer_support_bound", True)):
            packet = native.fixture()
            packet[key] = value
            with self.assertRaises(ValueError):
                native.analyze(packet)
        packet = native.fixture("weak-row")
        packet["product_point"]["tail"] = {"kind": "unexamined"}
        with self.assertRaises(ValueError):
            native.analyze(packet)

    def test_no_input_aliasing_and_exact_runtime_wrapper(self):
        for mode in ("support-escape", "weak-row", "hostile-diagonal"):
            packet = native.fixture(mode)
            before = deepcopy(packet)
            receipt = native.receive_packet(packet)
            self.assertEqual(receipt, native.analyze(packet))
            receipt["input"]["ell"] = 5
            self.assertEqual(packet, before)
            json.dumps(receipt)

    def test_certificate_retains_old_theorems_and_authority(self):
        result = native.certificate()
        self.assertTrue(result["written_theorem"]["comparison_F_not_surjective"])
        self.assertTrue(result["written_theorem"]["Theory333_compact_kernel_split_preserved"])
        self.assertTrue(result["written_theorem"]["Theory333_omega_plus_one_surjectivity_unchanged"])
        self.assertTrue(result["written_theorem"]["countable_compact_surjectivity_sufficient"])
        self.assertFalse(result["written_theorem"]["countability_is_iff_claimed"])
        self.assertEqual(result["automatic_promotions"], 0)
        json.loads(json.dumps(result))


if __name__ == "__main__":
    unittest.main()
