from copy import deepcopy
import unittest

import theory329_completion as c


class CompletionConeTests(unittest.TestCase):
    def test_native_cone_and_trace_receiver(self):
        for ell, level in ((2, 0), (2, 2), (3, 1), (5, 1)):
            result = c.receive_packet({**c.fixture(), "ell": ell, "level": level})
            self.assertEqual(result["cone"]["H_minus_one"], 0)
            self.assertEqual(result["cone"]["H_zero"], "i_*(R/U)")
            self.assertTrue(result["actual_witness_trace_bond"])
            self.assertTrue(result["native_trace_quotient_square"])
            self.assertTrue(all(not any(row) for row in result["trace_after_replication_mod_ell"]))
            self.assertFalse(result["solid_exchange_refuted"])
            self.assertFalse(result["original_polynomial_M_reconstructed"])

    def test_complete_mapping_cone_identity_and_homotopy(self):
        # Independent arbitrary-vector formulas, not only generated receipt flags.
        for ell in (2, 3, 5):
            u = [[(j+2*e+1) % ell for e in range(7)] for j in range(3)]
            r0, u1 = c.koszul_cone_d_minus_one(u, ell)
            self.assertEqual(c.koszul_cone_d_zero(r0, u1, ell), [[0]*7 for _ in range(3)])
            for copies, order in ((1, 1), (2, 6), (4, 12)):
                checks = c.finite_cone_checks(copies, order, ell)
                self.assertEqual(checks["basis_vectors_checked"], copies*order)
                self.assertFalse(checks["finite_stage_acyclicity_proves_global_cone_acyclic"])

    def test_x_inverse_modulo_finite_correction(self):
        for ell in (2, 3, 5):
            for start, shift, power in ((0, 0, 1), (3, -2, 2), (5, 1, 4)):
                prefix = [{"copy_index": j, "terms": [[0, 1], [6, ell-1]]}
                          for j in range(start)]
                value = {"prefix": prefix, "tail_start": start, "tail_shift": shift}
                output = c.divide_mod_finite(value, ell, power)
                correction = {row["copy_index"]: dict(row["terms"])
                              for row in output["finite_U_correction"]}
                for j in range(25):
                    g = {e+power: a for e, a in c.coordinate(output["quotient_inverse_representative"], j).items()}
                    u = correction.get(j, {})
                    self.assertFalse(set(g) & set(u))
                    self.assertEqual({**g, **u}, c.coordinate(value, j))
                self.assertTrue(all(e < power for terms in correction.values() for e in terms))

    def test_punctured_pullback_split_retains_negative_prefix(self):
        for ell in (2, 3, 5):
            result = c.receive_packet({**c.fixture("puncture"), "ell": ell})
            split = result["split"]
            principal = {row["copy_index"]: dict(row["terms"])
                         for row in split["finite_principal_Ux_part"]}
            self.assertEqual(set(principal), {0, 3, 4, 5})
            self.assertEqual(split["complete_R_part"]["tail_start"], 6)
            for j in range(25):
                a = c.coordinate(split["complete_R_part"], j)
                b = principal.get(j, {})
                self.assertFalse(set(a) & set(b))
                self.assertEqual({**a, **b}, c.coordinate(split["input"], j))
            self.assertFalse(result["ordinary_to_solid_identification"])

    def test_arbitrary_guarded_symbolic_tail_splits(self):
        for ell in (2, 3, 5):
            for start in (0, 2, 7):
                for shift in (-4, 0, 3):
                    denominator = max(0, -(start+shift), 2 if start else 0)
                    prefix = [{"copy_index": j, "terms": [[-2, 1], [j+1, ell-1]]}
                              for j in range(start)]
                    value = {"prefix": prefix, "tail_start": start, "tail_shift": shift}
                    split = c.split_punctured(value, ell, denominator)
                    principal = {row["copy_index"]: dict(row["terms"])
                                 for row in split["finite_principal_Ux_part"]}
                    for j in range(20):
                        self.assertEqual({**c.coordinate(split["complete_R_part"], j),
                                          **principal.get(j, {})}, c.coordinate(value, j))

    def test_full_laurent_product_is_not_common_denominator_localization(self):
        for denominator in (0, 1, 7, 32):
            result = c.receive_packet({**c.fixture("puncture"), "denominator_power": denominator,
                                      "laurent_tuple": {"prefix": [], "tail_start": 0, "tail_shift": 0}})
            h = result["full_Laurent_product_hostile"]
            self.assertLess(h["exponent"], -denominator)
            self.assertFalse(h["global_membership_R_x"])
        with self.assertRaises(ValueError):
            c.receive_packet({**c.fixture("puncture"), "denominator_power": 1})

    def test_source_and_native_guards_are_strict(self):
        bad_fields = (("site", "perfectoid-etale"), ("coefficient", "solid-Fell"),
                      ("variance", "replication-pullback"), ("marking", "unmarked"),
                      ("localization", "full-product-Laurent"), ("ell", True),
                      ("ell", 4), ("degree_convention", "homological-unshifted"))
        for mode in ("cone", "puncture"):
            for key, value in bad_fields:
                with self.assertRaises(ValueError):
                    c.receive_packet({**c.fixture(mode), key: value})
            with self.assertRaises(ValueError):
                c.receive_packet({**c.fixture(mode), "automatic_descent": True})
        for key, value in (("probe_order", True), ("probe_copies", 1.0), ("support_bound", -1)):
            with self.assertRaises(ValueError):
                c.receive_packet({**c.fixture(), key: value})
        with self.assertRaises(ValueError):
            c.receive_packet({**c.fixture(), "ell": 5, "level": 4})

    def test_sparse_term_and_symbolic_guards(self):
        p = c.fixture("puncture")
        for value in (
                {"prefix": [], "tail_start": True, "tail_shift": 0},
                {"prefix": [], "tail_start": 0, "tail_shift": -33},
                {"prefix": [{"copy_index": 0, "terms": [[0, 1]]}], "tail_start": 0, "tail_shift": 0},
                {"prefix": [{"copy_index": 0, "terms": [[0, 1], [0, 1]]}], "tail_start": 1, "tail_shift": 0},
                {"prefix": [{"copy_index": 0, "terms": [[0, True]]}], "tail_start": 1, "tail_shift": 0}):
            with self.assertRaises(ValueError):
                c.receive_packet({**p, "laurent_tuple": value})

    def test_no_mutation_or_output_alias(self):
        for mode in ("cone", "puncture"):
            p = c.fixture(mode)
            frozen = deepcopy(p)
            a = c.receive_packet(p)
            self.assertEqual(p, frozen)
            a["input"]["ell"] = 5
            self.assertEqual(p, frozen)
            self.assertEqual(c.receive_packet(p)["input"], frozen)
        evidence = c.certificate()
        self.assertFalse(evidence["source_finiteness_applied_to_countable_skyscraper"])
        self.assertFalse(evidence["source_solid_tensor_category_identified"])


if __name__ == "__main__":
    unittest.main()
