"""Hostile controls for the bounded Theory253 feedback diagnostic."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from mechanism_discovery import validate_state
from theory253_search_followup import (
    ROOT, SOURCE, SOURCE_EXPECTED_SHA256, SOURCE_CONSTRUCTOR_EXPECTED_SHA256,
    PREPROBE, PREPROBE_EXPECTED_SHA256,
    elaborate_goals, finite_spectral_probe, run_followup, verify_source_calibration,
)
from federated_atlas import sha_file


class Theory253SearchFollowupTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_followup()

    def test_frozen_negative_preprobe_is_preserved_and_bounded(self):
        result = self.result
        self.assertEqual(len(result["no_path_receipts"]), 4)
        self.assertTrue(result["negative_preprobe_preserved"])
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertTrue(all(row["typed_paths_before_cap"] == 0
                            for row in result["no_path_receipts"]))
        self.assertTrue(all(row["search_bound"]["grammar_hops"] == 2
                            and row["reopen"] and row["class"] == "no-visible-producer"
                            for row in result["no_path_receipts"]))
        self.assertEqual(result["first_origin"],
                         "manual Q253-B receiver-local construction; no search credit")
        self.assertEqual(sha_file(ROOT / PREPROBE), PREPROBE_EXPECTED_SHA256)

    def test_real_probe_exposes_typed_partial_but_not_contour_map(self):
        result = self.result
        goal = result["first_goal"]
        self.assertEqual(goal["contract_id"], "spectral.finite-fox-sectorization.v1")
        self.assertEqual(goal["bindings"], {"measure": "theory218_A", "target": None})
        self.assertEqual(goal["missing_roles"], ["target"])
        self.assertEqual(goal["relation_goals"],
                         [["fox_candidate_for", "theory218_A", None]])
        self.assertEqual(goal["source"]["path"], "apoly/theory218_spectral.py")
        event = result["probe_event"]
        self.assertEqual(event["candidate_id"], goal["id"])
        self.assertEqual(event["outcome"], "exact-positive")
        self.assertEqual(event["new_objects"]["q253b_fox_sum"]["sort"],
                         "FiniteFoxSectorSum")
        sectors = event["new_objects"]["q253b_fox_sum"]["data"]["fox_sectors"]
        self.assertEqual([row["scale"] for row in sectors], ["2", "2", "3"])
        self.assertTrue(all("Log_0" in row["local_EML_term"] for row in sectors))
        self.assertEqual(result["exact_probe"]["folded_positive_atoms"]["2"],
                         {"weight": "2", "addresses": ["e1", "e2"]})
        self.assertEqual(result["exact_probe"]["moments"], ["3", "7", "17", "43"])
        self.assertEqual(result["exact_probe"]["gamma_pole_residues"],
                         ["3", "-7", "17/2", "-43/6"])
        self.assertEqual(event["guard_updates"][
            "spectral-degeneracy-implies-double-gamma-pole"], "refuted")
        self.assertEqual(event["hard_rejections"][0]["reason"],
                         "spectral-occurrence-multiplicity-is-not-gamma-pole-order")
        self.assertEqual(result["feedback"]["hard_guard_status"], "refuted")
        self.assertFalse(result["new_native_contour_map"])
        self.assertEqual(result["post_feedback_no_path"]["class"], "no-visible-producer")
        self.assertIn("ContourResiduePacket", result["post_feedback_no_path"]["conclusion"])
        self.assertEqual(result["feedback"]["changed_fields"],
                         ["guards", "objects", "relations", "source_versions"])
        self.assertEqual(result["feedback"]["skipped_services"], [])
        self.assertEqual(len(result["feedback"]["contract_cards"]), 1)
        self.assertTrue(all(debt.startswith("uncertified-context:")
                            for debt in result["feedback"]["contract_cards"][0]["guard_debt"]))

    def test_certificates_are_binding_and_dependency_scoped(self):
        checks = self.result["feedback"]["certificate_checks"]
        self.assertTrue(checks["unchanged_context_applies"])
        self.assertTrue(checks["changed_bound_object"])
        self.assertTrue(checks["changed_incident_map"])
        self.assertTrue(checks["changed_source_pin"])
        self.assertTrue(checks["changed_sector_constructor_pin"])
        self.assertTrue(checks["changed_incident_relation"])
        self.assertEqual(self.result["feedback"]["certified_recipe_card"]["guard_debt"], [])
        self.assertIn("proposal-only",
                      self.result["feedback"]["certified_recipe_card"]["authority"])

    def test_hard_axis_mismatch_remains_hard_with_a_separate_missing_role(self):
        contract = {
            "id": "test.mismatch-with-hole", "family": "test", "capability": "research-recipe",
            "roles": {"left": {"sorts": ["Left"]},
                      "right": {"sorts": ["Right"]},
                      "observer": {"sorts": ["MissingObserver"]}},
            "relations": [["compared", "left", "right"]],
            "axis_equalities": [["left", "right", "coefficient"]],
            "required_guards": [], "source": {"path": "test", "anchor": "test"},
            "cheapest_test": "check coefficient before seeking observer",
        }
        state = {
            "id": "hard-mismatch", "question": "Can this comparison be refined?",
            "objects": {
                "a": {"sort": "Left", "category": "carrier",
                      "axes": {"coefficient": "Q"}},
                "b": {"sort": "Right", "category": "carrier",
                      "axes": {"coefficient": "F2"}},
            },
            "relations": [["compared", "a", "b"]], "guards": {},
            "events": [], "branches": [], "budgets": {},
        }
        validate_state(state)
        bad = elaborate_goals(state, [contract])
        self.assertEqual(bad["candidates"], [])
        self.assertIn("hard-axis-mismatch", [x["reason"] for x in bad["rejections"]])
        fixed = deepcopy(state)
        fixed["objects"]["b"]["axes"]["coefficient"] = "Q"
        good = elaborate_goals(fixed, [contract])
        self.assertEqual(good["candidates"][0]["missing_roles"], ["observer"])
        self.assertEqual(good["candidates"][0]["bindings"]["right"], "b")
        self.assertEqual(good["candidates"][0]["authority"],
                         "source-reviewed relational goal; proposal-only")
        guarded = deepcopy(fixed)
        guarded["guards"] = {"multiplicity-conflation": "refuted"}
        refuted_contract = {**contract,
                            "required_guards": ["multiplicity-conflation"]}
        rejected = elaborate_goals(guarded, [refuted_contract])
        self.assertEqual(rejected["candidates"], [])
        self.assertIn("hard-guard-refuted",
                      [row["reason"] for row in rejected["rejections"]])

    def test_source_tampering_fails_exact_probe(self):
        source = json.loads((ROOT / SOURCE).read_text())
        source["packets"][0]["atoms"][1]["weight"] = "2/3"
        with self.assertRaisesRegex(ValueError, "independent arithmetic disagree"):
            finite_spectral_probe(source)
        source = json.loads((ROOT / SOURCE).read_text())
        source["packets"][0]["fox_sectors"].pop()
        with self.assertRaisesRegex(ValueError, "dropped an atom"):
            finite_spectral_probe(source)
        pristine = json.loads((ROOT / SOURCE).read_text())
        with self.assertRaisesRegex(ValueError, "pin changed"):
            verify_source_calibration(pristine, "0" * 64,
                                      SOURCE_CONSTRUCTOR_EXPECTED_SHA256)
        with self.assertRaisesRegex(ValueError, "pin changed"):
            verify_source_calibration(pristine, SOURCE_EXPECTED_SHA256,
                                      "0" * 64)
        tampered = deepcopy(pristine)
        tampered["packets"][0]["atoms"][1]["weight"] = "2/3"
        with self.assertRaisesRegex(ValueError, "seal invalid"):
            verify_source_calibration(tampered, SOURCE_EXPECTED_SHA256,
                                      SOURCE_CONSTRUCTOR_EXPECTED_SHA256)

    def test_binding_cap_counts_unexamined_bindings(self):
        state = {
            "id": "three-bindings", "question": "Which missing output?",
            "objects": {f"a{i}": {"sort": "A", "category": "source-scoped-intermediate",
                                  "axes": {"coefficient": "Q"}} for i in range(3)},
            "relations": [], "guards": {}, "events": [], "branches": [], "budgets": {},
        }
        contract = {
            "id": "test.cap", "family": "test", "roles": {
                "source": {"sorts": ["A"]}, "target": {"sorts": ["Missing"]}},
            "relations": [["candidate_for", "source", "target"]],
            "axis_equalities": [], "required_guards": [],
            "source": {"path": "test", "anchor": "test"},
            "cheapest_test": "check a typed target",
        }
        result = elaborate_goals(state, [contract], binding_cap=1, card_cap=4)
        self.assertEqual(result["spent"]["binding_trials"], 1)
        self.assertEqual(result["visibility"]["losses"]["binding_cap"], 2)

    def test_ablations_report_actual_spend_without_discovery_credit(self):
        arms = self.result["ablations"]
        self.assertEqual(arms["equal_checker_request_cap"], 1)
        self.assertEqual(arms["frozen_metadata_preprobe"]["checker_calls"], 0)
        self.assertEqual(arms["contract_only_after_source_intake"]["checker_calls"], 0)
        self.assertEqual(arms["relational_goal_after_source_intake"]["checker_calls"], 0)
        self.assertEqual(arms["one_exact_feedback"]["checker_calls"], 1)
        self.assertIsNone(arms["one_exact_feedback"]["manual_seconds"])
        self.assertIsNone(arms["one_exact_feedback"]["source_read_seconds"])
        self.assertEqual(arms["separately_reported_manual_probe"]["manual_seconds_approx"], 45)
        self.assertIn("not discovery-rate evidence", arms["comparison_caveat"])


if __name__ == "__main__":
    unittest.main()
