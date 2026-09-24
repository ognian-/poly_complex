"""Manufactured fixture tests; these are not mathematical campaign evidence."""
from copy import deepcopy
import json
from pathlib import Path
import tempfile
import unittest

from federated_atlas import sha_bytes
from mechanism_discovery import append_guard_certificate, digest
from theory257_interfaces import ReviewedInterfaces, json_pointer, read_source


class ReviewedInterfaceTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory(prefix="theory257-interfaces-")
        self.addCleanup(self.directory.cleanup)
        self.root = Path(self.directory.name)
        self.record_payload = {"id": "fixture-record", "kind": "evidence-ingestion",
                               "reflects": False, "claim": "fixture comparison receipt"}
        self.native_payload = {"n": 5, "factors": [2, 3], "valid": True}
        self.record_ref = self.write_json("records.jsonl", {
            "payload": self.record_payload}, record_id="fixture-record", json_pointer="/payload")
        self.native_ref = self.write_json("native.json", self.native_payload)
        self.source_text = "Manufactured fixture: compare two typed carriers after checking coefficient.\n"
        self.source_ref = self.write_text("proof.md", self.source_text)
        self.record = {
            "id": "fixture-record", "source_ref": self.record_ref,
            "payload_sha256": digest(self.record_payload), "relation_role": "evidence",
            "disposition": "source-scoped receipt, not a map",
            "operative_claim": "fixture comparison receipt for supplied carriers",
            "authority": "manufactured test fixture", "reviewed_by": "fixture test",
            "evidence": ["proof.md"], "relation_kinds": ["compares"],
        }
        self.contract = {
            "id": "fixture.compare.v1", "family": "fixture-comparison",
            "capability": "research-recipe", "roles": {
                "left": {"sorts": ["Carrier"], "category": "carrier"},
                "right": {"sorts": ["Carrier"], "category": "carrier"}},
            "relations": [["compares", "left", "right"]],
            "axis_equalities": [["left", "right", "coefficient"]],
            "move": {"kind": "inspect-actual-comparison-map"},
            "required_guards": ["same-receiver"],
            "source": {**self.source_ref, "anchor": "compare two typed carriers",
                       "lineage": "manufactured-fixtures"},
            "positive_instance": "manufactured same-coefficient objects",
            "hostile_instance": "manufactured coefficient mismatch",
            "cheapest_test": "check one actual map", "preserves": ["coefficient"],
            "forgets": [], "authority": "fixture recipe; not a theorem",
            "atlas_ids": ["fixture-record"], "expansion": ["inspect actual map"],
            "reviewed_by": "manufactured fixture test",
        }
        self.binding = {
            "id": "fixture-binding", "record_id": "fixture-record",
            "native_source": self.native_ref,
            "native_payload_sha256": digest(self.native_payload),
            "refined_sort": "FixtureCompletePacket", "category": "source-scoped-packet",
            "axes": {"coefficient": "Z", "receiver": "fixture-receiver"},
            "required_fields": {"/n": "integer", "/factors": "array", "/valid": "boolean"},
            "required_guards": ["schema-reviewed"], "dependency_bindings": {"basis": "left"},
            "reviewed_by": "manufactured fixture test", "evidence": ["proof.md"],
        }

    def write_text(self, name, text):
        raw = text.encode()
        (self.root / name).write_bytes(raw)
        return {"path": name, "sha256": sha_bytes(raw)}

    def write_json(self, name, payload, **address):
        ref = self.write_text(name, json.dumps(payload) + "\n")
        return {**ref, **address}

    def registry(self, *, records=None, contracts=None, bindings=None):
        return ReviewedInterfaces(self.root,
                                  [self.record] if records is None else records,
                                  [self.contract] if contracts is None else contracts,
                                  [self.binding] if bindings is None else bindings)

    def state(self, registry):
        return {
            "id": "fixture-question", "question": "Which actual comparison remains missing?",
            "objects": {
                "left": {"sort": "Carrier", "category": "carrier", "axes": {"coefficient": "Q"}},
                "right": {"sort": "Carrier", "category": "carrier", "axes": {"coefficient": "Q"}}},
            "relations": [["compares", "left", "right"]],
            "guards": {"same-receiver": "unknown", "schema-reviewed": "unknown"},
            "events": [], "branches": [], "budgets": {"checker_calls": 1},
            "source_versions": registry.source_versions(),
        }

    def certified_binding_state(self, registry):
        state = self.state(registry)
        state["guards"]["schema-reviewed"] = "certified"
        return append_guard_certificate(
            state, guard="schema-reviewed", bindings={"basis": "left"},
            evidence="manufactured fixture review", issuer="test",
            source_versions=registry.source_versions())

    def test_source_occurrence_hash_id_and_jsonl_line(self):
        ref = self.write_text("multi.jsonl", json.dumps({"id": "a"}) + "\n" +
                              json.dumps({"payload": {"id": "b"}}) + "\n")
        self.assertEqual(read_source(self.root, {**ref, "line": 2,
                                                "json_pointer": "/payload", "record_id": "b"}),
                         {"id": "b"})
        for extra in ({"line": 0}, {"line": True}, {"line": 3},
                      {"line": 2, "record_id": "a"}):
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                read_source(self.root, {**ref, **extra})
        with self.assertRaisesRegex(ValueError, "source hash mismatch"):
            read_source(self.root, {**ref, "sha256": "0" * 64})

    def test_pointer_escaping_and_hostile_indices(self):
        self.assertEqual(json_pointer({"a/b": {"~": [7]}}, "/a~1b/~0/0"), 7)
        for pointer in ("bad", "/x~2", "/items/00", "/items/-1", "/items/-", "/missing"):
            with self.subTest(pointer=pointer), self.assertRaises(ValueError):
                json_pointer({"items": [1]}, pointer)

    def test_record_is_searchable_but_never_an_operation(self):
        registry = self.registry(contracts=[])
        self.assertEqual(len(registry.search_records(record_ids=["fixture-record"])["hits"]), 1)
        self.assertEqual(len(registry.search_records(text="comparison receipt")["hits"]), 1)
        self.assertTrue(registry.search_records(text="987654321nullhash")["abstained"])
        self.assertTrue(registry.search_records()["abstained"])
        state = self.state(registry)
        before = deepcopy(state)
        result = registry.run(state, round_id="evidence-only")
        self.assertEqual(result["portfolio"], [])
        self.assertEqual(result["candidate_count"], 0)
        self.assertEqual(len(result["reports"][1]["partials"]), 1)
        self.assertFalse(result["reports"][1]["partials"][0]["executable"])
        self.assertEqual(state, before)
        self.assertEqual(result["state"]["objects"], before["objects"])
        self.assertEqual(result["state"]["relations"], before["relations"])

    def test_contract_uses_relations_and_types_not_shared_vocabulary(self):
        registry = self.registry()
        state = self.state(registry)
        first = registry.run(state, round_id="typed")
        self.assertEqual(len(first["portfolio"]), 1)
        self.assertEqual(first["portfolio"][0]["contract_id"], self.contract["id"])
        self.assertEqual(first["portfolio"][0]["guard_debt"], ["same-receiver"])
        self.assertEqual(first["automatic_promotions"], 0)
        unbound = deepcopy(state)
        unbound["relations"] = [["unrelated", "left", "right"]]
        unbound["question"] = self.contract["source"]["anchor"]
        self.assertEqual(registry.run(unbound, round_id="null")["portfolio"], [])
        wrong = deepcopy(state)
        wrong["objects"]["right"]["axes"]["coefficient"] = "F2"
        self.assertEqual(registry.run(wrong, round_id="wrong-coefficient")["portfolio"], [])
        wrong_sort = deepcopy(state)
        wrong_sort["objects"]["right"]["sort"] = "EvidenceReceipt"
        self.assertEqual(registry.run(wrong_sort, round_id="wrong-sort")["portfolio"], [])

    def test_recipe_provenance_does_not_require_identical_role_vocabulary(self):
        record = deepcopy(self.record)
        record["relation_kinds"] = ["historical-source-receipt"]
        registry = self.registry(records=[record])
        state = self.state(registry)
        result = registry.run(state, round_id="recipe-provenance")
        partials = result["reports"][1]["partials"]
        self.assertEqual(len(partials), 1)
        self.assertEqual(partials[0]["matched_recipe_sources"], [self.contract["id"]])
        self.assertFalse(partials[0]["executable"])
        self.assertFalse(partials[0]["semantic_entailment"])
        state["objects"]["right"]["sort"] = "WrongSort"
        rejected = registry.run(state, round_id="rejected-recipe")
        self.assertEqual(rejected["reports"][1]["partials"], [])

    def test_unknown_axes_stay_debt_and_holes_are_named_not_constructed(self):
        contract = deepcopy(self.contract)
        contract["roles"]["map"] = {"sorts": ["ActualMap"], "category": "map"}
        contract["output_holes"] = [{"name": "comparison-result", "sort": "ComparedObject",
                                     "category": "receiver-local-output"}]
        registry = self.registry(contracts=[contract])
        state = self.state(registry)
        state["objects"]["right"]["axes"].pop("coefficient")
        result = registry.run(state, round_id="missing-input", allow_missing=True)
        self.assertEqual(len(result["portfolio"]), 1)
        candidate = result["portfolio"][0]
        self.assertEqual(candidate["input_holes"], [{"name": "map", "sorts": ["ActualMap"],
                                                    "category": "map"}])
        self.assertTrue(any("unknown-axis" in debt for debt in candidate["type_debt"]))
        self.assertEqual(candidate["output_holes"], contract["output_holes"])
        self.assertEqual(candidate["operative_trigger"]["matched_state_relations"],
                         [["compares", "left", "right"]])
        self.assertEqual(result["state"]["objects"], state["objects"])

    def test_native_finite_checker_remains_a_local_result(self):
        contract = deepcopy(self.contract)
        contract["capability"] = "checked-instance"
        contract["checker"] = "finite-trace-first-moment"
        contract["required_guards"] = []
        for role in contract["roles"].values():
            role["sorts"] = ["FiniteTracePacket"]
            role["axes"] = {"coefficient": "Q"}
        registry = self.registry(contracts=[contract])
        state = self.state(registry)
        for name, value in (("left", 2), ("right", 3)):
            state["objects"][name]["sort"] = "FiniteTracePacket"
            state["objects"][name]["data"] = {"atoms": [["1/2", 0], ["1/2", value]]}
        result = registry.run(state, round_id="finite-check")
        self.assertTrue(result["portfolio"][0]["local_check"]["separated_by_first_moment"])
        self.assertEqual(result["portfolio"][0]["local_check"]["authority"],
                         "exact finite arithmetic on supplied atoms only")
        self.assertNotIn("maps", result["state"])
        unknown = deepcopy(state)
        unknown["objects"]["left"]["axes"] = {}
        self.assertEqual(registry.run(unknown, round_id="finite-unknown")["portfolio"], [])
        hostile = deepcopy(state)
        hostile["objects"]["left"]["data"]["atoms"][0][0] = "-1/2"
        self.assertEqual(registry.run(hostile, round_id="finite-negative")["portfolio"], [])

    def test_exact_binding_imports_data_not_map_and_preserves_original(self):
        registry = self.registry()
        state = self.certified_binding_state(registry)
        before = deepcopy(state)
        result = registry.bind_seed(state, "fixture-binding", "packet")
        self.assertEqual(result["objects"]["packet"]["data"], self.native_payload)
        self.assertEqual(result["objects"]["packet"]["sort"], "FixtureCompletePacket")
        self.assertEqual(len(result["seed_binding_receipts"]), 1)
        self.assertEqual(result["seed_binding_receipts"][0]["automatic_promotions"], 0)
        self.assertNotIn("maps", result)
        self.assertEqual(result["relations"], before["relations"])
        self.assertEqual(result["guards"], before["guards"])
        self.assertEqual(result["events"], [])
        self.assertEqual(state, before)

    def test_binding_requires_current_occurrence_and_source_guard_certificates(self):
        registry = self.registry()
        state = self.certified_binding_state(registry)
        for hostile in ("state-flag-only", "changed-object", "changed-map", "changed-relation",
                        "changed-pin", "unbound-dependency", "wrong-certificate-role"):
            changed = deepcopy(state)
            if hostile == "state-flag-only":
                changed["guard_certificates"] = []
            elif hostile == "changed-object":
                changed["objects"]["left"]["axes"]["coefficient"] = "F2"
            elif hostile == "changed-map":
                changed["maps"] = {"f": {"source": "left", "target": "right", "authority": "candidate"}}
            elif hostile == "changed-relation":
                changed["relations"].append(["new-fact", "left", "right"])
            elif hostile == "changed-pin":
                changed["source_versions"]["native.json"] = "0" * 64
            elif hostile == "unbound-dependency":
                changed["objects"].pop("left")
                changed["relations"] = []
            else:
                changed["guard_certificates"][0]["bindings"] = {"different-role": "left"}
            with self.subTest(hostile=hostile), self.assertRaises(ValueError):
                registry.bind_seed(changed, "fixture-binding", "packet")
        unrelated = deepcopy(state)
        unrelated["objects"]["unrelated"] = {"sort": "Unrelated", "category": "other"}
        self.assertIn("packet", registry.bind_seed(unrelated, "fixture-binding", "packet")["objects"])

    def test_binding_schema_payload_and_generic_sort_are_guarded(self):
        for hostile in ("payload", "schema", "boolean-as-integer", "generic", "unreviewed"):
            binding = deepcopy(self.binding)
            if hostile == "payload":
                binding["native_payload_sha256"] = "0" * 64
            elif hostile == "schema":
                binding["required_fields"]["/absent"] = "string"
            elif hostile == "boolean-as-integer":
                binding["required_fields"]["/valid"] = "integer"
            elif hostile == "generic":
                binding["refined_sort"] = "TypedPacket"
            else:
                binding["record_id"] = "not-reviewed"
            with self.subTest(hostile=hostile), self.assertRaises(ValueError):
                self.registry(bindings=[binding])

    def test_source_changes_reject_at_use_not_just_registration(self):
        registry = self.registry()
        state = self.certified_binding_state(registry)
        (self.root / "native.json").write_text('{"n": 7}\n')
        with self.assertRaisesRegex(ValueError, "source hash mismatch"):
            registry.bind_seed(state, "fixture-binding", "packet")
        with self.assertRaisesRegex(ValueError, "source hash mismatch"):
            registry.run(state, round_id="changed-source")

    def test_full_proposal_probe_feedback_preserves_history_and_rejects(self):
        registry = self.registry()
        state = self.state(registry)
        first = registry.run(state, round_id="before")
        frozen = deepcopy(first)
        event = {"id": "fixture-probe", "candidate_id": first["portfolio"][0]["id"],
                 "outcome": "exact-counterexample", "evidence": ["manufactured fixture witness"],
                 "guard_updates": {"same-receiver": "refuted"},
                 "scope": "manufactured counterexample only"}
        second = registry.feedback(first, event, round_id="after")
        self.assertEqual(first, frozen)
        self.assertEqual(second["state"]["events"], [event])
        self.assertEqual(second["state"]["guards"]["same-receiver"], "refuted")
        self.assertEqual(second["portfolio"], [])
        self.assertEqual(second["automatic_promotions"], 0)
        self.assertEqual(second["changed_fields"], ["guards"])
        self.assertEqual(second["skipped_services"], ["reviewed-record-provenance"])
        self.assertTrue(any(row["reason"] == "hard-guard-refuted"
                            for report in second["reports"] for row in report["rejections"]))
        bad_event = {**event, "candidate_id": "not-reviewed"}
        with self.assertRaisesRegex(ValueError, "reviewed first-round candidate"):
            registry.feedback(first, bad_event, round_id="unreviewed")

    def test_feedback_can_disclose_scoped_partial_without_theorem(self):
        registry = self.registry()
        first = registry.run(self.state(registry), round_id="before")
        event = {"id": "partial", "candidate_id": first["portfolio"][0]["id"],
                 "outcome": "missing-native-input", "evidence": ["fixture source inspection"],
                 "new_objects": {"partial": {"sort": "PartialCarrier", "category": "candidate",
                                               "authority": "candidate"}},
                 "new_relations": [["needs-map", "left", "partial"]]}
        second = registry.feedback(first, event, round_id="partial-after")
        self.assertEqual(second["state"]["objects"]["partial"]["authority"], "candidate")
        self.assertNotIn("maps", second["state"])
        self.assertEqual(second["state"]["events"][0]["outcome"], "missing-native-input")

    def test_registry_change_and_post_query_seed_binding_rejected(self):
        registry = self.registry()
        state = self.certified_binding_state(registry)
        first = registry.run(state, round_id="first")
        with self.assertRaisesRegex(ValueError, "initialization-only"):
            registry.bind_seed(first["state"], "fixture-binding", "packet")
        changed = deepcopy(self.contract)
        changed["move"]["kind"] = "different-reviewed-action"
        other = self.registry(contracts=[changed])
        with self.assertRaisesRegex(ValueError, "registry changed"):
            other.feedback(first, {}, round_id="new-registry")

    def test_mutated_registry_and_frozen_state_are_rejected(self):
        registry = self.registry()
        first = registry.run(self.state(registry), round_id="frozen")
        changed = deepcopy(first)
        changed["state"]["objects"]["left"]["axes"]["coefficient"] = "F2"
        with self.assertRaisesRegex(ValueError, "frozen question/proposal state changed"):
            registry.feedback(changed, {}, round_id="tampered")
        registry.records["fixture-record"]["operative_claim"] = "edited disposition"
        with self.assertRaisesRegex(ValueError, "registry mutated"):
            registry.run(self.state(registry), round_id="mutated")

    def test_source_anchor_id_and_duplicate_validation(self):
        wrong_anchor = deepcopy(self.contract)
        wrong_anchor["source"]["anchor"] = "absent operative argument"
        with self.assertRaisesRegex(ValueError, "source anchor absent"):
            self.registry(contracts=[wrong_anchor])
        wrong_record = deepcopy(self.record)
        wrong_record["source_ref"]["record_id"] = "not-the-record"
        with self.assertRaisesRegex(ValueError, "record ID mismatch"):
            self.registry(records=[wrong_record])
        with self.assertRaisesRegex(ValueError, "duplicate record"):
            self.registry(records=[self.record, self.record])
        no_hash = deepcopy(self.contract)
        no_hash["source"].pop("sha256")
        with self.assertRaisesRegex(ValueError, "missing"):
            self.registry(contracts=[no_hash])

    def test_root_escape_and_blind_key_are_rejected_before_open(self):
        for path in ("../outside.json", "/etc/passwd", "theory257-blind-key.json"):
            with self.subTest(path=path), self.assertRaises(ValueError):
                read_source(self.root, {"path": path, "sha256": "0" * 64})


if __name__ == "__main__":
    unittest.main()
