"""Root bounded lane adjudication, after the actual captured source watches."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[4]
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
h='campaign-code/theory365/recurrent/conditioned/'
halo=read(h+'active-v2/run-manifest-v1.json');assert halo['status']=='PASS'and halo['actual_native_rules']==423 and halo['actual_native_interfaces']==435
assert halo['bounds']['targets']==19 and halo['all_inherited_signatures_unchanged']and halo['all_exact_target_producers_absent']and halo['all_targets_unreachable_from_empty_input']
assert not halo['typed_deep_trigger_clients']
validation=read(h+'validation-v1.json');assert validation['status']=='PASS'
root=dict(schema='Theory365RootHaloAdjudication-v1',adjudicated_by='root',advisory_packet=pin(h+'advisory-packet-v1.json'),author_freeze=pin(h+'freeze-manifest-v1.json'),validation=pin(h+'validation-v1.json'),actual_run=pin(h+'active-v2/run-manifest-v1.json'),root_mathematical_review=pin('theory365-main-integration.md'),standing_clients=4,standing_exact_outputs=19,hard_gates=15,standing_deep_triggers=0,standing_native_growth=0,native_rules=423,native_interfaces=435,new_arithmetic_rules=3,authority='Fresh bounded native signature/guard sentinel; root local mathematics separately adjudicated',outcome='CM7/full-deck same-open compiler, actual clock approximation and original cubical/higher/fullhistory inputs strengthen research receivers; exact standing CycleClass/filteredperiod/building/Floer/solid-perfectoid adapters remain absent. No benchmark discharge or universal no-path result.',unchanged_clients=halo['target_outputs'],automatic_promotions=0)
write('theory365-halo-adjudication-v1.json',root)
write('halo-deltas/theory365/manifest.json',dict(schema='Theory365RootBenchmarkHaloDelta-v1',parent_manifest=pin('halo-deltas/theory364/manifest.json'),blind=pin('campaign-code/theory365/blind/freeze-manifest.json'),conditioned=pin(h+'freeze-manifest-v1.json'),root_adjudication=pin('theory365-halo-adjudication-v1.json'),bounds=dict(clients=4,targets=19,hard_gates=15,global_targets=4,rules=423,interfaces=435),typed_deep_triggers=0,hard_discharges=0,native_contracts_and_callable_identities_equal_blind='All inherited420/432signatures unchanged;3 reviewed finite arithmetic extensions distinct',automatic_promotions=0))
t='campaign-code/theory365/recurrent/trajectory/';evaluation=read(t+'evaluation-v1.json');advice=read(t+'advisory-packet-v1.json');post=read('campaign-code/theory365/postchange/receipt.json')
assert post['status']=='PASS'and post['fresh_root_query_calls']==post['request_count']==205 and post['uncaptured_branches']==0
post_export=t+'postchange-source-export-manifest-v1.json';exported=read(post_export)
assert exported['status']=='PASS'and exported['actual_source_events']==205 and exported['uncaptured_branches']==0 and exported['source_queries_replayed']==0
assert evaluation['actual_fresh_local_calls']==288 and evaluation['effective_independent_training_samples']==0 and not evaluation['training_performed']and not evaluation['weights_created']
for arm in evaluation['arms'].values():assert arm['accepted']==9 and arm['rejected']==27 and arm['charged_checker_budget']==36 and arm['calls_to_first_useful_partial']==3
authority='Canonical actual source/proof provenance and fresh finite shadow/prototype guard diagnostics; unfitted ranking, no learned holdout gain or new mathematical authority. Companion receipts and shared CM7/cubical ancestry are not independent samples. Analytic/geometric/native proofs remain separate.'
policy=dict(schema='Theory365VerifierConstrainedTrajectoryLane-v1',adjudicated_by='root',advisory_packet=pin(t+'advisory-packet-v1.json'),finite_seal=pin(t+'seal-manifest-v2.json'),evaluation=pin(t+'evaluation-v1.json'),leakage_skeptic=pin('campaign-code/theory365/recurrent/skeptic/leakage-advisory-v1.json'),source_export=pin(t+'source-export-manifest-v1.json'),actual_postchange=pin('campaign-code/theory365/postchange/receipt.json'),prospective_source_results=168,fresh_current_source_branches=205,uncaptured_current_query_branches=0,finite_actions=36,finite_action_families=9,conservative_ancestry_components=4,actual_fresh_local_calls=288,arms=evaluation['arms'],authority=authority,training_performed=False,weights_created=False,independent_training_effective_sample_size=0,readiness_gate=evaluation['readiness_gate'],temporal_and_whole_lineage_scope='Fresh unfitted ordering diagnostics with all current365 outcomes held out and conservative shared-ancestry masking; no learned generalization claim',automatic_promotions=0)
policy['complete_source_export']=pin(post_export)
write('theory365-policy-lane.json',policy)
write('theory365-trajectory-adjudication-v1.json',dict(schema='Theory365RootTrajectoryAdjudication-v1',adjudicated_by='root',compact_advisory=pin('theory365-policy-lane.json'),authority=authority,frozen_equal_budget_arms=2,per_main_arm_budget=36,accepts_each=9,rejects_each=27,no_ordering_gain=True,automatic_promotions=0))
print('Root halo/policy scopes admitted; fourunchangedclients, no learnedgain/training/promotion')
