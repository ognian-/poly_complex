"""Hostile applicability and real service routing for reviewed mechanisms."""
from copy import deepcopy
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from mechanism_discovery import append_guard_certificate
from theory357_mechanisms import ROOT, ReviewedMechanismService


def state():
    return {"id": "question", "question": "Does the observer yield a native filler?",
            "objects": {
                "b": {"sort": "CellBoundary", "category": "boundary",
                      "axes": {"coefficient": "Q"}},
                "o": {"sort": "LinearObserver", "category": "observer",
                      "axes": {"coefficient": "Q"}}},
            "relations": [["annihilated_by", "b", "o"]],
            "guards": {"native-domain": "unknown"}, "events": [],
            "branches": [], "budgets": {"manual": 2, "checker": 2}}


class ReviewedServiceTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / "cards.jsonl"
        self.source.write_text('{"mechanism_id":"one","paper_id":"paper"}\n'
                               '{"mechanism_id":"two","paper_id":"paper"}\n')
        sha = hashlib.sha256(self.source.read_bytes()).hexdigest()
        base = {"id": "one", "family": "first", "capability": "research-recipe",
                "roles": {"boundary": {"sorts": ["CellBoundary"], "category": "boundary"},
                          "observer": {"sorts": ["LinearObserver"], "category": "observer"}},
                "relations": [["annihilated_by", "boundary", "observer"]],
                "axis_equalities": [["boundary", "observer", "coefficient"]],
                "move": {"kind": "request-native-filler"},
                "required_guards": ["native-domain"],
                "source": {"path": "cards.jsonl", "sha256": sha, "line": 1,
                           "anchor": '"mechanism_id":"one"', "lineage": "test",
                           "paper_id": "paper"},
                "positive_instance": "compatible finite objects", "hostile_instance": "wrong coefficient",
                "cheapest_test": "check source and native domain separately", "preserves": ["boundary"],
                "forgets": [], "authority": "reviewed recipe only", "atlas_ids": [],
                "expansion": ["retain boundary", "request filler"], "reviewed_by": "test reviewer",
                "output_holes": [{"name": "native-filler", "sort": "NativeFiller", "category": "filler"}]}
        second = deepcopy(base)
        second.update(id="two", family="second")
        second["source"].update(line=2, anchor='"mechanism_id":"two"')
        self.contracts = [base, second]
        self.write_library()

    def write_library(self):
        (self.root / "library.json").write_text(json.dumps({
            "schema": "test actual TechniqueContract", "contracts": self.contracts,
            "automatic_promotions": 0}))

    def service(self):
        return ReviewedMechanismService(self.root, ["library.json"])

    def test_both_mechanisms_from_same_paper_are_retrieved_and_run(self):
        service = self.service()
        s = service.pin_question(state())
        original = deepcopy(s)
        recall = service.retrieve(s)
        self.assertEqual(set(recall["contract_ids"]), {"one", "two"})
        result = service.run(s, round_id="first")
        self.assertEqual({row["contract_id"] for row in result["portfolio"]}, {"one", "two"})
        self.assertEqual(s, original)
        for key in ("objects", "relations", "guards"):
            self.assertEqual(result["state"][key], original[key])
        self.assertEqual(result["automatic_promotions"], 0)
        self.assertTrue(all(row["guard_debt"] == ["native-domain"] for row in result["portfolio"]))
        self.assertEqual(result["portfolio"][0]["output_holes"][0]["name"], "native-filler")

    def test_missing_producer_is_abductive_question_only(self):
        for row in self.contracts:
            row["roles"]["producer"] = {"sorts": ["NativeFiller"], "category": "filler"}
            row["relations"].append(["produced_by", "boundary", "producer"])
        self.write_library()
        service = self.service()
        s = service.pin_question(state())
        self.assertEqual(service.run(s, round_id="strict")["portfolio"], [])
        result = service.run(s, round_id="abductive", allow_missing=True)
        self.assertEqual(len(result["portfolio"]), 2)
        for row in result["portfolio"]:
            self.assertEqual(row["missing_roles"], ("producer",))
            self.assertEqual(row["relation_holes"][0]["predicate"], "produced_by")
            self.assertIn("missing-relation", row["type_debt"])
        self.assertNotIn("producer", result["state"]["objects"])

    def test_known_coefficient_mismatch_rejects_without_analogy_cast(self):
        service = self.service()
        s = state()
        s["objects"]["o"]["axes"]["coefficient"] = "F2"
        result = service.run(service.pin_question(s), round_id="wrong-coefficient", allow_missing=True)
        self.assertEqual(result["portfolio"], [])
        self.assertTrue(any(row["reason"] == "hard-axis-mismatch"
                            for report in result["reports"] for row in report["rejections"]))

    def test_unknown_axis_remains_visible_debt(self):
        service = self.service()
        s = state()
        s["objects"]["o"]["axes"] = {}
        result = service.run(service.pin_question(s), round_id="unknown-coefficient")
        self.assertTrue(all(any(debt.startswith("unknown-axis:") for debt in row["type_debt"])
                            for row in result["portfolio"]))

    def test_certified_status_without_context_certificate_is_debt(self):
        service = self.service()
        s = state()
        s["guards"]["native-domain"] = "certified"
        s = service.pin_question(s)
        result = service.run(s, round_id="bare-certified")
        self.assertEqual(result["portfolio"][0]["guard_debt"], ["uncertified-context:native-domain"])
        certified = append_guard_certificate(s, guard="native-domain",
                                             bindings={"boundary": "b", "observer": "o"},
                                             evidence="receiver-local check", issuer="manual reviewer")
        result = service.run(certified, round_id="context-certified")
        self.assertEqual(result["portfolio"][0]["guard_debt"], [])

    def test_feedback_refutes_guard_and_preserves_frozen_round(self):
        service = self.service()
        first = service.run(service.pin_question(state()), round_id="first")
        original = deepcopy(first)
        event = {"id": "probe", "candidate_id": first["portfolio"][0]["id"],
                 "outcome": "source-mismatch", "evidence": "actual domain counterexample",
                 "guard_updates": {"native-domain": "refuted"}}
        follow = service.feedback(first, event, round_id="feedback")
        self.assertEqual(first, original)
        self.assertEqual(follow["portfolio"], [])
        self.assertEqual(len(follow["state"]["events"]), 1)
        self.assertEqual(follow["automatic_promotions"], 0)
        first["state"]["question"] = "rewritten"
        with self.assertRaisesRegex(ValueError, "frozen question"):
            service.feedback(first, event, round_id="tampered")

    def test_changed_source_or_library_bytes_rejected(self):
        service = self.service()
        s = service.pin_question(state())
        self.source.write_text(self.source.read_text() + "changed\n")
        with self.assertRaisesRegex(ValueError, "dependency changed"):
            service.run(s, round_id="source-drift")
        with self.assertRaisesRegex(ValueError, "source hash mismatch"):
            self.service()

    def test_neighbouring_anchor_cannot_satisfy_wrong_occurrence(self):
        self.contracts[0]["source"]["line"] = 2
        self.write_library()
        with self.assertRaisesRegex(ValueError, "pinned occurrence"):
            self.service()

    def test_no_silent_pin_overwrite_or_post_query_initialization(self):
        service = self.service()
        s = state()
        s["source_versions"] = {"cards.jsonl": "0" * 64}
        with self.assertRaisesRegex(ValueError, "cannot overwrite"):
            service.pin_question(s)
        first = service.run(service.pin_question(state()), round_id="first")
        with self.assertRaisesRegex(ValueError, "before proposals"):
            service.pin_question(first["state"])

    def test_custom_receipt_schema_and_automatic_promotion_rejected(self):
        self.contracts = [{"id": "custom", "input_roles": [], "construction_actions": []}]
        self.write_library()
        with self.assertRaises(ValueError):
            self.service()
        packet = json.loads((self.root / "library.json").read_text())
        packet["automatic_promotions"] = 1
        (self.root / "library.json").write_text(json.dumps(packet))
        with self.assertRaisesRegex(ValueError, "promotion forbidden"):
            self.service()


class CurrentPinnedLibraryTests(unittest.TestCase):
    def test_published_rows_are_consumed_by_actual_common_state_services(self):
        service = ReviewedMechanismService()
        self.assertEqual(service.audit["contracts"], 49)
        self.assertEqual(len([row for row in service.contracts if row["id"].startswith("T357.")]), 11)
        packet = json.loads((ROOT / "campaign-code/theory357/mechanisms/states-before-source-review.json").read_text())
        for number, raw in enumerate(packet["states"]):
            s = service.pin_question(raw)
            first = service.run(s, round_id="independent-test-" + str(number))
            self.assertTrue(first["portfolio"])
            self.assertTrue(all(row["contract_id"].startswith("T357.") for row in first["portfolio"]))
            self.assertTrue(all(row["guard_debt"] for row in first["portfolio"]))
            self.assertEqual(first["state"]["objects"], s["objects"])
            self.assertEqual(first["state"]["relations"], s["relations"])
            self.assertEqual(first["automatic_promotions"], 0)

    def test_frozen_probe_evidence_does_not_close_parent_or_create_native_map(self):
        packet = json.loads((ROOT / "campaign-code/theory357/mechanisms/feedback-rounds.json").read_text())
        self.assertEqual(len(packet["rounds"]), 8)
        for row in packet["rounds"]:
            result = row["feedback"]
            self.assertEqual(len(result["state"]["events"]), 1)
            self.assertEqual(result["state"].get("maps", {}), {})
            self.assertTrue(all(candidate["guard_debt"] for candidate in result["portfolio"]))
            self.assertEqual(result["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
