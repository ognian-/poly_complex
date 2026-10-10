from pathlib import Path
from hashlib import sha256
import json

R = Path(__file__).resolve().parents[2]
def read(p): return json.loads((R/p).read_bytes())
def pin(p):
    b = (R/p).read_bytes()
    return dict(path=p, bytes=len(b), sha256=sha256(b).hexdigest())
def freeze(p, d):
    b = (json.dumps(d, sort_keys=True, ensure_ascii=False, separators=(',', ':'), allow_nan=False)+'\n').encode()
    q = R/p
    q.parent.mkdir(parents=True, exist_ok=True)
    q.open('xb').write(b)
    return pin(p)

seal = read('campaign-code/theory372/blind/seal-v1.json')
assert pin('campaign-code/theory372/blind/seal-v1.json')['sha256'] == 'de521dc19e0ca487b4edbbeeacb4471b45234eace3fe67050293d47569ffec47'
for ref in seal['artifacts']: assert pin(ref['path']) == ref
advice = read('campaign-code/theory372/blind/advisory-v1.json')
assert advice['hard_obligation_count'] == 15 and advice['hard_discharge_count'] == 0
assert len(advice['sentinels']) == 4
adjudication = freeze('campaign-code/theory372/blind/root-adjudication-v1.json', dict(
    schema='Theory372BlindRootAdjudication-v1', adjudicated_by='root', automatic_promotions=0,
    seal=pin('campaign-code/theory372/blind/seal-v1.json'), all_packet_artifact_pins_verified=True,
    actual_written_queries=4, actual_native_output_sort_discoveries=19,
    full_Source_owner_boots=0, native_executions=0, corpus_reads=0,
    all_four_clients_received_bounded_sentinel=True, hard_discharge_count=0,
    conclusion='Accept bounded baseline advisory only: exact written queries and empty-operand native sort discovery supply no cycle, categorical, building or completed-limit certificate.',
    reopening='Actual guarded output or source theorem, changed producer/interface/guard, or strict receiver residual reduction.',
    prior_math_replayed=False))
old = (R/'research-frontier-current.json').read_bytes()
snapshot = R/'campaign-code/theory372/predecessor-frontier-pointer-v1.json'
snapshot.open('xb').write(old)
manifest = freeze('discovery-frontier/manifest-v22.json', dict(
    schema='ResearchFrontierManifest-v22', campaign='Theory372', status='opening; mathematical publication pending',
    parent_manifest=pin('discovery-frontier/manifest-v21.json'), baseline=pin('theory372-baseline.json'),
    scope=pin('campaign-code/theory372/execution-scope-v1.json'),
    event_prefix=pin('discovery-frontier/commitments-v1.jsonl'), event_count=1155,
    questions=78, closed=15, pending=63, operative_facets=402, operative_bindings=1609,
    full_interpretation_occurrences=4525, pending_source_followups=46,
    blind_adjudication=adjudication, goal=pin('theory372-375-goal-v1.json'),
    automatic_promotions=0, complete_campaign_claimed=False))
pointer = json.loads(old)
pointer['historical_theory372_predecessor_pointer'] = pin(str(snapshot.relative_to(R)))
pointer.update(active_campaign=372, active_campaign_status='opening',
    active_baseline=pin('theory372-baseline.json'),
    active_execution_scope=pin('campaign-code/theory372/execution-scope-v1.json'),
    commitment_scope=pin('campaign-code/theory372/execution-scope-v1.json'),
    frontier_manifest=manifest, scope=pin('theory372-375-program-v1.md'),
    four_campaign_goal=pin('theory372-375-goal-v1.json'),
    four_campaign_progress=pin('theory372-375-progress-v1.json'),
    current_blind_adjudication=adjudication,
    status='Theory372 opening, four-campaign goal active; Theory373–375 not opened.',
    next_campaign_opened=False, goal_complete=False)
pointer['prior_closed_campaign_gate_is_historical'] = pointer.get('campaign_closure')
(R/'research-frontier-current.json').write_text(json.dumps(pointer, indent=2, sort_keys=True)+'\n')
print(json.dumps(dict(status='ROOT-OPENING-PUBLISHED', manifest=manifest, blind=adjudication, completed_campaigns=0)))
