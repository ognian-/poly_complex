"""Independent sparse identities and hostile guards, not infinite proof by sampling."""
from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"apoly"))
import theory330_completion as c
import theory329_completion as old


def flat_rows(rows):
    return {(row["copy_index"], e): a for row in rows for e, a in row["terms"] if a}


def flat_w(layers):
    return {(i, j, e): a for i, rows in enumerate(layers)
            for (j, e), a in flat_rows(rows).items()}


def add_dict(left, right, ell, sign=1):
    return {key: value for key in set(left)|set(right)
            if (value := (left.get(key, 0)+sign*right.get(key, 0)) % ell)}


def shift_dict(value, n):
    return {(i+n, j, e): a for (i, j, e), a in value.items()}


class Theory330CompletionTests(unittest.TestCase):
    def test_split_monic_shift_and_n_iterate_on_actual_sparse_states(self):
        for ell in (2, 3, 5):
            for n in (0, 1, 3, 12):
                p = {**c.fixture("stationary"), "ell": ell, "iterations": n}
                result = c.receive_packet(p)
                before, after = result["normalized_state"], result["sigma_n_state"]
                principal = {(j, e): a for (j, e), a in flat_rows(before["e"]).items() if e < 0}
                expected = shift_dict(flat_w(before["layers"]), n)
                for i in range(n):
                    expected.update({(i, j, e): a for (j, e), a in principal.items()})
                self.assertEqual(flat_w(after["layers"]), expected)
                self.assertEqual(flat_rows(after["e"]), flat_rows(before["e"]))
                # Deleting the first n inserted layers recovers every initial coefficient.
                recovered = {(i-n, j, e): a for (i, j, e), a in flat_w(after["layers"]).items() if i >= n}
                self.assertEqual(recovered, flat_w(before["layers"]))
                self.assertFalse(result["native_trace_tower_replaced"])
                self.assertTrue(result["derived_limit"]["H1_nonzero"])
                self.assertFalse(result["finite_state_check_proves_countable_statement"])

    def test_stationary_stable_locus_and_image_conditions(self):
        positive = {"e": [{"copy_index": 2, "terms": [[0, 1], [3, 1]]}], "layers": []}
        r = c.receive_packet({**c.fixture(), "state": positive, "iterations": 7})
        self.assertTrue(r["entered_state_in_stable_intersection"])
        self.assertEqual(r["sigma_n_state"], positive)
        d = [{"copy_index": 1, "terms": [[-1, 1]]}]
        for state in ({"e": positive["e"], "layers": [d]},
                      {"e": d, "layers": []}):
            r = c.receive_packet({**c.fixture(), "state": state, "iterations": 2})
            self.assertFalse(r["entered_state_in_stable_intersection"])
            self.assertFalse(r["input_in_sigma_n_image"])
            image = c.receive_packet({**c.fixture(), "state": r["sigma_n_state"], "iterations": 2})
            self.assertTrue(image["input_in_sigma_n_image"])

    def test_roos_sign_and_telescope_independent_coefficients(self):
        for ell in (2, 3, 5):
            vectors = [[[{"copy_index": j % 3, "terms": [[-1-j, (i+j+1) % ell]]}]
                        for j in range(i+1)] for i in range(4)]
            r = c.receive_packet({**c.fixture("roos"), "ell": ell,
                                  "finite_roos_vectors": vectors})
            normalized = [flat_w(c._read_layers(v, ell)) for v in vectors]
            total = {}
            for n, actual in enumerate(r["finite_delta"]):
                expected = add_dict(normalized[n], shift_dict(normalized[n+1], 1)
                                    if n+1 < len(normalized) else {}, ell, -1)
                self.assertEqual(flat_w(actual), expected)
                total = add_dict(total, shift_dict(expected, n), ell)
            self.assertEqual(total, normalized[0])
            solutions = [flat_w(w) for w in r["finite_boundary_preimage"]]
            for n, v in enumerate(normalized):
                self.assertEqual(add_dict(solutions[n], shift_dict(solutions[n+1], 1)
                                         if n+1 < len(solutions) else {}, ell, -1), v)

    def test_periodic_class_is_not_a_finite_prefix_inference(self):
        d = [{"copy_index": 0, "terms": [[-1, 1]]}]
        for ell in (2, 3, 5):
            for prefix in ([], [d], [[], d, []]):
                r = c.receive_packet({**c.fixture("roos"), "ell": ell,
                    "product_sequence": {"prefix": prefix, "period": [d, []]}})
                self.assertFalse(r["periodic_class"]["class_zero"])
                self.assertTrue(r["periodic_class"]["nonzero_difference"])
                self.assertEqual(r["periodic_class"]["distinct_residue_classes_recur_forever"], [0, 1])
            r = c.receive_packet({**c.fixture("roos"), "ell": ell,
                "product_sequence": {"prefix": [[], d, []], "period": [d, d]}})
            self.assertTrue(r["periodic_class"]["class_zero"])
            correction = r["periodic_class"]["finite_D_sum_correction"]
            for i, value in enumerate(([], d, [])):
                self.assertEqual(add_dict(flat_rows(correction[i]), flat_rows(d), ell), flat_rows(value))

    def test_every_finite_alternating_truncation_is_a_boundary_but_tail_is_not(self):
        d = [{"copy_index": 0, "terms": [[-1, 1]]}]
        for n in (1, 2, 7, 16):
            vectors = [[d] if i % 2 == 0 else [] for i in range(n)]
            r = c.receive_packet({**c.fixture("roos"), "finite_roos_vectors": vectors})
            self.assertTrue(r["finite_boundary_identity"])
            self.assertFalse(r["periodic_class"]["class_zero"])
            self.assertFalse(r["finite_boundary_solutions_prove_infinite_H1_zero"])

    def test_polynomial_fracture_difference_sign_for_all_three_primes(self):
        for ell in (2, 3, 5):
            for start in (0, 2, 7):
                for shift in (-4, 0, 3):
                    prefix = [{"copy_index": j, "terms": [[-2, 1], [j+1, ell-1]]}
                              for j in range(start)]
                    value = {"prefix": prefix, "tail_start": start, "tail_shift": shift}
                    denominator = max(0, -(start+shift), 2 if start else 0)
                    r = c.receive_packet({**c.fixture("polynomial-fracture"), "ell": ell,
                        "laurent_tuple": value, "denominator_power": denominator})
                    mx = {row["copy_index"]: dict(row["terms"])
                          for row in r["difference_preimage"]["M_x_part"]}
                    self.assertTrue(all(e < 0 for terms in mx.values() for e in terms))
                    for j in range(80):
                        left = old.coordinate(r["difference_preimage"]["R_part"], j)
                        self.assertEqual(add_dict(left, mx.get(j, {}), ell, -1), old.coordinate(value, j))
                    self.assertTrue(r["original_polynomial_M_reconstructed"])
                    self.assertFalse(r["ordinary_to_solid_identification"])
                    self.assertFalse(r["geometric_puncture_used"])

    def test_nonzero_polynomial_kernel_and_S_not_A_receiver(self):
        p = c.fixture("polynomial-fracture")
        r = c.receive_packet(p)
        self.assertTrue(flat_rows(r["diagonal_polynomial_kernel"]))
        self.assertEqual(add_dict(flat_rows(r["diagonal_polynomial_kernel"]),
                                  flat_rows(r["diagonal_polynomial_kernel"]), 2, -1), {})
        self.assertFalse(r["polar_split_is_direct_sum"])
        for coefficient in ("F_ell[[x]]", "solid-F_ell[x]"):
            with self.assertRaises(ValueError):
                c.receive_packet({**p, "coefficient": coefficient})
        with self.assertRaises(ValueError):
            c.receive_packet({**p, "diagonal_polynomial": [{"copy_index": 0, "terms": [[-1, 1]]}]})

    def test_principal_part_split_is_not_S_linear(self):
        base = c.fixture("polynomial-fracture")
        f = {"prefix": [{"copy_index": 0, "terms": [[-1, 1]]}], "tail_start": 1, "tail_shift": 0}
        xf = {"prefix": [{"copy_index": 0, "terms": [[0, 1]]}], "tail_start": 1, "tail_shift": 1}
        a = c.receive_packet({**base, "laurent_tuple": f, "denominator_power": 1})
        b = c.receive_packet({**base, "laurent_tuple": xf, "denominator_power": 1})
        pa = flat_rows(a["sum_split"]["finite_principal_Ux_part"])
        pb = flat_rows(b["sum_split"]["finite_principal_Ux_part"])
        self.assertEqual(pa, {(0, -1): 1})
        self.assertEqual(pb, {})
        self.assertNotEqual({(j, e+1): v for (j, e), v in pa.items()}, pb)

    def test_literal_type_site_variance_and_resource_guards(self):
        for mode in ("stationary", "roos", "polynomial-fracture"):
            p = c.fixture(mode)
            for key, value in (("site", "perfectoid-etale"), ("support", "geometric-puncture"),
                               ("tensor_category", "solid"), ("ell", True), ("ell", 4),
                               ("variance", "inverse-trace"), ("degree_convention", "unshifted")):
                with self.assertRaises(ValueError):
                    c.receive_packet({**p, key: value})
            with self.assertRaises(ValueError):
                c.receive_packet({**p, "automatic_descent": True})
        for n in (True, -1, 33, 1.0):
            with self.assertRaises(ValueError):
                c.receive_packet({**c.fixture(), "iterations": n})
        for state in ({"e": [], "layers": [[{"copy_index": 0, "terms": [[0, 1]]}]]},
                      {"e": [{"copy_index": 0, "terms": [[-1, True]]}], "layers": []},
                      {"e": [{"copy_index": 0, "terms": [[0, 1], [0, 1]]}], "layers": []}):
            with self.assertRaises(ValueError):
                c.receive_packet({**c.fixture(), "state": state})
        with self.assertRaises(ValueError):
            c.receive_packet({**c.fixture("roos"), "product_sequence": {"prefix": [], "period": []}})
        with self.assertRaises(ValueError):
            c.receive_packet({**c.fixture("polynomial-fracture"), "denominator_power": 1})

    def test_no_input_mutation_no_output_alias_and_exact_receipt(self):
        for mode in ("stationary", "roos", "polynomial-fracture"):
            p, before = c.fixture(mode), deepcopy(c.fixture(mode))
            result = c.receive_packet(p)
            self.assertEqual(p, before)
            result["input"]["ell"] = 5
            self.assertEqual(p, before)
            self.assertEqual(c.receive_packet(p)["input"], before)
        cert = c.certificate()
        self.assertFalse(cert["source"]["theorem_A_Rlim_computed"])
        self.assertIn("reused", cert["reviewer_freshness"])
        self.assertEqual(cert["automatic_promotions"], 0)
        path = Path(__file__).resolve().parents[1]/"theory330-completion.json"
        self.assertEqual(json.loads(path.read_text()), cert)


if __name__ == "__main__":
    unittest.main(verbosity=2)
