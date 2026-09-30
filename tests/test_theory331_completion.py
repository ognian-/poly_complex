from copy import deepcopy
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"apoly"))
import theory331_completion as c


MODES = ("fracture-sections", "stationary-sections", "selection-obstruction",
         "topology-hostiles", "finite-free-sections")


def polynomial_add(a, b, ell, sign=1):
    return {e: value for e in set(a)|set(b)
            if (value := (a.get(e, 0)+sign*b.get(e, 0)) % ell)}


class ContinuousCompletionTests(unittest.TestCase):
    def test_declared_sections_signed_fracture_at_three_primes(self):
        for ell in (2, 3, 5):
            result = c.receive_packet({**c.fixture(), "ell": ell})
            for row in result["signed_coordinate_checks"]:
                self.assertEqual(polynomial_add(dict(row["R_part"]), dict(row["M_x_part"]), ell, -1),
                                 dict(row["input"]))
                self.assertTrue(all(e >= 0 for e, _ in row["R_part"]))
                self.assertTrue(all(e < 0 for e, _ in row["M_x_part"]))
            self.assertIsNone(result["uniform_denominator_power"])
            self.assertTrue(result["principal_part_lift_continuous"])
            self.assertFalse(result["principal_part_lift_S_linear"])
            self.assertEqual(result["H1_homotopy_fibre"], 0)

    def test_all_coordinate_eventual_equality_not_sampled_continuity(self):
        for slope in (-2, 0, 3):
            p = c.fixture()
            p["section"]["tail"]["exponent_slope"] = slope
            p["section"]["tail"]["index_offset"] = 3
            section = c.read_section(p["section"], 2)
            for j in (0, 1, 7, 31, 101):
                threshold = max(1, j-3+1, 0)
                for n in (threshold, threshold+1, threshold+97):
                    self.assertEqual(c.section_coordinate(section, n, j, 2),
                                     c.section_coordinate(section, "infinity", j, 2))
            # The finite prefix is retained, not silently replaced by the limiting tail.
            self.assertEqual(c.section_coordinate(section, 0, 0, 2), {})
            self.assertEqual(c.section_coordinate(section, "infinity", 0, 2), {0: 1})

    def test_uniform_denominator_requires_whole_symbolic_tail(self):
        p = c.fixture()
        self.assertRaises(ValueError, c.receive_packet, {**p, "requested_uniform_denominator": 32})
        p["section"]["tail"]["exponent_slope"] = 0
        p["section"]["tail"]["exponent_shift"] = -3
        r = c.receive_packet({**p, "requested_uniform_denominator": 3})
        self.assertEqual(r["uniform_denominator_power"], 3)
        self.assertFalse(r["moving_tail_uniform_valuation_null"])
        self.assertRaises(ValueError, c.receive_packet, {**p, "requested_uniform_denominator": 2})
        p["section"]["tail"]["exponent_slope"] = 2
        p["section"]["tail"]["exponent_shift"] = 0
        r = c.receive_packet({**p, "requested_uniform_denominator": 0})
        self.assertTrue(r["moving_tail_uniform_valuation_null"])

    def test_moving_outer_support_and_stationary_section_identity(self):
        p = c.fixture("stationary-sections")
        r = c.receive_packet(p)
        section = r["normalized_section"]
        self.assertEqual(c.state_at(section, "infinity", 2), {"e": [], "layers": []})
        for n in (0, 7, 47):
            state = c.state_at(section, n, 2)
            nonzero = [i for i, value in enumerate(state["layers"]) if value]
            self.assertEqual(nonzero, [n])
            self.assertEqual(state["layers"][n], section["tail"]["D_vector"])
        for row in r["pointwise_shift_checks"]:
            before, after = row["state"], row["sigma_n_state"]
            self.assertEqual(after["e"], before["e"])
            self.assertEqual(after["layers"][3:], before["layers"])
        self.assertFalse(r["W_T_equals_X_direct_sum"])
        self.assertEqual(r["H1_Rlim"], "X^omega/(W_T+Delta(X))")

    def test_continuous_D_division_uses_actual_negative_principal_parts(self):
        for ell in (2, 3, 5):
            for power in (1, 3, 8):
                p = {**c.fixture("stationary-sections"), "ell": ell, "division_power": power}
                p["state_section"]["tail"]["D_vector"] = [
                    {"copy_index": 2, "terms": [[-5, ell-1], [-1, 1]]}]
                r = c.receive_packet(p)
                d = r["normalized_section"]["tail"]["D_vector"]
                for before, divided in zip(d, r["x_power_D_preimage"]):
                    self.assertEqual({e+power: a for e, a in divided["terms"]}, dict(before["terms"]))
                self.assertTrue(r["C_T_I_injective_as_ordinary_A_module"])

    def test_section_selection_obstruction_exact_prefix_and_nonzero_witness(self):
        for ell in (2, 3, 5):
            for offset in (0, 2, 8):
                p = {**c.fixture("selection-obstruction"), "ell": ell, "threshold_offset": offset}
                r = c.receive_packet(p)
                d = r["entered_D_vector"]
                for row in r["exact_prefix_values"]:
                    t, n = row["parameter"], row["tower_level"]
                    self.assertEqual(row["p_n_value"], d if type(t) is int and t <= n+offset else [])
                self.assertTrue(r["every_parameter_H1_class_zero"])
                self.assertTrue(r["section_H1_class_nonzero"])
                self.assertFalse(r["forced_diagonal_continuous"])
                w = r["neighborhood_witness"]
                self.assertGreater(w["finite_parameter"], w["tail_neighborhood_cutoff"])
                self.assertNotEqual(w["finite_value"], w["infinity_value"])

    def test_topology_hostiles_have_arbitrary_entered_bounds(self):
        for cutoff, denominator, precision in ((0, 0, 1), (11, 7, 9), (32, 32, 32)):
            r = c.receive_packet({**c.fixture("topology-hostiles"), "cutoff": cutoff,
                                  "claimed_denominator": denominator, "precision": precision})
            d = r["pointwise_not_uniform_denominator"]
            self.assertLess(d["witness_exponent"], -denominator)
            n = r["pointwise_not_uniform_null"]
            self.assertGreater(n["witness_coordinate"], cutoff)
            self.assertLess(n["witness_valuation"], precision)
            self.assertFalse(r["discrete_principal_lift_failure"]["principal_M_x_discrete_continuous"])
            self.assertFalse(r["discrete_principal_lift_failure"]["continuous_fracture_surjective_with_M_x_discrete"])
            self.assertFalse(r["noncompact_extension_failure"]["limit_in_R"])

    def test_finite_free_exact_adic_decay_and_compatible_reductions(self):
        for slope, shift in ((1, 0), (2, 1), (4, 8)):
            p = {**c.fixture("finite-free-sections"), "decay_slope": slope, "decay_shift": shift}
            r = c.receive_packet(p)
            for stage in r["finite_reductions"]:
                N, cutoff = stage["order"], stage["tail_zero_from_parameter"]
                self.assertGreaterEqual(slope*cutoff+shift, N)
                if cutoff:
                    self.assertLess(slope*(cutoff-1)+shift, N)
                for row in stage["values"]:
                    n = row["parameter"]
                    expected = [[slope*n+shift, 1]] if type(n) is int and slope*n+shift < N else []
                    self.assertEqual(row["terms_mod_x_N"], expected)
            stages = r["finite_reductions"]
            for small, large in zip(stages, stages[1:]):
                for a, b in zip(small["values"], large["values"]):
                    self.assertEqual(a["terms_mod_x_N"], [term for term in b["terms_mod_x_N"] if term[0] < small["order"]])
            self.assertTrue(r["tensor_map_injective"])
            self.assertFalse(r["tensor_map_surjective"])
            self.assertEqual(r["H1_derived_x_completion"], 0)

    def test_fixed_receiver_guards_and_literal_resources(self):
        for mode in MODES:
            p = c.fixture(mode)
            for key, value in (("parameter", "N-discrete"), ("site", "perfectoid-etale"),
                               ("support", "geometric-puncture"), ("tensor_category", "solid"),
                               ("ell", True), ("ell", 4), ("topology", "uniform-adic")):
                self.assertRaises(ValueError, c.receive_packet, {**p, key: value})
            self.assertRaises(ValueError, c.receive_packet, {**p, "promote": True})
        for n in (True, -1, 33, 1.0):
            self.assertRaises(ValueError, c.receive_packet,
                              {**c.fixture("selection-obstruction"), "neighborhood_cutoff": n})
        for d in ([], [{"copy_index": 0, "terms": [[0, 1]]}],
                  [{"copy_index": 0, "terms": [[-1, True]]}]):
            self.assertRaises(ValueError, c.receive_packet,
                              {**c.fixture("selection-obstruction"), "D_vector": d})
        self.assertRaises(ValueError, c.fracture_analysis, c.fixture("stationary-sections"))

    def test_symbolic_section_schema_hostiles(self):
        p = c.fixture()
        for key, value in (("exponent_slope", True), ("coefficient", 0),
                           ("index_offset", 9), ("exponent_shift", 17)):
            q = deepcopy(p)
            q["section"]["tail"][key] = value
            self.assertRaises(ValueError, c.receive_packet, q)
        q = deepcopy(p)
        q["section"]["limit"]["value"]["tail_shift"] = -1
        self.assertRaises(ValueError, c.receive_packet, q)
        self.assertRaises(ValueError, c.receive_packet, {**p, "probe_parameters": [True]})
        self.assertRaises(ValueError, c.receive_packet, {**p, "probe_coordinates": [0, 0]})
        self.assertRaises(ValueError, c.receive_packet, {**c.fixture("finite-free-sections"), "decay_slope": 0})

    def test_no_mutation_no_output_alias_and_json_roundtrip(self):
        for mode in MODES:
            p = c.fixture(mode)
            before = deepcopy(p)
            out = c.receive_packet(p)
            self.assertEqual(p, before)
            out["input"]["ell"] = 5
            self.assertEqual(p, before)
            self.assertEqual(c.receive_packet(p)["input"], before)
        cert = c.certificate()
        self.assertEqual(json.loads(json.dumps(cert)), cert)
        path = Path(__file__).resolve().parents[1]/"theory331-completion.json"
        self.assertEqual(json.loads(path.read_text()), cert)
        self.assertEqual(cert["automatic_promotions"], 0)
        self.assertFalse(cert["source_contrast"]["ordinary_to_solid_or_perfectoid_adapter"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
