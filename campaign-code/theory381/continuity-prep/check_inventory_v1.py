"""Exact compact continuity addressing and partition check; no research authority.

The official commitment checker remains root's opening/closure obligation.
This check validates the complete pinned input and every generated assignment.
"""
from pathlib import Path
from hashlib import sha256
import json
from read_inventory_v1 import Adapter, BUNDLE, HISTORICAL_INPUTS, EXPECTED_COUNTS
from read_successor_inventory_draft_v1 import LANES, canonical

ROOT = Path(__file__).resolve().parents[3]
a = Adapter()
inv, reader = a.inventory, a.reader
scope = reader.load(a.documents["opening_scope"])
base = reader.load(a.documents["predecessor_scope"])
overlay = reader.load(a.documents["proposed_opening_overlay"])
assert a.documents["opening_scope"] == overlay["shared_complete_question_scope"]
assert scope["questions"] == base["questions"]
assert overlay["scope_updates"]["campaign_index"] == 381
assert overlay["root_adoption_required"] and not overlay["mathematical_execution_claimed"]
raw = (ROOT / "discovery-frontier/commitments-v1.jsonl").read_bytes()
prefix = overlay["scope_updates"]["opening_prefix"]
assert sha256(raw[:prefix["bytes"]]).hexdigest() == prefix["sha256"]
assert len(raw[:prefix["bytes"]].splitlines()) == overlay["scope_updates"]["opening_event_count"]
assert all(inv["counts"][key] == value for key, value in EXPECTED_COUNTS.items())
view = reader.load(scope["operative_binding_view"])
operative = {tuple(pair) for pair in view["operative_pairs"]}
completed = {tuple(pair) for pair in view["completed_local_pairs"]}
assert not operative & completed
assert len(operative) == 2298 and len(completed) == 86
assert operative | completed == set(a.entries)
assert set(a.coverage_indices) == operative
for name in ("latest_complete_coverage", "latest_residual_decisions", "latest_residual_handoff"):
    assert a.documents[name]["path"].startswith("campaign-code/theory380/root/")
assert a.documents["latest_scoped_records"]["path"] == "atlas-deltas/theory380/reviewed-records-v1.json"
assert a.documents["local_debt_lifecycle"]["path"] == "campaign-code/theory380/root/local-debt-lifecycle-v1.json"
assert a.documents["latest_successor_test_portfolio"]["path"] == "campaign-code/theory380/root/successor-test-portfolio-v1.json"
assert a.documents["latest_residual_decisions"] == a.portfolio["current_residual_decisions"]
assert reader.load(a.documents["latest_scoped_records"])["records"] == reader.load(a.portfolio["current_admitted_records"])["records"]
residual_overlay_bindings = 0
clause_overlay_bindings = 0
direct_test_bindings = 0
parent_test_bindings = 0
context_count = 0
qualification_rows = 0
for pair, entry in a.entries.items():
    payload = a.binding_payload(*pair, all_contexts=True)
    original = payload["original_operative_row"]
    assert (original["commitment_id"], original["facet_id"]) == pair
    assert entry["operative_assignment_required"] == (pair in operative)
    assert entry["completed_local_input_only"] == (pair in completed)
    assert len(payload["complete_context_occurrences"]) == len(entry["context_indices"])
    context_count += len(payload["complete_context_occurrences"])
    current = payload["latest_theory380_receiver"]
    parent = a.literal_parents[pair[0]]
    assert payload["literal_historical_question"] == parent["question"]
    assert payload["literal_historical_completion_test"] == parent["completion_test"]
    assert payload["literal_historical_next_action"] == parent["next_action"]
    assert payload["next_substantive_pass_required"] == (pair in operative)
    if pair in operative:
        coverage = current["latest_coverage_row"]
        assert current["latest_root_current_residual"] == coverage["current_residual"]
        assert coverage == reader.resolve(current["latest_coverage_ref"], a.documents)
        assert current["latest_root_review_qualifications"] == coverage.get("review_qualifications", [])
        assert current["latest_root_supplemental_receiver_evidence"] == coverage.get("supplemental_receiver_evidence", [])
        qualification_rows += bool(coverage.get("review_qualifications"))
    residual_overlay_bindings += bool(current["latest_precise_residual_decisions"])
    clause_overlay_bindings += bool(current["completed_partial_clauses_as_inputs"])
    direct_test_bindings += bool(current["newest_direct_successor_tests"])
    parent_test_bindings += bool(current["newest_parent_successor_tests"])
    for row in current["latest_precise_residual_decisions"]:
        assert row["literal_decision"] == reader.resolve(row["full_decision_ref"], a.documents)
    for row in current["completed_partial_clauses_as_inputs"]:
        assert row["literal_completed_clause"] == reader.resolve(row["full_clause_ref"], a.documents)
assert context_count == 5307
owned, sources, parents, completed_indices, clauses = [], [], [], [], []
lane_counts = {}
for lane in LANES:
    assignment = a.assignment(lane)
    owned += assignment["owned_incidence_indices"]
    sources += assignment["owned_source_action_indices"]
    parents += assignment["primary_parent_ids"]
    completed_indices += assignment["completed_local_input_indices"]
    clauses += a.completed_scoped_clause_payload(lane)
    lane_counts[lane] = a.counts(lane)
assert len(set(owned)) == len(owned) == 2298
assert {(inv["incidences"][i]["commitment_id"], inv["incidences"][i]["facet_id"]) for i in owned} == operative
assert sorted(sources) == list(range(46))
assert len(set(parents)) == len(parents) == 63
assert set(parents) == set(scope["must_attempt_commitment_ids"]) == set(scope["carried_commitment_ids"])
assert len(set(completed_indices)) == len(completed_indices) == 86
assert len({row["record_id"] for row in clauses}) == len(clauses) == 25
record_catalog = reader.load(a.documents["latest_scoped_records"])
assert {row["record_id"] for row in clauses} == {row["id"] for row in record_catalog["records"]}
for action in a.actions:
    assert reader.resolve(action["full_action_ref"], a.documents) == action["literal_action"]
tests = a.successor_test_payload()
assert len(tests) == len({r["test_id"] for r in tests}) == 22
assert {r["test_id"] for lane in LANES for r in a.successor_test_payload(lane)} == {r["test_id"] for r in tests}
test_record_ids = set()
for payload in tests:
    test = payload["literal_test"]
    assert reader.resolve(payload["full_test_ref"], a.documents) == test
    assert payload["historical_inner_reference_documents"] == a.portfolio_documents
    assert payload["reference_namespaces_must_not_be_interchanged"]
    for ref in test["declared_parent_question_refs"]:
        assert reader.resolve(ref, a.portfolio_documents)["commitment_id"] in parents
    for binding in test["existing_bindings"]:
        pair = binding["commitment_id"], binding["facet_id"]
        assert pair in operative
        assert reader.resolve(binding["original_question_ref"], a.portfolio_documents)["commitment_id"] == pair[0]
        original = reader.resolve(binding["inherited_binding_ref"], a.portfolio_documents)
        assert (original["commitment_id"], original["facet_id"]) == pair
        historical = reader.resolve(binding["current_theory379_receiver_ref"], a.portfolio_documents)
        assert (historical["commitment_id"], historical["facet_id"]) == pair
        for ref in binding["all_context_refs"]:
            assert reader.resolve(ref, a.portfolio_documents)["facet_id"] == pair[1]
        assert test["id"] in {r["test_id"] for r in a.current_receiver_payload(*pair)["newest_direct_successor_tests"]}
    for ref in test["original_selected_clause_refs"]:
        assert a.evidence_payload(ref)["id"] in test["consumes_record_ids"]
    for proof in test["proof_and_review_pins"]:
        raw_proof = reader.path(proof["path"]).read_bytes()
        assert len(raw_proof) == proof["bytes"] and sha256(raw_proof).hexdigest() == proof["sha256"]
    test_record_ids.update(test["consumes_record_ids"])
assert test_record_ids == {row["record_id"] for row in clauses}
for row in a.historical_inputs["records"]:
    for proof in row["required_inputs"]:
        raw_proof = reader.path(proof["path"]).read_bytes()
        assert len(raw_proof) == proof["bytes"] and sha256(raw_proof).hexdigest() == proof["sha256"]
    for cid in row["commitment_ids"]:
        assert cid in parents
        assert a.parent_payload(cid)["consumed_historical_input_advisories"]
        assert all(a.binding_payload(*pair)["consumed_historical_input_advisories"]
                   for pair in a.entries if pair[0] == cid)
for ref in scope["accepted_discussion_supplements_for_theory378"]:
    supplement = reader.load(ref)
    assert set(supplement["cross_line_parent_ids"]) <= set(parents)
    assert all((r["commitment_id"], r["facet_id"]) in operative for r in supplement["existing_bindings"])
verified = reader.verify_loaded_documents()
result = dict(schema="Theory381OpeningContinuityEngineeringCheck-v1", status="PASS",
    shared_scope=a.documents["opening_scope"], opening_overlay=a.documents["proposed_opening_overlay"], bundle=BUNDLE,
    opening_event_count=overlay["scope_updates"]["opening_event_count"], opening_prefix=prefix,
    inherited_question_records_equal=True, counts=a.counts(), lane_counts=lane_counts,
    all_2384_original_bindings_and_5307_contexts_resolved=True,
    all_2298_current_root_coverage_rows_pinned=True,
    root_review_qualification_rows=qualification_rows,
    residual_overlay_binding_count=residual_overlay_bindings,
    completed_partial_clause_overlay_binding_count=clause_overlay_bindings,
    all_22_newest_root_successor_tests_resolved=True,
    successor_test_direct_binding_count=direct_test_bindings,
    successor_test_parent_context_binding_count=parent_test_bindings,
    successor_test_internal_reference_namespace_preserved=True,
    no_test_application_inferred_from_parent_context=True,
    each_binding_exposes_literal_question_completion_test_and_next_action=True,
    consumed_historical_inputs=HISTORICAL_INPUTS,
    previously_completed_projective_higher_cut_exposed_as_input=True,
    all_25_new_completed_clauses_assigned_once_and_reusable_at_applicable_bindings=True,
    all_86_completed_binding_inputs_assigned_once=True,
    source_actions_assigned_once=True, verified_loaded_documents=verified,
    official_opening_and_closure_checker_still_required=True,
    source_mirror_reads=0, new_attempts=0, new_mathematical_results=0,
    automatic_promotions=0, root_adoption_required=True)
path = Path(__file__).with_name("structural-checks-v1.json")
path.write_bytes(canonical(result) + b"\n")
clauses_path = Path(__file__).with_name("completed-scoped-clause-assignments-v1.json")
clauses_path.write_bytes(canonical(dict(schema="Theory381CompletedInputAssignments-v1", clauses=clauses,
    all_historical_clauses_preserved_in_lifecycle=a.documents["local_debt_lifecycle"],
    replay_required=False, automatic_promotions=0)) + b"\n")
print(json.dumps(dict(status="PASS", path=str(path.relative_to(ROOT)), lane_counts=lane_counts,
    residual_overlay_binding_count=residual_overlay_bindings,
    completed_partial_clause_overlay_binding_count=clause_overlay_bindings,
    successor_tests=len(tests), direct_test_bindings=direct_test_bindings), sort_keys=True))
