"""Independently compare canonical trajectory stages to frozen actual events."""
import collections, hashlib, json
from audit_support_v1 import *

def semantic(value):
    return hashlib.sha256(json.dumps(value,ensure_ascii=True,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()

mp=PREFIX+'trajectory/actual-trajectory-export-manifest-v1.json'
manifest=read(mp);walk_pins(manifest)
evaluation=read(manifest['evidence']['evaluation']['path'])
environment=read(manifest['evidence']['environment_freeze']['path'])
card=read(manifest['model_card']['path'])
rows=[json.loads(line) for line in local(manifest['dataset']['path']).read_bytes().splitlines()]
assert len(rows)==card['canonical_action_records']==len(environment['actions'])==10
assert len({r['trajectory_id'] for r in rows})==10
assert len({r['mathematical_family'] for r in rows})==manifest['independent_family_ESS']==1
assert manifest['training_effective_sample_size']==card['training_effective_sample_size']==0
seen=[];stages=0;terminals=collections.Counter()
for row in rows:
    walk_pins(row['version_pins']);walk_pins(row['provenance'])
    action=row['stages']['proposal']['typed_action']
    assert row['canonicalization']['action_sha256']==semantic(action)
    assert row['canonicalization']['duplicate_occurrences']==2
    for name,value in row['stages'].items():
        assert row['stage_hashes'][name]==semantic(value)
        stages+=1
    assert row['flags']['automatic_promotions']==0 and row['flags']['model_calls']==0
    assert row['flags']['training'] is False and row['flags']['native_realization_inferred'] is False
    feedback=row['stages']['feedback'];probe=row['stages']['probe']
    assert feedback['event_authority_rewritten'] is False and feedback['training_label_admitted'] is False
    assert probe['replay_performed_by_exporter'] is False
    occurrences=probe['actual_occurrences'];assert len(occurrences)==2
    for occurrence in occurrences:
        pointer_path=occurrence['evaluation_pointer'];event=pointer(evaluation,pointer_path)
        assert occurrence['state']==event['state']
        assert occurrence['state_hash']==event['state_hash']==semantic(event['state'])
        assert event['state']['typed_action']==action==environment['actions'][event['action_index']]
        assert probe['result']==event['checker_result']
        assert occurrence['checker_calls']==event['checker_calls']==1
        assert occurrence['arithmetic_calls']==event['checker_result']['arithmetic_calls']
        for field in ('authority_before','authority_after'):
            assert row[field]==feedback[field]==event[field]
        assert event['authority_mutations']==0
        ri=int(pointer_path.split('/')[2]);si=int(pointer_path.split('/')[4])
        assert evaluation['runs'][ri]['policy']==occurrence['policy'] and si==occurrence['step']
        seen.append(pointer_path)
    terminals[row['terminal_class']]+=1
assert len(seen)==len(set(seen))==20
assert set(seen)=={f'/runs/{ri}/events/{i}' for ri,run in enumerate(evaluation['runs']) for i in range(len(run['events']))}
assert terminals=={'validated':3,'invalid':4,'separator':1,'useful-partial':2}
assert all(card[k] is False for k in ('training','readiness_gate','return_conditioned_training','RL','learned_or_efficiency_advantage_claimed'))
assert card['temporal_holdout']['scored'] is card['whole_lineage_holdout']['scored'] is False
closing_path=PREFIX+'trajectory/manifest-v2.json';closing=read(closing_path);walk_pins(closing)
correction=read(PREFIX+'trajectory/reference-family-correction-v1.json');walk_pins(correction)
receipt=save('actual-trajectory-export-receipt-v1.json',dict(schema='Theory377IndependentActualTrajectoryExportAudit-v1',status='PASS',
    manifest=pin(mp),closing_manifest=pin(closing_path),family_correction=pin(PREFIX+'trajectory/reference-family-correction-v1.json'),
    canonical_actions=len(rows),actual_occurrences=len(seen),stage_hashes=stages,actual_state_hashes=len(seen),
    terminal_counts=dict(terminals),independent_family_ESS=1,training_ESS=0,
    event_authority_rewritten=False,checker_replays=0,source_model_calls=0,learned_gain_claimed=False,
    all_version_and_source_pins_verified=True,root_adjudicated=False,automatic_promotions=0))
print(json.dumps(dict(status='PASS',receipt=receipt)))
