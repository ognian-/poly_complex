"""Exact addressing and conservation check; no mathematical promotion."""
from pathlib import Path
from hashlib import sha256
import json
import sys
from read_inventory_v1 import Adapter, BUNDLE, EXPECTED_COUNTS
from read_successor_inventory_draft_v1 import LANES, canonical

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / "apoly"))
import research_commitments as rc

a = Adapter()
inv, reader = a.inventory, a.reader
scope = reader.load(a.documents["opening_scope"])
base = reader.load(a.documents["predecessor_scope"])
assert scope["questions"] == base["questions"]
raw = (ROOT / rc.EVENTS).read_bytes()
events = [json.loads(line) for line in raw.splitlines()]
rc.validate_scope(events, scope, raw)
assert all(inv["counts"][key] == value for key, value in EXPECTED_COUNTS.items())
view = reader.load(scope["operative_binding_view"])
operative = {tuple(pair) for pair in view["operative_pairs"]}
completed = {tuple(pair) for pair in view["completed_local_pairs"]}
assert not operative & completed
assert len(operative) == 2298 and len(completed) == 86
assert operative | completed == set(a.entries)
assert set(a.coverage_indices) == operative
residual_overlay_bindings = 0
clause_overlay_bindings = 0
for pair, entry in a.entries.items():
    payload = a.binding_payload(*pair, all_contexts=True)
    original = payload["original_operative_row"]
    assert (original["commitment_id"], original["facet_id"]) == pair
    assert entry["operative_assignment_required"] == (pair in operative)
    assert entry["completed_local_input_only"] == (pair in completed)
    assert len(payload["complete_context_occurrences"]) == len(entry["context_indices"])
    current = payload["latest_theory378_receiver"]
    if pair in operative:
        assert current["latest_coverage_row"] == reader.resolve(current["latest_coverage_ref"], a.documents)
    residual_overlay_bindings += bool(current["latest_precise_residual_decisions"])
    clause_overlay_bindings += bool(current["completed_partial_clauses_as_inputs"])
    for row in current["latest_precise_residual_decisions"]:
        assert row["literal_decision"] == reader.resolve(row["full_decision_ref"], a.documents)
    for row in current["completed_partial_clauses_as_inputs"]:
        assert row["literal_completed_clause"] == reader.resolve(row["full_clause_ref"], a.documents)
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
assert len(set(completed_indices)) == len(completed_indices) == 86
assert len({row["record_id"] for row in clauses}) == len(clauses) == 30
record_catalog = reader.load(a.documents["latest_scoped_records"])
assert {row["record_id"] for row in clauses} == {row["id"] for row in record_catalog["records"]}
for action in a.actions:
    assert reader.resolve(action["full_action_ref"], a.documents) == action["literal_action"]
for ref in scope["accepted_discussion_supplements_for_theory378"]:
    supplement = reader.load(ref)
    assert set(supplement["cross_line_parent_ids"]) <= set(parents)
    assert all((r["commitment_id"], r["facet_id"]) in operative for r in supplement["existing_bindings"])
verified = reader.verify_loaded_documents()
result = dict(schema="Theory379OpeningContinuityEngineeringCheck-v1", status="PASS",
    scope=a.documents["opening_scope"], bundle=BUNDLE,
    opening_event_count=scope["opening_event_count"], opening_prefix=scope["opening_prefix"],
    inherited_question_records_equal=True, counts=a.counts(), lane_counts=lane_counts,
    all_2384_original_bindings_and_5307_contexts_resolved=True,
    all_2298_current_root_coverage_rows_pinned=True,
    residual_overlay_binding_count=residual_overlay_bindings,
    completed_partial_clause_overlay_binding_count=clause_overlay_bindings,
    all_30_new_completed_clauses_assigned_once_and_reusable_at_applicable_bindings=True,
    all_86_completed_binding_inputs_assigned_once=True,
    source_actions_assigned_once=True, verified_loaded_documents=verified,
    source_mirror_reads=0, new_attempts=0, new_mathematical_results=0,
    automatic_promotions=0, root_adoption_required=True)
path = Path(__file__).with_name("structural-checks-v1.json")
path.write_bytes(canonical(result) + b"\n")
print(json.dumps(dict(status="PASS", path=str(path.relative_to(ROOT)), lane_counts=lane_counts,
    residual_overlay_binding_count=residual_overlay_bindings,
    completed_partial_clause_overlay_binding_count=clause_overlay_bindings), sort_keys=True))
