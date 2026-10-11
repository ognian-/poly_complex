"""Check published work, halo, source and trajectory evidence without replay."""
from datetime import datetime
import json
from audit_support_v1 import *

records=read('atlas-deltas/theory376/reviewed-records-v1.json')['records']
ids={r['id'] for r in records}
work=read('theory376-work-evidence-manifest-v1.json')
assert work['parent']['path']=='theory375-work-evidence-manifest-v1.json'
walk_pins(work);represented=[]
for p in work['works']:
    number=Path(p['path']).stem.split('-')[1]
    ev=read(f'evidence/Theory376-work-{number}-v1.json');walk_pins(ev)
    represented.extend(ev['records'])
    assert ev['all_broad_original_parents_pending'] is True and ev['automatic_promotions']==0
assert len(represented)==len(set(represented)) and set(represented)==ids

halo=read('halo-deltas/theory376/manifest.json');walk_pins(halo)
blind=read(halo['blind']['path']);conditioned=read(halo['conditioned'][0]['path'])
seal=read(PREFIX+'blind/seal-v1.json');walk_pins(seal)
assert datetime.fromisoformat(conditioned['utc'])>datetime.fromisoformat(seal['sealed_utc'])
before={r['client_id']:r for r in blind['clients']};after={r['client_id']:r for r in conditioned['clients']}
assert set(before)==set(after)==set(halo['clients'])=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}
gates=0
for client,b in before.items():
    c=after[client]
    assert c['spec']==b['spec_byte_pin'];check_pin(c['spec'])
    spec=read(c['spec']['path'])
    assert c['content_digest']==b['spec_content_digest']==spec['digest']
    old={r['id']:r for r in spec['hard_obligations']}
    assert {r['original_obligation']['id'] for r in c['hard_gates']}==set(old)
    for gate in c['hard_gates']:
        assert gate['original_obligation']==old[gate['original_obligation']['id']]
        assert gate['decision']=='OPEN' and gate['producer_supplied'] is False
        gates+=1
assert gates==15 and conditioned['hard_discharges']==[] and halo['hard_gates_closed']==0
assert conditioned['native_checker_replay_calls']==0

source=read('theory376-source-context-manifest-v1.json');walk_pins(source)
assert len(source['phase_separated_lane_advisories'])==3
assert {p['path']:p for p in source['phase_separated_lane_advisories']}=={
    PREFIX+lane+'/advisory-v1.json':pin(PREFIX+lane+'/advisory-v1.json')
    for lane in ['analytic','geometry','integral-history']}
assert source['mirrors_read_only'] is True and source['after_feedback_retained'] is True
assert 'Bulk full-inventory exposure can finish later' in source['source_before_constructor_qualification']
assert source['automatic_promotions']==0

trajectory=read(PREFIX+'trajectory/manifest-v1.json');walk_pins(trajectory)
assert trajectory['parent']['path']=='campaign-code/theory375/trajectory/manifest-v1.json'
data=read(trajectory['dataset']['path']);card=read(trajectory['model_card']['path'])
assert data['parent']==trajectory['parent']
assert len(data['rows'])==len(ids) and {r['record_id'] for r in data['rows']}==ids
assert all(r['evaluation_only'] is True and r['independent_training_episode'] is False and r['native_transition_inferred'] is False for r in data['rows'])
assert trajectory['ESS']==card['admissible_training_ESS']==0
assert trajectory['prototype_ESS']==card['prototype_family_ESS']==1
assert trajectory['readiness_gate'] is card['readiness_gate'] is False
assert all(card[k] is False for k in ['training','learned_inference','RL','return_conditioning'])
check_pin(card['current_evaluation']);evaluation=read(card['current_evaluation']['path'])
assert evaluation['training_effective_sample_size']==0 and evaluation['actual_model_calls']==0
assert evaluation['training'] is False and evaluation['RL'] is False and evaluation['readiness_gate'] is False
assert len(evaluation['runs'])==2 and all(r['checker_budget']==r['checker_calls']==6 for r in evaluation['runs'])
assert all(e['authority_mutation'] is False for r in evaluation['runs'] for e in r['events'])
receipt=save('companion-publication-receipt-v1.json',dict(
    schema='Theory376IndependentCompanionPublicationAudit-v1',status='PASS',
    authority='Published evidence conservation and authority boundaries; no theorem promotion or benchmark/native replay.',
    work_records=pin('theory376-work-evidence-manifest-v1.json'),works=len(work['works']),represented_records=len(represented),
    halo=pin('halo-deltas/theory376/manifest.json'),all_four_standing_clients_conserved=True,
    blind_before_conditioned=True,hard_gates_open=15,native_checker_replays=0,
    source=pin('theory376-source-context-manifest-v1.json'),source_phase_qualification_present=True,
    trajectory=pin(PREFIX+'trajectory/manifest-v1.json'),trajectory_references=len(data['rows']),
    training_ESS=0,prototype_family_ESS=1,readiness_gate=False,learned_gain_claimed=False,
    actual_existing_symbolic_runs=2,equal_existing_checker_budget=6,
    automatic_promotions=0,root_adjudicated=False,authoritative_mutations=0))
print(json.dumps(dict(status='PASS',receipt=receipt)))
