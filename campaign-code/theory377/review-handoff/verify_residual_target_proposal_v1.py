"""Engineering conservation checks for the advisory residual map; no admission."""
from pathlib import Path
import hashlib
import json
import runpy

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
proposal = OUT/'residual-target-proposal-v1.json'
data = json.loads(proposal.read_text())
adapter = runpy.run_path(str(ROOT/'campaign-code/theory377/continuity-prep/read_inventory_v1.py'))['Adapter'](ROOT)


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


records = {}
for source in data['provenance']['input_candidates']:
    path = ROOT/source['path']
    assert pin(path) == source, f'Changed candidate input: {path}'
    records.update({r['id']:r for r in json.loads(path.read_text())['records']})
assert set(records) == set(data['residual_targets']) and len(records) == 20
operative = {key for key,r in adapter.entries.items() if r['operative_assignment_required']}
incoming = {(r['commitment_id'],r['facet_id']) for r in data['all_original_operative_bindings']}
assert incoming == operative and len(incoming) == 2339
assert set(data['complete_successor_parent_ids']) == set(adapter.parents) and len(adapter.parents) == 63
assert len({f for p,f in operative}) == 574
used = set()
for rid, target in data['residual_targets'].items():
    record = records[rid]
    assert target['literal_candidate_remaining_operand'] == record['remaining_operand']
    bindings = {(b['commitment_id'],b['facet_id']) for b in target['existing_bindings']}
    parent_guards = {g['commitment_id'] for g in target['parent_question_guards']}
    assert set(record['parents']) <= {p for p,f in bindings} | parent_guards
    assert parent_guards <= set(adapter.parents)
    assert bindings <= operative
    for clause in target['remaining_operands']:
        cb = {(b['commitment_id'],b['facet_id']) for b in clause['existing_bindings']}
        assert cb and cb <= bindings
        assert clause['remaining_operand'] and clause['next_action']
    cross = {(b['commitment_id'],b['facet_id']) for b in target['cross_line_guard_bindings']}
    assert cross <= operative
    used |= bindings | cross
    assert target['completed_subtests'] and target['next_action']
    assert not target['new_pending_records']
    assert not target['full_parent_closed'] and not target['whole_facet_closure_inferred']
    assert target['automatic_promotions'] == 0
assert used == {(r['commitment_id'],r['facet_id']) for r in data['binding_provenance_index']}
geometry = ROOT/'campaign-code/theory377/review-geometry/lifecycle-v1.json'
retired = {r['facet_id'] for r in json.loads(geometry.read_text())['whole_local_closures']}
assert not {f for p,f in used} & retired, 'Residual routed to a proposed retired facet'
receipt = dict(schema='Theory377ResidualTargetConservation-v1', status='pass',
    proposal=pin(proposal), geometry_lifecycle_advisory=pin(geometry),
    candidate_records=20, candidate_parent_coverage='complete',
    all_remaining_clauses_bound_to_existing_operative_incidences=True,
    original_parent_count=63, original_operative_facets=574, original_operative_bindings=2339,
    unique_existing_bindings=len(used), existing_parent_question_guards=2,
    new_pending_records=0, automatic_companion_records=0,
    remaining_bindings_conflicting_with_proposed_geometry_retirement=0,
    verified_loaded_documents=adapter.verify(),
    full_original_records_and_guards_preserved_by_pinned_document_references=True,
    mathematical_admission=False, all_scope_execution_certified=False,
    authoritative_scope_or_ledger_changed=False, automatic_promotions=0)
(OUT/'residual-target-conservation-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,sort_keys=True))
