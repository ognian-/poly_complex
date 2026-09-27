"""Exact computational companions to the central-dual-number proof."""
from copy import deepcopy
from fractions import Fraction
import itertools
import json
from pathlib import Path
import unittest

try:
    from . import theory288_search as dual
    from . import theory287_search as base
except ImportError:
    import theory288_search as dual
    import theory287_search as base


ROOT = Path(__file__).resolve().parents[1]


def receiver():
    return {"presentation": "central-dual-number", "base_quiver": {
        "vertices": ["E", "Phi"], "arrows": [
            {"id": "n", "source": "E", "target": "E", "weight": 1},
            {"id": "c", "source": "E", "target": "Phi", "weight": 0},
            {"id": "v", "source": "Phi", "target": "E", "weight": 1}],
        "relations": []}, "epsilon_loops": [
            {"id": "epsE", "vertex": "E"}, {"id": "epsPhi", "vertex": "Phi"}]}


def term(source, target, arrows, c=1, d=1):
    return {"source": source, "target": target, "arrows": arrows, "coefficient": [c, d]}


def request(terms=None, cutoff=1, side="left"):
    return {"kind": "polynomial", "coefficient": "Q", "receiver": receiver(),
            "cutoff": cutoff, "degree_bound": cutoff, "side": side,
            "projectives": ["E", "Phi"], "observer": "regular",
            "terms": terms if terms is not None else [term("E", "E", ["epsE"])]}


def pathkey(p):
    return p["source"], p["target"], tuple(p["base_arrows"]), p["epsilon"]


def matrix(receipt):
    return {(i, j): Fraction(*c) for i, j, c in receipt["sparse_operator"]}


class DualPathTests(unittest.TestCase):
    def test_zero_cycle_keeps_two_nilpotent_layers(self):
        r = dual.check_dual_path_defect(request(cutoff=0))
        self.assertEqual(r["base_algebra_dimension"], 3)
        self.assertEqual(r["full_algebra_dimension"], 6)
        self.assertEqual(r["status"], "nonzero-witness")
        self.assertTrue(r["witness"]["input_is_idempotent"])
        self.assertEqual(r["witness"]["output_normal_path"]["epsilon"], 1)

    def test_nonmonomial_transport(self):
        p = request([term("E", "Phi", ["c", "epsPhi"]),
                     term("E", "Phi", ["epsE", "c"], -1)], 0)
        r = dual.check_dual_path_defect(p)
        self.assertEqual(r["normal_form_terms"], [])
        self.assertEqual(r["status"], "exact-zero-with-bound-and-coverage")

    def test_two_separated_epsilon_factors_vanish(self):
        r = dual.check_dual_path_defect(request([term("E", "Phi", ["epsE", "c", "epsPhi"])], 0))
        self.assertTrue(r["normal_form_zero"])
        self.assertEqual(r["sparse_operator"], [])

    def test_base_relation_reappears_after_transport(self):
        p = request([term("E", "E", ["c", "epsPhi", "v"])])
        before = dual.check_dual_path_defect(p)
        p["receiver"]["base_quiver"]["relations"] = [{"source": "E", "target": "E", "arrows": ["c", "v"]}]
        after = dual.check_dual_path_defect(p)
        self.assertEqual(before["status"], "nonzero-witness")
        self.assertTrue(after["normal_form_zero"])
        self.assertEqual(after["status"], "exact-zero-with-bound-and-coverage")
        self.assertNotEqual(before["receiver_sha256"], after["receiver_sha256"])

    def test_augmentation_is_not_faithful(self):
        p = request([term("E", "Phi", ["c", "epsPhi"])], 0)
        p["observer"] = "augmentation"
        r = dual.check_dual_path_defect(p)
        self.assertEqual(r["status"], "partial-receiver")
        self.assertFalse(r["normal_form_zero"])
        self.assertFalse(r["faithful_family"])
        self.assertEqual(r["sparse_operator"], [])
        self.assertEqual(r["dimension"], 3)

    def test_augmentation_can_still_detect_base_coefficients(self):
        p = request([term("E", "Phi", ["c"], 1, 3)], 0)
        p["observer"] = "augmentation"
        r = dual.check_dual_path_defect(p)
        self.assertEqual(r["status"], "nonzero-witness")
        self.assertEqual(r["witness"]["coefficient"], [1, 3])

    def test_omitted_source_projective_false_zero(self):
        p = request([term("Phi", "E", ["epsPhi", "v"])])
        p["receiver"]["base_quiver"]["relations"] = [{"source": "E", "target": "E", "arrows": ["c", "v"]}]
        p["projectives"] = ["E"]
        r = dual.check_dual_path_defect(p)
        self.assertEqual(r["status"], "partial-receiver")
        self.assertEqual(r["sparse_operator"], [])
        self.assertFalse(r["faithful_family"])
        self.assertTrue(r["regular_family_eligible"])
        p["projectives"] = ["Phi"]
        self.assertEqual(dual.check_dual_path_defect(p)["status"], "nonzero-witness")

    def test_right_coverage_uses_target(self):
        p = request([term("E", "Phi", ["c", "epsPhi"])], 0, "right")
        p["receiver"]["base_quiver"]["arrows"] = [p["receiver"]["base_quiver"]["arrows"][1]]
        p["projectives"] = ["E"]
        r = dual.check_dual_path_defect(p)
        self.assertEqual(r["status"], "partial-receiver")
        self.assertFalse(r["coverage_sufficient"])
        p["projectives"] = ["Phi"]
        self.assertEqual(dual.check_dual_path_defect(p)["status"], "nonzero-witness")

    def test_low_cutoff_does_not_erase_literal_bound(self):
        p = request([term("E", "E", ["n", "n", "epsE"])], 2)
        p["cutoff"] = 0
        r = dual.check_dual_path_defect(p)
        self.assertEqual(r["status"], "partial-receiver")
        self.assertFalse(r["normal_form_zero"])
        p["cutoff"] = 2
        self.assertEqual(dual.check_dual_path_defect(p)["status"], "nonzero-witness")

    def test_right_opposite_composition_and_same_order_rejection(self):
        p = request()
        del p["terms"]
        p.update(kind="right-law", side="right", order="opposite",
                 a={"source": "Phi", "target": "E", "arrows": ["v", "epsE"]},
                 b={"source": "E", "target": "Phi", "arrows": ["c"]})
        r = dual.check_dual_path_defect(p)
        self.assertEqual(r["status"], "exact-zero-with-bound-and-coverage")
        self.assertEqual(r["sparse_operator"], [])
        p["order"] = "same"
        r = dual.check_dual_path_defect(p)
        self.assertEqual(r["status"], "rejected-orientation")
        self.assertIsNotNone(r["witness"])

    def test_all_low_degree_products_associative(self):
        vertices, arrows, _, relations, _ = dual._receiver(receiver())
        raw, _ = base._basis(vertices, arrows, relations, 1)
        basis = [(*p, bit) for p in raw for bit in (0, 1)]
        mul = lambda a, b: dual._product(a, b, arrows, relations, 1)
        for a, b, c in itertools.product(basis, repeat=3):
            self.assertEqual(mul(mul(a, b), c), mul(a, mul(b, c)))

    def test_full_regular_columns_equal_independent_block_formula(self):
        # B action is [[L_D0,0],[L_D1,L_D0]], in a per-path interleaving.
        for side in ("left", "right"):
            p = request([term("E", "Phi", ["c"], 2, 3),
                         term("Phi", "E", ["epsPhi", "v"], -3, 5)], side=side)
            r = dual.check_dual_path_defect(p)
            lookup = {pathkey(x): i for i, x in enumerate(r["basis"])}
            expected = {}
            for bit, terms in [(0, [term("E", "Phi", ["c"], 2, 3)]),
                               (1, [term("Phi", "E", ["v"], -3, 5)])]:
                old = {k: deepcopy(p[k]) for k in ("kind", "coefficient", "cutoff", "degree_bound", "side", "projectives")}
                old.update(quiver=deepcopy(p["receiver"]["base_quiver"]), terms=terms)
                r0 = base.check_path_defect(old)
                for i, j, c in r0["sparse_operator"]:
                    a, b = r0["basis"][i], r0["basis"][j]
                    for input_bit in range(2 - bit):
                        ki = (a["source"], a["target"], tuple(a["arrows"]), input_bit + bit)
                        kj = (b["source"], b["target"], tuple(b["arrows"]), input_bit)
                        base._add(expected, (lookup[ki], lookup[kj]), Fraction(*c))
            self.assertEqual(matrix(r), expected)

    def test_degree_projection_intertwines_left_and_right(self):
        for side in ("left", "right"):
            p = request([term("E", "Phi", ["epsE", "c"]), term("E", "E", ["n"])], 1, side)
            low = dual.check_dual_path_defect(p)
            p["cutoff"] = 2
            high = dual.check_dual_path_defect(p)
            low_index = {pathkey(x): i for i, x in enumerate(low["basis"])}
            high_basis = [pathkey(x) for x in high["basis"]]
            restricted = {}
            for (i, j), c in matrix(high).items():
                if high_basis[i] in low_index:
                    self.assertIn(high_basis[j], low_index)
                    restricted[(low_index[high_basis[i]], low_index[high_basis[j]])] = c
            self.assertEqual(matrix(low), restricted)

    def test_distinct_vertex_idempotents_and_epsilon_loops(self):
        p = request([term("E", "E", ["epsE"]), term("Phi", "Phi", ["epsPhi"], -1)], 0)
        r = dual.check_dual_path_defect(p)
        self.assertEqual(len(r["normal_form_terms"]), 2)
        self.assertEqual(r["status"], "nonzero-witness")

    def test_global_epsilon_detects_nonsplit_self_extension(self):
        p = request([term("E", "E", ["epsE"]), term("Phi", "Phi", ["epsPhi"])])
        r = dual.check_dual_path_defect(p)
        lookup = {pathkey(x): i for i, x in enumerate(r["basis"])}
        expected = {}
        for key, j in lookup.items():
            if key[3] == 0:
                expected[(lookup[(*key[:3], 1)], j)] = Fraction(1)
        self.assertEqual(matrix(r), expected)
        self.assertEqual(len(expected), r["base_algebra_dimension"])
        self.assertEqual(base._compose(matrix(r), matrix(r))[0], {})
        # Image and kernel are the epsilon layer; quotient and submodule both
        # kill epsilon, but the middle module does not, forbidding a B-splitting.
        self.assertEqual({i for i, _ in expected}, {j for key, j in lookup.items() if key[3] == 1})

    def test_literal_bounds_checked_before_all_reductions(self):
        cases = [
            [term("E", "E", ["n"], 0)],
            [term("E", "E", ["n"]), term("E", "E", ["n"], -1)],
            [term("E", "E", ["epsE", "n", "epsE"])],
            [term("E", "E", ["c", "epsPhi", "v"])],
        ]
        for terms in cases:
            p = request(terms, 0)
            p["receiver"]["base_quiver"]["relations"] = [{"source": "E", "target": "E", "arrows": ["c", "v"]}]
            with self.assertRaisesRegex(ValueError, "degree bound"):
                dual.check_dual_path_defect(p)

    def test_strict_scalars_and_unregistered_fields(self):
        mutations = [("cutoff", True), ("degree_bound", 1.0), ("side", []),
                     ("observer", True), ("coefficient", "C"), ("projectives", ["E", "E"])]
        for key, value in mutations:
            p = request()
            p[key] = value
            with self.assertRaises(ValueError):
                dual.check_dual_path_defect(p)
        for pair in ([True, 1], [1, 0], [129, 1], [1, 33]):
            p = request()
            p["terms"][0]["coefficient"] = pair
            with self.assertRaises(ValueError):
                dual.check_dual_path_defect(p)
        p = request()
        p["source_claim"] = "Hodge realization"
        with self.assertRaises(ValueError):
            dual.check_dual_path_defect(p)

    def test_raw_endpoint_and_epsilon_location_validation(self):
        for bad in (term("E", "Phi", ["epsPhi", "c"]),
                    term("E", "E", ["c"]), term("E", "E", ["unknown"])):
            with self.assertRaises(ValueError):
                dual.check_dual_path_defect(request([bad]))

    def test_exact_presentation_and_loop_bijection(self):
        variants = []
        p = request(); p["receiver"]["presentation"] = "general-groebner"; variants.append(p)
        p = request(); p["receiver"]["relations"] = []; variants.append(p)
        p = request(); p["receiver"]["epsilon_loops"].pop(); variants.append(p)
        p = request(); p["receiver"]["epsilon_loops"][0]["id"] = "c"; variants.append(p)
        p = request(); p["receiver"]["epsilon_loops"][1]["vertex"] = "E"; variants.append(p)
        for p in variants:
            with self.assertRaises(ValueError):
                dual.check_dual_path_defect(p)

    def test_uncertified_base_zero_cycle_rejected_even_if_monomial_killed(self):
        p = request()
        p["receiver"]["base_quiver"]["arrows"].append({"id": "z", "source": "E", "target": "E", "weight": 0})
        p["receiver"]["base_quiver"]["relations"] = [{"source": "E", "target": "E", "arrows": ["z", "z"]}]
        with self.assertRaisesRegex(ValueError, "zero-weight directed cycle"):
            dual.check_dual_path_defect(p)

    def test_resource_cap_not_mathematical_obstruction(self):
        p = request([], 3)
        p["receiver"] = {"presentation": "central-dual-number", "base_quiver": {
            "vertices": ["V"], "arrows": [{"id": "a" + str(i), "source": "V", "target": "V", "weight": 1} for i in range(6)],
            "relations": []}, "epsilon_loops": [{"id": "epsV", "vertex": "V"}]}
        p["projectives"] = ["V"]
        with self.assertRaisesRegex(ValueError, "dual algebra basis dimension"):
            dual.check_dual_path_defect(p)

    def test_three_vertex_receiver_and_rational_cancellation(self):
        p = request([], 0)
        p["receiver"] = {"presentation": "central-dual-number", "base_quiver": {
            "vertices": ["X", "Y", "Z"], "arrows": [
                {"id": "a", "source": "X", "target": "Y", "weight": 0},
                {"id": "b", "source": "Y", "target": "Z", "weight": 0}],
            "relations": []}, "epsilon_loops": [{"id": "e" + v, "vertex": v} for v in ["X", "Y", "Z"]]}
        p["projectives"] = ["X", "Y", "Z"]
        p["terms"] = [term("X", "Z", ["a", "eY", "b"], 1, 3),
                      term("X", "Z", ["eX", "a", "b"], -2, 6)]
        r = dual.check_dual_path_defect(p)
        self.assertEqual(r["full_algebra_dimension"], 12)
        self.assertTrue(r["normal_form_zero"])

    def test_pure_and_deterministic(self):
        p = request()
        original = deepcopy(p)
        first, second = dual.check_dual_path_defect(p), dual.check_dual_path_defect(p)
        self.assertEqual(p, original)
        self.assertEqual(first, second)
        self.assertEqual(first["automatic_promotions"], 0)

    def test_frozen_workload_and_all_feedback_repairs(self):
        design = json.loads((ROOT / "theory288-search-design.json").read_text())
        result = dual.run_workload(design)
        self.assertEqual(result["checker_calls"], 58)
        self.assertEqual(len(result["arms"]), 5)
        for arm in result["arms"]:
            self.assertEqual(arm["checker_calls"], 11)
            self.assertEqual(arm["status_counts"]["rejected-input"], 2)
        for step in result["feedback"]:
            self.assertEqual(step["before"]["status"], "partial-receiver")
            self.assertEqual(step["after"]["status"], "nonzero-witness")
        guarded = result["arms"][0]["status_counts"]
        self.assertEqual(guarded, {"nonzero-witness": 5, "exact-zero-with-bound-and-coverage": 4, "rejected-input": 2})


if __name__ == "__main__":
    unittest.main()
