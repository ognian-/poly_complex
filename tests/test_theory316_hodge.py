import unittest
from copy import deepcopy

from sage.all import QQ, NumberField, PolynomialRing

import theory316_hodge as h


class CommonFieldDescentTests(unittest.TestCase):
    def test_shared_quadratic_maps_descend_as_cycle_classes(self):
        p = h.example_packet()
        p["combination"] = ["3/2", "-2"]
        r = h.receive_packet(p)
        self.assertEqual(r["trace_class"], p["combination"])
        self.assertEqual(r["base_realizable_subspace_rank"], 2)
        self.assertEqual(r["relative_galois_degree"], 2)
        self.assertEqual(r["minimal_nonzero_class_field"]["relative_degree"], 1)
        self.assertTrue(any(a["root_exponents"] == [2, 2] for a in r["relative_character_table"]))

    def test_independent_quadratic_roots_kill_every_nonzero_combination(self):
        p = h.example_packet("mixed-degree1-degree2")
        p["combination"] = ["1", "-3/7"]
        r = h.receive_packet(p)
        self.assertEqual(r["trace_class"], ["0", "0"])
        self.assertFalse(r["requested_class_realizable_over_base"])
        self.assertEqual(r["minimal_nonzero_class_field"]["relative_degree"], 2)
        self.assertEqual(r["class_gram"], [[8192, 0], [0, 8192]])

    def test_actual_degree_three_map_has_order_four_phase_obstruction(self):
        r = h.receive_packet(h.example_packet("mixed-degree3-degree1"))
        self.assertEqual(r["base_degree"], 8)
        self.assertEqual(r["extension_degree"], 32)
        self.assertEqual(r["minimal_nonzero_class_field"]["relative_degree"], 4)
        self.assertEqual({a["product_exponent"] for a in r["relative_character_table"]}, {0, 1, 2, 3})
        self.assertEqual(r["class_gram"], [[12288, 0], [0, 12288]])

    def test_literal_minimal_field_rebase_restores_both_classes(self):
        for kind in ("mixed-degree1-degree2", "mixed-degree3-degree1"):
            with self.subTest(kind=kind):
                p = h.example_packet(kind)
                original = h.receive_packet(p)
                lifted = h.receive_packet(h.minimal_field_packet(p))
                self.assertEqual(lifted["base_realizable_subspace_rank"], 2)
                self.assertEqual(lifted["trace_class"], ["1", "0"])
                self.assertEqual(lifted["class_gram"], original["class_gram"])
                self.assertEqual(lifted["base_degree"], original["base_degree"]*original["minimal_nonzero_class_field"]["relative_degree"])

    def test_zero_class_never_claimed_obstructed(self):
        p = h.example_packet("mixed-degree1-degree2")
        p["combination"] = ["0", "0"]
        self.assertTrue(h.receive_packet(p)["requested_class_realizable_over_base"])

    def test_wrong_root_rejected(self):
        p = h.example_packet()
        p["left_normalization_root"] = ["0"]*8
        with self.assertRaises(ValueError):
            h.receive_packet(p)

    def test_omitted_or_duplicate_automorphism_rejected(self):
        p = h.example_packet("mixed-degree1-degree2")
        p["automorphism_images"].pop()
        with self.assertRaises(ValueError):
            h.receive_packet(p)
        p = h.example_packet()
        p["automorphism_images"][0] = p["automorphism_images"][1][:]
        with self.assertRaises(ValueError):
            h.receive_packet(p)

    def test_automorphism_must_fix_actual_base(self):
        p = h.example_packet()
        L = h._field(p["extension_modulus"], "theta", 32)
        eta = h._element(p["base_generator_image"], L)
        bad = next(a for a in L.automorphisms() if a(eta) != eta)
        p["automorphism_images"][0] = h._coords(bad(L.gen()), L)
        with self.assertRaisesRegex(ValueError, "does not fix"):
            h.receive_packet(p)

    def test_same_j_or_forged_receipt_not_a_map(self):
        p = h.example_packet()
        p["left_map"] = {"j": "1728", "degree": 1}
        with self.assertRaises(ValueError):
            h.receive_packet(p)
        with self.assertRaises(ValueError):
            h.receive_packet(h.receive_packet(h.example_packet()))

    def test_source_field_embedding_and_target_roots_must_match(self):
        p = h.example_packet("mixed-degree1-degree2")
        p["right_field_generator"] = ["0"]*4
        with self.assertRaises(ValueError):
            h.receive_packet(p)

    def test_boolean_float_tuple_and_noncanonical_rational_rejected(self):
        for bad in (True, 1.0, "2/2"):
            p = h.example_packet()
            p["combination"][0] = bad
            with self.assertRaises(ValueError):
                h.receive_packet(p)
        p = h.example_packet()
        p["automorphism_images"] = tuple(p["automorphism_images"])
        with self.assertRaises(ValueError):
            h.receive_packet(p)

    def test_wrong_receiver_and_integral_coefficient_rejected(self):
        for key, value in (("receiver", "native-N2222-supplied-isogeny-maps"), ("coefficient", "Z")):
            p = h.example_packet()
            p[key] = value
            with self.assertRaises(ValueError):
                h.receive_packet(p)

    def test_moduli_base_root_and_extra_metadata_rejected(self):
        p = h.example_packet()
        p["extension_modulus"] = ["-1", "0", "1"]
        with self.assertRaises(ValueError):
            h.receive_packet(p)
        p = h.example_packet()
        p["base_zeta8"] = ["0"]*4
        with self.assertRaises(ValueError):
            h.receive_packet(p)
        p = h.example_packet()
        p["descends"] = "yes"
        with self.assertRaises(ValueError):
            h.receive_packet(p)

    def test_fixture_and_returned_input_copy_isolation(self):
        p = h.example_packet()
        p["left_map"]["u"][0] = "0"
        fresh = h.example_packet()
        r = h.receive_packet(fresh)
        r["input"]["left_map"]["u"][0] = "0"
        self.assertEqual(h.receive_packet(fresh)["base_realizable_subspace_rank"], 2)
        self.assertEqual(h.example_packet()["left_map"]["u"], ["7/9"])

    def test_root_phase_is_literal_changed_map_not_changed_field_verdict(self):
        p = h.example_packet("mixed-degree3-degree1")
        L = h._field(p["extension_modulus"], "theta", 32)
        B = h._field(p["base_modulus"], "base", 32)
        inclusion = B.hom([h._element(p["base_generator_image"], L)], L)
        ii = inclusion(h._element(p["base_zeta8"], B))**2
        before = h.receive_packet(p)
        p["left_normalization_root"] = h._coords(ii*h._element(p["left_normalization_root"], L), L)
        after = h.receive_packet(p)
        self.assertNotEqual(before["input_sha256"], after["input_sha256"])
        self.assertNotEqual(before["actual_normalized_maps"][0]["q_equals_y_times"], after["actual_normalized_maps"][0]["q_equals_y_times"])
        self.assertEqual(before["minimal_nonzero_class_field"]["relative_degree"], after["minimal_nonzero_class_field"]["relative_degree"])

    def test_scope_never_promotes_chow_or_native_descent(self):
        r = h.receive_packet(h.example_packet())
        for flag in ("chow_generator_equality_asserted", "zero_trace_in_chow_asserted", "native_quotient_descent_asserted"):
            self.assertFalse(r[flag])
        self.assertEqual(r["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
