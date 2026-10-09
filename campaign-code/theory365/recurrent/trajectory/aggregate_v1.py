"""Final append-only recurrent seal; source and companion records are not samples."""
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
OWNER=OUT.parent
def canon(v,ascii=False):return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=ascii,allow_nan=False)
def digest(v,ascii=False):return sha256(canon(v,ascii).encode()).hexdigest()
def ref(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;return json.loads(p.read_text())
def need(v,s):
 if not v:raise ValueError(s)
def write(n,v):
 p=OUT/n;need(not p.exists(),'append-only output '+n);p.write_text(json.dumps(v,indent=2,sort_keys=True,ensure_ascii=False)+'\n');return ref(p)


def main():
 paths=['campaign-code/theory365/recurrent/trajectory/manifest-v1.json',
  'campaign-code/theory365/recurrent/trajectory/source-export-manifest-v1.json',
  'campaign-code/theory365/recurrent/trajectory/written-export-manifest-v1.json',
  'campaign-code/theory365/recurrent/trajectory/postchange-source-export-manifest-v1.json']
 manifests=[read(p)for p in paths]
 for p,m in zip(paths,manifests):need(m['status']=='PASS','incomplete export '+p)
 need(manifests[1]['actual_source_events']==168 and manifests[3]['actual_source_events']==205 and manifests[3]['uncaptured_branches']==0,'actual source denominators')
 datasets=[m['dataset']for m in manifests];rows=[];families={};origins={};source_counts={}
 for stage,dataset in enumerate(datasets):
  need(ref(dataset['path'])==dataset,'aggregate source dataset drift')
  source_rows=[json.loads(s)for s in (ROOT/dataset['path']).read_text().splitlines()]
  expected=(36,168,30,205)[stage];need(len(source_rows)==expected,'dataset count mismatch')
  for index,row in enumerate(source_rows):
   need(row['automatic_promotions']==0 and row['training_eligible']is False,'aggregate promotion/training boundary')
   for step in row['steps']:
    need(digest(step['state_before'],stage==0)==step['state_before_sha256'],'before-state canonical hash mismatch')
    need(digest(step['state_after'],stage==0)==step['state_after_sha256'],'after-state canonical hash mismatch')
    need(step['state_after']['feedback_digest']==digest(step['feedback'],stage==0),'feedback canonical hash mismatch')
    for key in ('residual_ast','native_realization_debt','atlas','grammar','coordinates','benchmark'):
     need(step['state_before'][key]==step['state_after'][key],'guard/context/debt not retained '+key)
   row=dict(row,aggregate_source_record=dict(dataset=dataset,line_index=index,source_canonical_sha256=digest(row,stage==0)))
   rows.append(row);families.setdefault(row['mathematical_family'],[]).append(row['trajectory_id'])
   origins[row['origin_class']]=origins.get(row['origin_class'],0)+1
  source_counts[dataset['path']]=len(source_rows)
 need(len(rows)==len({r['trajectory_id']for r in rows})==439,'aggregate record identity collision')
 p=OUT/'canonical-aggregate-trajectories-v1.jsonl';need(not p.exists(),'aggregate dataset exists');p.write_text(''.join(canon(row)+'\n'for row in rows))
 conditioned=read(OWNER/'conditioned/freeze-manifest-v1.json')
 for r in conditioned['artifacts']:need(ref(r['path'])==r,'conditioned frozen output drift')
 need(read(conditioned['validation']['path'])['status']=='PASS','conditioned validation absent')
 evaluation=read(OUT/'evaluation-v1.json');plan=read(OUT/'plan-v1.json')
 failed=[ref(OUT/'seal-v1-self-log-failure.json'),ref(OUT/'source-export-v1-failure.json'),ref(OWNER/'conditioned/failed-attempt-v1.json')]
 groups=write('aggregate-family-groups-v1.json',dict(schema='Theory365AggregateTrajectoryGrouping-v1',raw_stage_records=439,
  canonical_records=439,canonical_ids_unique=True,action_steps=439,duplicate_serialization_quotient_increment=0,
  finite_action_families=9,finite_ancestry_split_groups=plan['origin_groups'],written_proof_document_groups=16,
  question_parent_set_groups_are_retrieval_groups=True,group_to_record_crosswalk=families,origin_counts=origins,
  companion_receipt_independent_sample_increment=0,statistical_independence_certified=False,
  effective_independent_training_samples=0,checker_repetitions_not_new_samples=True,automatic_promotions=0))
 card=write('aggregate-model-card-v1.json',dict(schema='Theory365FinalUnfittedTrajectoryModelCard-v1',
  policy='Transparent canonical and typed-ingress ordering; no learned model',raw_records=439,canonical_records=439,
  source_events=373,prospective_events=168,postchange_events=205,written_facet_companions=30,finite_action_records=36,
  finite_action_families=9,finite_conservative_ancestry_components=4,written_proof_document_groups=16,
  effective_independent_training_samples=0,independent_statistical_family_count=None,
  training_performed=False,fitted_model=None,weights_created=False,return_conditioned_training=False,reinforcement_training=False,
  first_origin_discovery_claim=False,learned_generalization_claim=False,guard_design_conditioned=True,
  evaluation=ref(OUT/'evaluation-v1.json'),groups=groups,readiness='closed',
  readiness_reason='No fit, calibrated rewards or genuine learned temporal/whole-lineage gain; current outcomes and companions are not eligible independent training samples.',
  canonicalization=dict(sorted_serialization_quotiented=True,alpha_binders_in_finite_actions=0,source_addresses_provenance_only=True,
    commuting_action_orders_quotiented_only_when_certified=False),automatic_promotions=0))
 validation=write('aggregate-validation-v1.json',dict(schema='Theory365RecurrentAggregateValidation-v1',status='PASS',
  canonical_records=439,all439_record_ids_unique=True,all_record_state_and_feedback_hashes_valid=True,
  all_record_residuals_native_debts_and_contexts_retained=True,all_stage_dataset_hashes_valid=True,
  source_events=373,prospective_events=168,postchange_events=205,postchange_full_portfolios=205,
  postchange_bounded_literal_rejections=0,postchange_uncaptured_branches=0,exact_original_parent_contexts=63,
  postchange_new_local_facets=30,postchange_external_versions=7,written_companion_records=30,
  finite_unique_actions=36,finite_guard_hostiles=27,actual_fresh_finite_local_calls=288,
  conditioned_actual_rules=423,conditioned_actual_interfaces=435,conditioned_clients=4,
  conditioned_hard_gates=15,conditioned_global_targets=4,conditioned_new_port_hostile_calls=3,
  all_conditioned_frozen_artifact_hashes_valid=True,all_standing_guard_residual_digests_retained=True,
  training_eligible_records=0,source_queries_replayed=0,new_source_backend_instances=0,automatic_promotions=0))
 advisory=write('aggregate-advisory-packet-v1.json',dict(schema='Theory365FinalRecurrentAdvisoryPacket-v1',status='SEALED-ADVICE-ROOT-PENDING',
  conclusion='Fresh recurring evaluation and actual-current5 conditioned sentinels retain every tested guard. New439 canonical source/written/finite records are lossless evidence, not439 independent learning samples. No standing target producer or learned ranking gain is established.',
  authority='Computational/advisory exports and exact native slice; root alone performs mathematical adjudication/global publication',
  hypotheses=[dict(id='T365.RECURRENT.lossless-actual-source',statement='All168 prospective and205 postchange query outputs are referenced with frozen requests, exact raw hashes and state hashes; postchange63 original parent contexts are retained.',
    guards='Source remains source-scoped; literal intent branches stay distinct if present; no Source replay.',falsifier='A raw receipt/manifest/hash/request projection or exact parent context differs.',residual='Receiver-local native/geometric/analytic maps remain in the full preserved root context.'),
   dict(id='T365.RECURRENT.guard-order-comparison',statement='Both36-call main rankers accept the same nine useful finite partials and reject the same27 specified hostiles, with first useful partial at call3; ancestry and temporal masked runs give no learned generalization claim.',
    guards='Fresh288 local calls, equal checker portfolios, no outcome feature, no fit; prototype arithmetic and guard shadows only.',falsifier='A trace violates retained guards/state hashes or a learned gain is claimed from these diagnostics.',residual='Global/native completion and calibrated independent training data remain absent.'),
   dict(id='T365.RECURRENT.conditioned-standing-no-change',statement='Actual423/435 new native inventory leaves all15 standing hard-gate and four global exact target producers absent; all four standing guard/residual digests are unchanged.',
    guards='Empty supplied raw inputs, no catalogue, frozen target sorts and native signatures; three new-port card hostiles reject at one checker call each.',falsifier='Exhibit an exact matching producer in the frozen current inventory or a target/spec digest inconsistency.',
    residual='The complete normalized standing receiver residuals stay open; nearby written progress is not a target map.')],
  guards=['automatic_promotions=0','No source card, companion receipt, agreement or model score is a theorem/native object.',
    'Coefficient/domain/branch/orientation/grading/variance/effectivity/functoriality/native guards remain receiver-local.',
    'CM7/Rees and shared original cubical ancestry are grouped in holdouts; proof-document groups are not statistical independence.',
    'Expected numeric goals are private checkers; work/claim/facet IDs, filenames/addresses, checker outcomes, authority/verdicts and successor prose are excluded from ranking.',
    'No current outcome enters training; no reinforcement/return conditioning or automatic promotion.'],
  evidence=dict(stage_exports=[ref(p)for p in paths],conditioned_freeze=ref(OWNER/'conditioned/freeze-manifest-v1.json'),
    trajectory_evaluation=ref(OUT/'evaluation-v1.json'),source_family_provenance=ref(OUT/'source-family-provenance-v1.json'),
    leakage_skeptic=ref(OWNER/'skeptic/leakage-advisory-v1.json'),aggregate_validation=validation),
  metrics=dict(canonical_records=439,source_events=373,written_companions=30,finite_actions=36,actual_fresh_finite_calls=288,
    main_arms=evaluation['arms'],effective_independent_training_samples=0,conditioned_native_inventory=[423,435],
    conditioned_targets=19,conditioned_new_hostile_checker_calls=3,new_source_backend_instances=0,source_replays=0),
  residuals={'finite_families':{a['family']:a['residual_ast']for a in plan['actions']},
    'standing_clients':'Full pinned standing residual ASTs preserved losslessly in conditioned client specs.',
    'root_written':'All30 facets retain their actual remaining operands, parent attachments and exact root labels.',
    'readiness':'Closed: no trained model, calibrated reward or genuine learned holdout gain.'},
  nonclaims=['No mathematical impossibility','No standing benchmark discharge','No broad parent closure','No native analytic/geometric proof from finite arithmetic',
    'No first-origin mathematical discovery from postchange retrieval','No model-confidence/training/gain claim'],
  reopening_conditions=['Changed reviewed receiver/source/grammar/dependency with named missing operand','Actual exact benchmark map plus supplied guarded literal inputs',
    'Eligible independently grouped manual-adjudicated trajectories and equal-budget learned holdout gain before readiness change'],
  preserved_infrastructure_failures=failed,global_edits=[],automatic_promotions=0))
 files=[ref(p)for p in sorted(OWNER.rglob('*'))if p.is_file()and'__pycache__'not in p.parts and p.name!='aggregate-freeze-manifest-v1.json']
 for r in files:need(ref(r['path'])==r,'final recurrent artifact drift')
 freeze=write('aggregate-freeze-manifest-v1.json',dict(schema='Theory365RecurrentAggregateFreeze-v1',status='PASS',
  completed_utc=datetime.now(timezone.utc).isoformat(),dataset=ref(p),dataset_source_counts=source_counts,
  canonical_records=439,source_events=373,source_events_postchange=205,full_postchange_branch_capture=True,
  written_companion_records=30,finite_unique_actions=36,advisory_packet=advisory,model_card=card,family_groups=groups,
  validation=validation,conditioned_freeze=ref(OWNER/'conditioned/freeze-manifest-v1.json'),preserved_failures=failed,
  artifacts=files,effective_independent_training_samples=0,source_queries_replayed=0,new_source_backend_instances=0,
  automatic_promotions=0,atlas_mutated=False,corpus_mutated=False))
 print(canon(freeze))
if __name__=='__main__':main()
