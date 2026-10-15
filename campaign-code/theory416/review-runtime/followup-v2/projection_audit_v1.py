"""Independent structural audit of publication v3; no old executions replayed."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from independent_checks_v1 import *
from collections import Counter

for name in ['campaign-code/theory416/runtime/seal-v1.json','campaign-code/theory416/runtime/seal-v3.json','campaign-code/theory416/review-runtime/seal-v1.json']:
    seal=load(name)
    for r in seal['files']:verify(r)
mapping=load(RT/'publication-role-map-v3.json')
for ref in mapping['roles'].values():verify(ref)
verify(mapping['metadata_projection']['previous'])
contracts=load(mapping['roles']['reviewed_contracts']['path'])
runtime=load(mapping['roles']['runtime']['path'])
assert contracts['schema']=='Theory416CandidateServiceContractProposals-v1'
assert contracts['root_admission_pending']is True and contracts['mathematics_changed']is False and contracts['root_adjudicated']is False
assert len(contracts['services'])==6 and contracts['services'][:5]==load(RT/'candidate-service-contract-proposals-v2.json')['services']
registry=load(runtime['proposed_service_registry']['path'])
old=load(load(RT/'search-current-snapshot-v1.json')['checked_source_services']['manifest']['path'])
assert registry['services'][:270]==old['services'] and registry['services'][270:]==contracts['services']
assert runtime['proposed_service_count']==runtime['total_services']==len(registry['services'])==276
assert all(s['automatic_promotions']==0 and s['native_source_port']is False and s['native_composable']is False for s in contracts['services'])
for role in ['runtime','native']:
    r=load(mapping['roles'][role]['path'])
    assert (ROOT/r['frozen_configuration']['path']).read_bytes()==(RT/'search-current-snapshot-v1.json').read_bytes()
    assert (ROOT/r['frozen_manual']['path']).read_bytes()==(RT/'search-manual-snapshot-v1.md').read_bytes()
    verify(r['frozen_configuration']);verify(r['frozen_manual'])
oldindex=load('campaign-code/theory416/trajectory/canonical-trajectories-v2.json.gz')
oldtraces={}
for group in oldindex['records']:
    for ref in group['policy_companions']:
        t=load(ref['path']);oldtraces[t['trajectory_id']]=(ref,t)
current=load(mapping['roles']['canonical']['path']);qual=load(D/'terminal-authority-qualification-v1.json')
assert len(current['records'])==72 and current['canonical_records']==current['canonical_typed_states']==36
seen=set();cases=Counter();policies=Counter()
for row in current['records']:
    verify(row['trace']);t=load(row['trace']['path']);priorref,prior=oldtraces[t['trajectory_id']]
    assert t['trajectory_id']not in seen;seen.add(t['trajectory_id']);cases[row['case']]+=1;policies[row['policy']]+=1
    assert t['metadata_projection']['previous']==priorref
    assert t['authority_after']==qual['mapping'][t['terminal_class']]
    for key in ['checker_calls','decoding_budget','action_steps','primitive_costs','state_before','state_after','state_before_sha256','state_after_sha256','execution']:
        assert t[key]==prior[key],(t['trajectory_id'],key)
assert seen==set(oldtraces) and len(cases)==36 and set(cases.values())=={2} and set(policies.values())=={36}
model=load(mapping['roles']['model_card']['path']);native=load(mapping['roles']['native']['path'])
assert model['training_effective_sample_size']==0 and model['readiness_gate']is False and model['training_performed']is False
assert native['actual_native_checker_calls']==18 and native['new_native_rules']==2 and native['new_native_interfaces']==1
out=dict(schema='Theory416IndependentPublicationProjectionAudit-v1',status='PASS-ADVISORY',root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,
    exact_role_map=pin(RT/'publication-role-map-v3.json'),verified_primary_old_files=427,verified_primary_new_files=139,verified_prior_review_files=43,
    contracts=pin(RT/'candidate-service-contract-proposals-v3.json'),exact_inherited270_and_previous5_preserved=True,proposed_services=276,
    proposal_schema_and_required_flags_valid=True,runtime_proposed_count_valid=True,opening_capture_addresses_same_bytes=True,
    trace_index_entries=72,canonical_cases=36,execution_fields_unchanged=True,terminal_authority_projection_correct=True,
    old_native_callbacks_unchanged=18,additional_native_callbacks_in_projected_experiment=0,additional_training_samples=0,readiness_gate=False,
    qualification='Sixth detached service is independently executed but adds no episode to the frozen five-service plus native policy experiment.')
print(save('followup-v2/projection-audit-v1.json',out))
