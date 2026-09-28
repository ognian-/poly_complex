import copy
import unittest

from theory315_hodge import (
    certificate, validate_map, receive_packet, example_packet, finite_audit,
    tensor_audit, rational, F2, F4, universal_three_identity_audit,
)


class SuppliedMapAndFiniteLocus(unittest.TestCase):
    def test_universal_identity_not_just_special_values(self):
        self.assertTrue(universal_three_identity_audit()["coefficient_checks_exact"])

    def test_four_literal_map_families(self):
        for kind, degree, dimension in (("degree1-old", 1, 1), ("degree2-new", 2, 2),
                                         ("degree3-quadratic", 3, 2), ("degree3-quartic", 3, 4)):
            result = validate_map(certificate(kind))
            self.assertEqual(result["map_degree"], degree)
            self.assertEqual(result["field_degree"], dimension)
            self.assertTrue(result["map_identity_checked"])
            self.assertTrue(result["kernel_checked"])
        self.assertEqual(validate_map(certificate())["source_parameter_square"], ["196", "0"])

    def test_actual_altered_map_accepted_not_root_label_lookup(self):
        original = certificate()
        opposite = copy.deepcopy(original)
        for v in opposite["y_numerator"]:
            for i, c in enumerate(v):
                v[i] = str(-rational(c))
        opposite["differential_scalar"][0] = "-1"
        a, b = validate_map(original), validate_map(opposite)
        self.assertNotEqual(a["certificate_sha256"], b["certificate_sha256"])
        self.assertEqual(a["map_degree"], b["map_degree"])

    def test_coefficient_mutation_rejected(self):
        for key in ("x_numerator", "y_numerator", "target_coefficients", "kernel_polynomial"):
            p = certificate()
            p[key][0][0] = str(rational(p[key][0][0])+1)
            with self.assertRaises(ValueError, msg=key):
                validate_map(p)

    def test_wrong_parameter_differential_degree_rejected(self):
        for key, value in (("u", ["1", "0"]), ("differential_scalar", ["2", "0"]),
                           ("degree", 2), ("degree", 3.0), ("degree", True)):
            p = certificate()
            p[key] = value
            with self.assertRaises(ValueError):
                validate_map(p)

    def test_unreduced_map_and_bad_kernel_rejected(self):
        p = certificate("degree1-old")
        p["x_numerator"] = [["0"], ["0"], ["1"]]
        p["x_denominator"] = [["0"], ["1"]]
        with self.assertRaises(ValueError):
            validate_map(p)
        p = certificate()
        p["kernel_polynomial"] = [["1", "0"]]
        with self.assertRaises(ValueError):
            validate_map(p)

    def test_exact_field_and_coordinate_schema(self):
        for modulus in (["-1", "0", "1"], ["-2", "0", "2"], ["-2", "0", True], ["-2", "0", "1", "0"]):
            p = certificate()
            p["field_modulus"] = modulus
            with self.assertRaises(ValueError):
                validate_map(p)
        for value in (True, 1.0, 1, "1.0", "2/2", "__import__('os')"):
            p = certificate()
            p["u"][0] = value
            with self.assertRaises(ValueError):
                validate_map(p)

    def test_forged_outputs_and_extra_metadata_rejected(self):
        p = certificate()
        for bad in ({**p, "map_identity_checked": True}, validate_map(p),
                    {k: v for k, v in p.items() if k != "kernel_polynomial"}):
            with self.assertRaises(ValueError):
                validate_map(bad)

    def test_all_mixed_degree_normalizations(self):
        for ds in (1, 2, 3):
            for dt in (1, 2, 3):
                out = tensor_audit(ds, dt)
                self.assertEqual(out["native_gram"], [[4096*ds*dt, 0], [0, 4096*ds*dt]])
                self.assertEqual(out["curve_channel_traces"], [16*ds, 16*dt])
                self.assertEqual(out["K_rank"], 8)
                self.assertEqual(out["eight_translates_rank"], 2)

    def test_mixed_old_new_native_actual_packets(self):
        for left, right, scale in (("degree1-old", "degree3-quadratic", 12288),
                                    ("degree2-new", "degree3-quartic", 24576),
                                    ("degree3-quadratic", "degree3-quartic", 36864)):
            out = receive_packet(example_packet(left, right))
            self.assertEqual(out["normalization"]["native_gram"], [[scale, 0], [0, scale]])
            self.assertEqual(out["middle_Hodge_rank"], 2)
            self.assertEqual(out["new_uniform_rank"], 0)

    def test_native_guard_and_derived_receipt_hostiles(self):
        for key, value in (("coefficient", "C"), ("receiver", "all-Hodge"),
                           ("native_degree", 48), ("native_degree", 64.0),
                           ("left_channel", "fixed"), ("beta", [True, 2, 2, 2]),
                           ("left_map", validate_map(certificate()))):
            p = example_packet()
            p[key] = value
            with self.assertRaises(ValueError):
                receive_packet(p)

    def test_channel_character_and_raw_certificate_memory(self):
        p = example_packet()
        first = receive_packet(p)
        p["left_channel"] = "minus"
        second = receive_packet(p)
        self.assertNotEqual(first["channels"], second["channels"])
        self.assertNotEqual(first["input_sha256"], second["input_sha256"])
        p["beta"] = [6]*4
        third = receive_packet(p)
        self.assertEqual(third["beta"], [6]*4)
        self.assertEqual(third["input"]["left_map"], p["left_map"])
        p["left_map"]["degree"] = 2
        self.assertEqual(third["input"]["left_map"]["degree"], 1)

    def test_normalization_cache_is_not_exposed_by_native_output(self):
        first = receive_packet(example_packet())
        first["normalization"]["native_gram"][0][0] = -1
        second = receive_packet(example_packet())
        self.assertEqual(second["normalization"]["native_gram"], [[12288, 0], [0, 12288]])
        tensor_audit(1, 1)
        with self.assertRaises(ValueError):
            tensor_audit(True, 1)

    def test_complete_six_affine_plus_six_boundary(self):
        out = finite_audit()
        self.assertEqual(out["affine_solution_count"], 6)
        self.assertEqual(out["infinity_local_length"], 6)
        self.assertEqual(out["projective_bezout_total"], 12)
        self.assertEqual(out["infinity_support_count"], 1)
        self.assertEqual(out["base_square_support_count"], 5)
        self.assertEqual(out["base_square_196_multiplicity"], 2)
        self.assertTrue(out["affine_solutions_reduced"])
        self.assertTrue(F2.is_irreducible() and F4.is_irreducible())


if __name__ == "__main__":
    unittest.main()
