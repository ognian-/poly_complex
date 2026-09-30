"""Exact companions and hostile receiver tests; countable proof is separate."""
from copy import deepcopy
import json
import unittest

import theory332_uniform as native


class UniformTests(unittest.TestCase):
    def test_fracture_signs_at_three_primes(self):
        for ell in (2, 3, 5):
            packet = native.fixture()
            packet["ell"] = ell
            result = native.receive_packet(packet)
            for row in result["signed_coordinate_checks"]:
                f, r, m = map(dict, (row["input"], row["R_part"], row["M_x_part"]))
                actual = {e: (r.get(e, 0)-m.get(e, 0)) % ell for e in set(r)|set(m)}
                self.assertEqual({e: c for e, c in actual.items() if c}, f)
            self.assertEqual(result["H1_fibre"], 0)
            self.assertEqual(result["principal_part_equals_limit_from_parameter"], 2)

    def test_exact_uniform_modulus_and_copy_tail(self):
        packet = native.fixture()
        packet["section"]["tail"].update(exponent_slope=2, exponent_shift=-5, index_offset=3)
        packet["requested_uniform_denominator"] = 3
        result = native.receive_packet(packet)
        self.assertEqual(result["tail_enters_precision_from_parameter"], 4)
        self.assertEqual(result["uniform_copy_tail_cutoff_at_precision"], 7)
        tail = result["normalized_section"]["tail"]
        for n in range(1, 60):
            self.assertEqual(tail["exponent_slope"]*n+tail["exponent_shift"] >= 3, n >= 4)
            if n+tail["index_offset"] >= 7:
                self.assertGreaterEqual(tail["exponent_slope"]*n+tail["exponent_shift"], 3)

    def test_weak_only_moving_tail_rejected(self):
        for slope in (-4, -1, 0):
            packet = native.fixture()
            packet["section"]["tail"]["exponent_slope"] = slope
            with self.assertRaises(ValueError):
                native.receive_packet(packet)
        packet = native.fixture()
        packet["requested_uniform_denominator"] = 0
        with self.assertRaises(ValueError):
            native.receive_packet(packet)

    def test_stationary_and_roos_arithmetic(self):
        for ell in (2, 3, 5):
            packet = native.fixture("uniform-stationary")
            packet["ell"] = ell
            result = native.receive_packet(packet)
            self.assertTrue(result["finite_telescoping_and_preimage_checked"])
            self.assertTrue(result["W_T_equals_X_direct_sum"])
            for row in result["shift_checks"]:
                e = row["state"]["e"]
                self.assertEqual(row["sigma_n_state"]["e"], e)
            self.assertFalse(result["topological_or_solid_derived_limit_claimed"])

    def test_stationary_rejects_discrete_moving_layer(self):
        packet = native.fixture("uniform-stationary")
        packet["state_section"]["tail"] = {"kind": "moving-D-layer", "outer_offset": 0,
                                               "D_vector": packet["D_vector"]}
        with self.assertRaises(ValueError):
            native.receive_packet(packet)

    def test_threshold_exact_formula_and_hostile_witness(self):
        packet = native.fixture("uniform-invisible")
        packet["offset"] = 2
        result = native.receive_packet(packet)
        for row in result["exact_probe_values"]:
            active = type(row["parameter"]) is int and row["parameter"] <= row["tower_level"]+2
            self.assertEqual(bool(row["value"]), active)
        self.assertFalse(result["forced_diagonal_continuous"])
        self.assertTrue(result["uniform_H1_class_nonzero"])
        self.assertTrue(result["hostile_witness"]["p_value"])
        self.assertFalse(result["same_representative_class_zero_in_weak_receiver"])

    def test_singleton_separates_weak_and_uniform_H1(self):
        packet = native.fixture("uniform-invisible")
        packet["family"] = "singleton"
        result = native.receive_packet(packet)
        for row in result["exact_probe_values"]:
            self.assertEqual(bool(row["value"]), row["parameter"] == row["tower_level"])
        self.assertTrue(result["forced_diagonal_continuous"])
        self.assertTrue(result["same_representative_class_zero_in_weak_receiver"])
        self.assertTrue(result["nonzero_kernel_of_uniform_to_weak_H1_map"])
        self.assertTrue(result["every_point_evaluation_class_zero"])

    def test_hostile_cutoffs_are_entered_not_hardcoded(self):
        packet = native.fixture("uniform-hostiles")
        packet.update(cutoff=23, claimed_denominator=29, precision=17)
        result = native.receive_packet(packet)
        hostile = result["unbounded_negative_moving_copy"]
        self.assertEqual(hostile["parameter"], 30)
        self.assertTrue(hostile["violates_entered_denominator"])
        self.assertEqual(result["admissible_moving_copy"]["enters_precision_from_parameter"], 17)

    def test_guards_nested_shapes_and_no_mutation(self):
        packet = native.fixture()
        original = deepcopy(packet)
        result = native.receive_packet(packet)
        self.assertEqual(packet, original)
        result["input"]["section"]["tail"]["index_offset"] = 4
        self.assertEqual(packet, original)
        for key, value in (("topology", "coordinate-product-subspace"),
                           ("tensor_category", "solid"), ("ell", True), ("unknown", 0)):
            hostile = deepcopy(packet)
            hostile[key] = value
            with self.assertRaises(ValueError):
                native.receive_packet(hostile)
        hostile = deepcopy(packet)
        hostile["section"]["tail"]["exponent_slope"] = True
        with self.assertRaises(ValueError):
            native.receive_packet(hostile)

    def test_invisible_requires_nonzero_negative_D_and_family(self):
        for key, value in (("D_vector", []), ("family", "sampled"), ("offset", True)):
            packet = native.fixture("uniform-invisible")
            packet[key] = value
            with self.assertRaises(ValueError):
                native.receive_packet(packet)
        packet = native.fixture("uniform-invisible")
        packet["D_vector"][0]["terms"] = [[0, 1]]
        with self.assertRaises(ValueError):
            native.receive_packet(packet)

    def test_json_roundtrip_all_modes_and_certificate(self):
        for mode in ("uniform-fracture", "uniform-stationary", "uniform-invisible", "uniform-hostiles"):
            packet = json.loads(json.dumps(native.fixture(mode)))
            json.dumps(native.receive_packet(packet))
        result = native.certificate()
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertEqual(json.loads(json.dumps(result))["singleton"]["forced_eventual_diagonal"], "identically zero")


if __name__ == "__main__":
    unittest.main()
