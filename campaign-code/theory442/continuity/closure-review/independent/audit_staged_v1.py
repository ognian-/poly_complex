"""Independent exact-stage review; no campaign builder/gate/installer imports."""
import collections
import hashlib
import json
from pathlib import Path

from audit_inputs_v1 import BASE, HERE, ROOT, pin, pins, read

STAGE = BASE / "continuity/staged-v1"
PUBLICATION = STAGE / "staged-publication"


def verify_refs(document):
    def located_pins(value, location=()):
        if isinstance(value, dict):
            if "path" in value and "sha256" in value:
                yield location, value
            for key, child in value.items():
                yield from located_pins(child, location + (key,))
        elif isinstance(value, list):
            for index, child in enumerate(value):
                yield from located_pins(child, location + (index,))
    checked = []
    for location, ref in located_pins(document):
        locations = [Path(ref["path"]), PUBLICATION / ref["path"]]
        historical_alias = "aliases_before_activation" in location
        if historical_alias:
            assert ref["path"] in ["search-current.json", "search-manual.md"]
            historical = "theory441-search-current-v2.json" if ref["path"] == "search-current.json" else "theory441-search-manual-v2.md"
            locations.append(Path(historical))
        found = None
        for path in locations:
            if (ROOT / path).is_file():
                actual = pin(path)
                if all(actual[k] == ref[k] for k in ["sha256", "bytes"] if k in ref):
                    found = path
                    break
        assert found is not None, ref
        checked.append({"reference": ref["path"], "resolved_path": str(found), "historical_alias": historical_alias})
    return checked


def main():
    paths = [
        STAGE / "staging-manifest.json", BASE / "root/closure-plan-v1.json",
        BASE / "root/feedback-disposition-v2.json", BASE / "root/facet-handoff-v2.json",
        BASE / "continuity/feedback-successor-handoff-v2.json",
        BASE / "continuity/execution-scope-v2.json", BASE / "root/mathematical-adjudication-v1.json",
        BASE / "runtime-review/final-v2-runtime-review-v1.json",
        BASE / "runtime-review/final-runtime-manifest-v1.json",
        BASE / "runtime-review/configured-public-review-v1.json",
        BASE / "runtime-review/manifest-v1.json", BASE / "review/independent-review-v1.json",
        HERE.relative_to(ROOT) / "input-review-v1.json",
        STAGE / "successor-execution-scope.json", STAGE / "successor-conservation-scope.json",
        STAGE / "executed-detour-scope.json", STAGE / "closure-gate-receipt.json",
    ]
    docs = [read(p) for p in paths]
    stage, plan, feedback, facets, handoff, opening, admission, runtime = docs[:8]
    successor, conservation, executed, gate = docs[-4:]
    checked = [item for doc in docs for item in verify_refs(doc)]
    assert stage["status"] == "STAGED-CLOSURE-GATE-PASS"
    assert stage["installed_events"] == stage["registration_count"] == 0
    assert stage["actual_attempt_count"] == 3 and stage["change_count"] == 1
    assert plan["approved"] is True and plan["template_only"] is False
    assert plan["adjudicated_by"] == "root"
    assert stage["root_plan"] == pin(paths[1])
    assert all(type(d["automatic_promotions"]) is int and d["automatic_promotions"] == 0 for d in docs)
    active = set(opening["active_commitment_ids"])
    deferred = set(opening["deferred_commitment_ids"])
    assert len(active) == 3 and len(deferred) == 275 and not active & deferred
    baseline = read(stage["baseline_manifest"]["path"])
    proposed = read(PUBLICATION / stage["proposed_manifest"]["path"])
    assert proposed["segments"][:-1] == baseline["segments"]
    assert proposed["parent_manifest"] == stage["baseline_manifest"]
    rows = [json.loads(line) for line in (ROOT / STAGE / "events.jsonl").read_text().splitlines()]
    assert [row["sequence"] for row in rows] == [6079, 6080, 6081, 6082]
    assert [row["event"] for row in rows] == ["change", "attempt", "attempt", "attempt"]
    assert {r["commitment_id"] for r in rows[1:]} == active
    assert all(r["outcome"] == "partial" for r in rows[1:])
    original, statuses = {}, {}
    digest, byte_count, event_count = hashlib.sha256(), 0, 0
    for segment in proposed["segments"]:
        verify_refs(segment)
        p = ROOT / segment["path"]
        if not p.is_file():
            p = ROOT / PUBLICATION / segment["path"]
        data = p.read_bytes()
        assert len(data) == segment["bytes"]
        assert hashlib.sha256(data).hexdigest() == segment["sha256"]
        events = [json.loads(line) for line in data.splitlines()]
        assert len(events) == segment["events"]
        for event in events:
            event_count += 1
            assert event["sequence"] == event_count
            if event["event"] == "register":
                cid = event["commitment_id"]
                assert cid not in original
                original[cid] = event
                statuses[cid] = event["status"]
            elif event["event"] == "attempt":
                statuses[event["commitment_id"]] = event["outcome"]
            else:
                assert event["event"] == "change"
        digest.update(data)
        byte_count += len(data)
    assert len(original) == 492 and event_count == 6082
    assert dict(collections.Counter(statuses.values())) == {"partial": 278, "closed": 214}
    assert {cid for cid, status in statuses.items() if status != "closed"} == active | deferred
    for event in rows[1:]:
        cid = event["commitment_id"]
        assert event["question_addressed"] == original[cid]["question"]
        assert plan["attempts"][cid]["original_completion_test_reference"] == original[cid]["completion_test"]
        assert event["outcome"] == plan["attempts"][cid]["outcome"] == "partial"
        assert event["result"] == plan["attempts"][cid]["result"]
        assert event["revisit_triggers"] == [f["next_test"] for f in facets["facets"][cid]]
        assert event["atlas_disposition"]["full_parent_closed"] is False
    assert set(successor["active_commitment_ids"]) == active
    assert set(successor["deferred_commitment_ids"]) == deferred
    assert set(conservation["carried_commitment_ids"]) == active | deferred
    assert set(conservation["must_attempt_commitment_ids"]) == active | deferred
    assert successor["inherited_complete_scope"] == opening["inherited_complete_scope"]
    assert successor["return_condition"] == opening["return_condition"]
    assert successor["activated_from_deferred_watch_changes"] == opening["activated_from_deferred_watch_changes"]
    assert successor["continuation_gate_required"] is True
    assert successor["user_acceptance_recorded"] is False
    assert successor["full_frontier_execution_claimed"] is False
    assert successor["opening_event_count"] == conservation["opening_event_count"] == 6082
    assert successor["opening_prefix"] == conservation["opening_prefix"]
    assert successor["opening_prefix"]["sha256"] == digest.hexdigest()
    assert successor["opening_prefix"]["bytes"] == byte_count
    assert successor["opening_prefix"]["manifest"] == stage["proposed_manifest"]
    watches = successor["inherited_deferred_watch_changes"]
    assert set(watches) == deferred
    for cid in deferred:
        assert set(watches[cid]) == set(opening["inherited_deferred_watch_changes"][cid]) | {6079}
    assert {k: v for k, v in executed.items() if k != "closure"} == {k: v for k, v in opening.items() if k != "closure"}
    assert executed["closure"]["deferred_execution_credit"] == 0
    assert successor["feedback_question_handoff"] == pin(paths[4])
    assert handoff["questions"] == [q for q in feedback["questions"] if q["status"] != "addressed"]
    assert len(handoff["questions"]) == 8
    assert next(q for q in handoff["questions"] if q["question_id"] == "t442-feedback-k10")["status"] == "pending"
    assert gate["status"] == "PASS" and gate["full_frontier_executed"] is False
    assert runtime["status"] == "PASS"
    assert runtime["configuration"] == plan["final_configuration"] == pin("theory442-search-current-v2.json")
    assert runtime["manual"] == plan["final_manual"] == pin("theory442-search-manual-v2.md")
    assert plan["final_runtime_review"] == pin(paths[7])
    assert all(pin("search-current.json")[k] == runtime["configuration"][k] for k in ["bytes", "sha256"])
    assert all(pin("search-manual.md")[k] == runtime["manual"][k] for k in ["bytes", "sha256"])
    cfg1, cfg2 = read("theory442-search-current-v1.json"), read("theory442-search-current-v2.json")
    changed = sorted(k for k in set(cfg1) | set(cfg2) if cfg1.get(k) != cfg2.get(k))
    assert changed == sorted(runtime["changed_configuration_keys"]) and len(changed) == 10
    commands = runtime["actual_v2_commands"]
    assert len(commands) == 3
    assert all(c["exit_code"] == c["expected_exit"] == 0 and c["configuration_unchanged"] and c["manual_unchanged"] for c in commands)
    assert all(c["configuration"] == runtime["configuration"] and c["manual"] == runtime["manual"] for c in commands)
    assert admission["full_parents_closed"] == admission["new_native_ports"] == 0
    assert admission["novelty_certified"] is False
    result = {
        "schema": "Theory442IndependentStructuralClosureReview-v1",
        "status": "PASS-STRUCTURAL-READINESS-PREINSTALL", "automatic_promotions": 0,
        "reviewer": "/root/t442_continuity/closure_coverage_audit",
        "authority_boundary": "Independent structural readiness only. Root mathematical adjudication and package/runtime reviewer evidence are referenced, not reproduced as an independent mathematical proof. This receipt neither installs artifacts nor grants root authorization.",
        "input_pins": [pin(p) for p in paths] + [pin(Path(__file__).relative_to(ROOT)), pin(HERE.relative_to(ROOT) / "audit_inputs_v1.py"), pin("search-current.json"), pin("search-manual.md")],
        "nested_pin_occurrences_verified": len(checked),
        "historical_alias_pins_resolved_against_exact_immutable_441_versions": [item for item in checked if item["historical_alias"]],
        "baseline_events": 6078, "staged_sequences": [6079, 6080, 6081, 6082],
        "change_events": 1, "partial_attempts": 3, "new_registrations": 0,
        "parents": 492, "closed": 214, "pending": 278, "active": 3, "deferred": 275,
        "new_parent_closures": 0, "exact_parent_questions_and_completion_predicates_preserved": True,
        "complete_successor_watch_handoffs": 275, "deferred_execution_credit": 0,
        "facets_preserved": 19, "feedback_questions": 35, "addressed_feedback": 27,
        "unfinished_feedback_exact_handoff": 8, "general_tate_followup_pending": True,
        "known_sextic_formula_not_promoted_to_novelty": True,
        "final_logical_prefix": {"events": event_count, "bytes": byte_count, "sha256": digest.hexdigest()},
        "runtime_binding": {"configuration": runtime["configuration"], "manual": runtime["manual"],
                            "review": pin(paths[7]), "changed_documentation_review_keys": changed,
                            "actual_final_v2_command_receipts": 3, "v1_native_query_reused_with_unchanged_runtime_inputs": True,
                            "alias_activation": "Current configuration/manual aliases now equal exact reviewed final442v2 bytes. The runtime receipt's explicitly historical preactivation aliases remain preserved and match immutable441v2 bytes."},
        "findings": [],
        "limits": ["No mathematical proof, external peer review, novelty certification or native construction is supplied by this structural audit.",
                   "Actual package/runtime executions are supported by their independently pinned reviewer evidence; this structural audit verifies their bindings and scope rather than replaying them.",
                   "The complete staged successor and current runtime aliases are reviewed; commitment installation effects and later published successor copies require the coordinator's final checks.",
                   "Successor continuation still requires its explicit continuation gate; no successor campaign is opened."]}
    target = HERE / "structural-review-v1.json"
    assert not target.exists(), "Review is append-only: use a new version for a changed stage."
    target.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({"status": result["status"], "review": pin(target.relative_to(ROOT)),
                      "nested_pin_occurrences_verified": len(checked), "final_prefix": result["final_logical_prefix"]}, indent=2))


if __name__ == "__main__":
    main()
