"""Root adoption of the complete successor and the independently frozen blind pass."""
from pathlib import Path
import copy
import hashlib
import json
import subprocess

R = Path(__file__).resolve().parents[3]
def read(p):
    return json.loads((R / p).read_bytes())
def pin(p):
    b = (R / p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def freeze(p, value):
    b = (json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False) + '\n').encode()
    assert len(b) < 100_000_000
    (R / p).parent.mkdir(parents=True, exist_ok=True)
    (R / p).open('xb').write(b)
    return pin(p)

base = read('theory377-baseline.json')
assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=R, text=True).strip() == base['repository_commit']
assert pin(base['complete_predecessor_scope']['path']) == base['complete_predecessor_scope']
sealpath = 'campaign-code/theory377/blind/seal-v1.json'
seal = read(sealpath)
for entry in seal['files']:
    assert pin(entry['path']) == entry
advisory = read('campaign-code/theory377/blind/advisory-v1.json')
assert len(advisory['clients']) == 4
assert advisory['actual_counts']['completed_native_exact_sort_probes'] <= 15
assert advisory['actual_counts']['hard_gates_open'] == 15 and advisory['actual_counts']['checker_calls'] == 0
assert advisory['source_corpus_reads'] == 0 and advisory['actual_counts']['hard_gates_discharged'] == 0
bundlepath = 'campaign-code/theory377/continuity-prep/generated/bundle-v1.json'
bundle = read(bundlepath)
assert bundle['execution_scope'] is None
assert bundle['counts']['operative_bindings'] == 2339
assert bundle['counts']['context_occurrences'] == 5307
assert bundle['counts']['completed_local_input_bindings'] == 45
for entry in bundle['artifacts']:
    assert all(pin(entry['path'])[k] == entry[k] for k in ('path', 'bytes', 'sha256'))
scope = read(base['complete_predecessor_scope']['path'])
original_questions = copy.deepcopy(scope['questions'])
scope['historical_operational_metadata_before377'] = {
    k: copy.deepcopy(scope.get(k)) for k in (
        'scope_id', 'campaign_index', 'execution_status', 'primary_frontier',
        'current_manual', 'current_search_configuration', 'baseline')}
scope.update(scope_id='theory377-complete-frontier-v1', campaign_index=377,
    baseline=pin('theory377-baseline.json'), successor_opened=True,
    execution_status='Opened; mathematics, review, publication and closure pending.',
    inherited_complete_successor=base['complete_predecessor_scope'],
    current_manual=base['current_manual'], current_search_configuration=base['current_search'],
    operative_view=base['operative_view'], primary_frontier=base['mathematical_scope'],
    complete_scope_rule='All63 broad parents,574 operative facets,2339 bindings,5307 historical contexts,46 literal source actions and45 completed local inputs remain. Root-adjudicated local completion never closes a broader parent automatically.')
assert scope['questions'] == original_questions
sp = freeze('campaign-code/theory377/execution-scope-v1.json', scope)
ap = freeze('campaign-code/theory377/blind/root-adjudication-v1.json', dict(
    schema='Theory377BlindRootAdjudication-v1', adjudicated_by='root',
    seal=pin(sealpath), advisory=pin('campaign-code/theory377/blind/advisory-v1.json'),
    question_proposal_seal=base['blind_question_proposal_seal'],
    all_sealed_bytes_verified=True, all_four_clients_received_bounded_sentinel=True,
    written_queries_completed=4, native_hard_sort_selectors_completed=advisory['actual_counts']['completed_native_exact_sort_probes'],
    native_checker_calls=0, native_execution=False, automatic_promotions=0,
    hard_discharge_count=0, all15_hard_gates_remain_open=True,
    all_raw_budget_and_optimization_receipts_retained=True,
    execution_qualification='Initial four native CLI owners completed; later redundant starts retained as aborted receipts, then one bounded shared owner inspected remaining selectors. See actual blind advisory for exact successes and bounds.',
    conclusion='The actual successful native selector requests found no literal producer with empty inputs in this frozen registry. The four written candidate sets retain receiver-local missing operands. Unexecuted or budget-stopped requests are not no-path results; all15gates remain open. This is not a global no-path theorem.',
    reopening='A same-receiver producer or exact local certificate triggers a conditioned benchmark attack.'))
ep = freeze('campaign-code/theory377/root/inventory-execution-adoption-v1.json', dict(
    schema='Theory377InventoryExecutionAdoption-v1', bundle=pin(bundlepath),
    engineering_checks=pin('campaign-code/theory377/continuity-prep/structural-checks-v1.json'),
    execution_scope=sp, predecessor_scope=base['complete_predecessor_scope'],
    all_execution_questions_equal_predecessor=True,
    complete_counts=bundle['counts'], root_adopted_question_addresses=True,
    engineering_draft_remains_advisory=True,
    authority='Address and guard preservation only; no mathematical attempt or completion.'))
mp = freeze('discovery-frontier/manifest-v32.json', dict(
    schema='ResearchFrontierManifest-v32', campaign='Theory377',
    status='opening; mathematical publication pending',
    parent_manifest=pin('discovery-frontier/manifest-v31.json'),
    baseline=pin('theory377-baseline.json'), scope=sp,
    event_prefix=base['ledger_prefix'], event_count=1475,
    questions=78, closed=15, pending=63, operative_facets=574,
    operative_bindings=2339, full_context_occurrences=5307,
    pending_source_followups=46, completed_local_input_bindings=45,
    blind_adjudication=ap, inventory_execution_adoption=ep,
    automatic_promotions=0, complete_campaign_claimed=False))
old = read('research-frontier-current.json')
prior = freeze('campaign-code/theory377/predecessor-frontier-pointer-v1.json', old)
# Keep historical recovery behind its exact pinned pointer, rather than expose
# the previous campaign's closure/adjudication as the active campaign's result.
current = {k: copy.deepcopy(v) for k, v in old.items() if k not in (
    'campaign_closure', 'actual_clean_closure', 'active_publication',
    'final_root_adjudication', 'complete_new_discovery_frontier', 'closure',
    'goal_scope_achieved')}
current.update(schema='ResearchFrontierCurrent-v32', active_campaign=377,
    active_campaign_status='opening', active_baseline=pin('theory377-baseline.json'),
    active_execution_scope=sp, commitment_scope=sp, frontier_manifest=mp,
    current_blind_adjudication=ap, predecessor_pointer=prior,
    current_goal=pin('theory377-goal-v1.json'),
    scope=base['mathematical_scope'], next_campaign_opened=True,
    goal_complete=False, goal_scope_achieved=False,
    status='Theory377 complete scope opened after fresh blind freeze. Mathematics, source investigations, review and publication running; goal active.',
    validate='python apoly/research_commitments.py validate --scope campaign-code/theory377/execution-scope-v1.json')
(R / 'research-frontier-current.json').write_text(json.dumps(current, indent=2, sort_keys=True) + '\n')
print(json.dumps(dict(execution_scope=sp, blind_adjudication=ap, manifest=mp)))
