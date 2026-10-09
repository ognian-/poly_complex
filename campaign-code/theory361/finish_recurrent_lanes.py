"""Root integration of actual conditioned and trajectory receipts only."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[2]
LANE='campaign-code/theory361/lane-prep/runs/active-complete-v2/'
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest(),bytes=(R/p).stat().st_size)
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
halo=read(LANE+'conditioned-halo.json')
assert len(halo['clients'])==4 and halo['hard_gates']==15 and halo['global_targets']==4
assert halo['unchanged_client_spec_guard_and_residual_bytes']
assert not any(c['typed_trigger'] or c['hard_discharges'] for c in halo['clients'])
for c in halo['clients']:
 p='halo-deltas/theory361/'+c['client_id']+'.json'
 write(p,dict(schema='Theory361RootConditionedClientReceipt-v1',**c,
   blind=pin('campaign-code/theory361/blind/freeze-manifest.json'),
   actual_conditioned=pin(LANE+'conditioned-halo.json'),adjudicated_by='root',
   mathematical_advance='No exact standing-target producer/operand trigger. Actual compact Fermat incidence and other local results remain their own guarded atlas operands.',
   automatic_promotions=0))
write('halo-deltas/theory361/manifest.json',dict(schema='Theory361RootHaloManifest-v1',
 blind=pin('campaign-code/theory361/blind/freeze-manifest.json'),
 conditioned=pin(LANE+'conditioned-halo.json'),
 clients=[pin('halo-deltas/theory361/'+c['client_id']+'.json')for c in halo['clients']],
 hard_discharges=0,deep_attacks_triggered=0,local_geometry_is_standing_hodge_solution=False,
 automatic_promotions=0,adjudicated_by='root'))
policy=read(LANE+'equal-budget-policy-receipt.json')
profiles=read(LANE+'profiles-receipt.json')
trajectory=read(LANE+'canonical-literal-trajectories.json')
assert policy['equal_limit_episodes']==189 and len(policy['comparisons'])==63
assert policy['checker_budget_per_arm']==0 and not policy['learned_training']
assert len(profiles['profiles'])==11 and all(x['status']=='constructed' and x['checker_calls']==1 for x in profiles['profiles'])
assert trajectory['mathematical_family_upper_bound']==6 and trajectory['independent_training_effective_sample_size']==0
assert not trajectory['trained_model'] and trajectory['readiness_gate']=='closed'
facets=read(LANE+'postchange-facet-probes.json')
assert facets['facet_count']==33 and facets['parent_incidences']==146
assert facets['all_current_facets_probed'] and facets['native_checker_calls']==0
write('theory361-policy-lane.json',dict(schema='Theory361RootVerifierConstrainedTrajectoryEvaluation-v1',
 mathematical_trajectories=pin('theory361-mathematical-trajectories.json'),
 operational_trajectories=pin(LANE+'canonical-literal-trajectories.json'),
 symbolic_equal_budget=pin(LANE+'equal-budget-policy-receipt.json'),
 supplied_literal_and_hostile=pin(LANE+'profiles-receipt.json'),
 all_original_questions=pin(LANE+'original-questions-receipt.json'),
 all_new_facets=pin(LANE+'postchange-facet-probes.json'),
 metadata=pin(LANE+'current-metadata-receipt.json'),
 raw_companion_profiles=11,conservative_mathematical_family_upper_bound=6,
 independent_training_effective_sample_size=0,trained_model=None,model_features_created=False,
 readiness_gate='closed',return_conditioned_training=False,reinforcement_training=False,
 temporal_holdout=policy['temporal_holdout'],whole_lineage_holdout=policy['whole_lineage_holdout'],
 equal_budget_bounds='Two deterministic ranking arms see the same80 rows at limits1,4,16 and zero checker/source/manual budget. Separate supplied local profiles each use exactlyonechecker. This is no learned semantic gain estimate.',
 hostile_abstention='Actual SourceCard/standing-goal/envelope/output-cast controls and zero-budget stops. No calibrated learned score.',
 useful_partial_constructions='Eleven supplied local outputs, grouped by six conservative shared mathematical lineages; broader parents remain pending.',
 leakage_audit='No fitted model or featuredataset. Shared sources, proof ancestry, parameter profiles and generated receipts stay grouped; no benchmark verdicts, future filenames or successor ranks feed a learned policy.',
 no_path_boundary='Frozen current361atlas/grammar, visible exact sorts and literal operands, no trained model, explicit1checker or0checker budgets; changed producer/receiver/guard/source reopens.',
 root_adjudication=pin('theory361-commitment-adjudication-v3.json'),
 automatic_atlas_mutation=False,automatic_promotions=0,adjudicated_by='root'))
print('PASS root conditionedfour-client and family-aware trajectory integration; no hard discharges/training')
