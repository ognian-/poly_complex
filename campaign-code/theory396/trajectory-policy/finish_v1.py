"""Serialize truthful publication fields and reference-only frozen current records."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,gzip,subprocess,sys
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads(Path(p).read_text())
def save(n,x):
 p=D/n;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
def check(p):
 assert pin(R/p['path'])==p,p

# Fresh count inspection only, no native proof execution.
info=read(D/'current-info-v1.json');ext=info['result']['native_composition_extension'];assert ext['current_entrypoint_rule_union']==430 and ext['current_entrypoint_interface_union']==440
old=read(R/'campaign-code/theory395/publication-engineering/current-native-display-review-v1.json')
for k in ['current_runtime','native_implementation','native_admission']:check(old[k])
cmd=['./campaign-code/theory361/run-python.sh','-c',"import sys,json;sys.path.insert(0,'apoly');from theory389_interval_native import engine;e=engine([]);e._verify();print(json.dumps({'rules':len(e._rules),'interfaces':len(e._interfaces)}))"]
res=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=30);assert res.returncode==0
support=json.loads(res.stdout);assert support==dict(rules=25,interfaces=33)
counts=dict(local_supporting_engine_rules=25,local_supporting_engine_interfaces=33,inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440)
native=save('current-native-count-review-v1.json',dict(schema='Theory396CurrentNativeBoundaryDisplayReview-v1',status='PASS',**counts,new_native_rules=0,new_native_interfaces=0,automatic_promotions=0,actual_native_calls=0,current_info=pin(D/'current-info-v1.json'),current_runtime=old['current_runtime'],native_implementation=old['native_implementation'],native_admission=old['native_admission'],previous_review=pin(R/'campaign-code/theory395/publication-engineering/current-native-display-review-v1.json'),inspection_command=cmd,supporting_engine_count=support,scope='Exact unchanged native dependency and current info/count inspection for publication; no native construction executed and no candidate service admission.'))
# Add publication-schema fields without changing any arithmetic outcome or trace.
ev=read(D/'evaluation-v1.json');assert ev['raw_episode_rows']==42 and ev['canonical_episode_rows']==21
policy_results={name:dict(row,terminal_classes=row['terminal_counts'])for name,row in ev['policies'].items()}
ev.update(status='PASS',training_performed=False,learned_model_used=False,training_effective_sample_size=0,canonical_mathematical_families=2,policy_results=policy_results,bounded_no_path=ev['no_path_bounds'],new_native_rules=0,new_native_interfaces=0,local_Euler_supporting_engine_rules=25,local_Euler_supporting_engine_interfaces=33,inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,environment_implementation=pin(D/'evaluate_v1.py'))
ev['temporal_holdout']['metadata_boundary']='Temporal cases inspect all192 predecessor contract schemas; no current candidate is eligible and no score is evaluated. Current396 root-adjudicated record metadata is loaded only by the later reference exporter, never by policy features. This is action-availability abstention, not learned generalization.'
evref=save('evaluation-v1.json',ev)
explanation='Current395 dispatcher metadata and unchanged admitted code give supporting engine25/33, inherited Source427/439 and current union430/440. Each396 policy allocates21 calls, uses12 and leaves9 unused because no action is eligible. Six validated finite instances and three useful partials per policy share only two executed mathematical families: AF expectations/zeta together and concurrent signed bar. The42 policy receipts quotient to21 context-preserving canonical states. No learned gain, independent training example or broad original receiver completion is inferred.'
scope=save('scope-qualification-v1.json',dict(schema='Theory396TrajectoryRuntimeScopeQualification-v1',affected_field='explicit_runtime_counts_and_terminal_display',status='PASS',automatic_promotions=0,**counts,current_receiver_scope=explanation,evaluation=evref,native_api_review=native,frozen_arithmetic_or_traces_changed=False))
qual=save('publication-qualification-v1.json',dict(schema='Theory396TrajectoryPublicationQualification-v1',status='PASS',automatic_promotions=0,**counts,raw_evaluation=evref,scope_qualification=scope,evaluation_and_traces_unchanged=True,training_effective_sample_size=0,terminal_classes_by_policy={n:r['terminal_counts']for n,r in ev['policies'].items()},useful_partials_by_policy={n:3 for n in ev['policies']},raw_field_qualification=explanation))
# Full74 current statements remain references; no invented native ASTs or training labels.
selected_path=R/'campaign-code/theory396/root/selected-records-input-v3.json';selected=read(selected_path);assert selected['root_adjudicated']is True and len(selected['records'])==74
selected_ref=pin(selected_path)
references=[]
for i,row in enumerate(selected['records']):
 references.append(dict(record_id=row['id'],ordinal=row['ordinal'],reference=dict(manifest=selected_ref,json_pointer='/records/'+str(i)),authority=row['authority_class'],actual_receiver=row['actual_receiver'],statement=row['statement'],guards=row['guards'],remaining_operand=row['remaining_operand'],next_exact_test=row['next_exact_test'],evidence=row['evidence'],evaluation_only=True,independent_training_episode=False,native_transition_inferred=False,canonical_native_AST=None,training_eligible=False))
raw=dict(schema='Theory396CanonicalResearchReferences-v1',root_selected_input=selected_ref,rows=references,reference_only=True,automatic_promotions=0,family_ESS_not_estimated_from_reference_count=True)
p=D/'canonical-references-v1.json.gz';p.write_bytes(gzip.compress(json.dumps(raw,sort_keys=True,separators=(',',':')).encode(),mtime=0));reference_pin=pin(p)
card=dict(schema='Theory396TrajectoryModelCard-v1',status='EVALUATION-ONLY-NO-MODEL',raw_research_references=74,canonical_research_references=74,research_references_independent_training_samples=0,raw_episode_rows=42,canonical_episode_rows=21,duplicate_policy_companions=21,executed_action_contracts=3,executed_mathematical_families=2,canonical_action_steps=sum(bool(x['trajectory']['canonical_AST']['action'])for x in json.loads(gzip.decompress((D/'canonical-trajectories-v1.json.gz').read_bytes()))['rows']),training_ESS=0,training=False,learned_inference=False,return_conditioning=False,reinforcement_learning=False,readiness_gate=False,automatic_promotions=0,
 origin_classes=['root-adjudicated written reference only','conditioned symbolic-policy execution','exact hostile guard rejection','bounded missing/masked/version abstention'],reference_data=reference_pin,canonical_trajectories=ev['canonical_trajectories'],evaluation=evref,publication_qualification=qual,equal_checker_budget=policy_results,temporal_holdout=ev['temporal_holdout'],whole_lineage_holdout=ev['whole_lineage_holdout'],leakage_audit=ev['leakage_audit'],comparison_limit=ev['comparison_limit'],model_weights=None,large_artifacts=None,
 useful_partial_boundaries=['AF finite order calculations do not identify an original geometric core or physical state.','Hilbert spectral Gamma factor does not identify a physical trace.','Finite concurrent signed bar equation does not give original primitive single-recorder cells or Floer descent.'],
 successor_research_question='To measure actual search-order gains, construct and independently admit two distinct exact producers of the same typed AF-zeta target (for example direct-spectrum and meromorphic algorithms on their honest domains), then compare several eligible routes under equal checker budgets and whole-AF-family holdouts. This is a pending candidate plan, not an admitted service or a claim of available training data.',role_coupling='The evaluator also reviewed runtime candidates. Exposure and query design are declared; fresh blind halo is a separate role.')
cardref=save('model-card-v1.json',card)
manifest=save('manifest-v1.json',dict(schema='Theory396TrajectoryEvaluationManifest-v1',parent=pin(R/'campaign-code/theory395/trajectory/manifest-v1.json'),dataset=reference_pin,canonical_trajectories=ev['canonical_trajectories'],model_card=cardref,actual_evaluation=evref,publication_qualification=qual,ESS=0,readiness_gate=False,automatic_promotions=0,status='REFERENCE-AND-ACTUAL-TYPED-ENVIRONMENT-EVALUATION; NO-TRAINING'))
save('advisory-packet-v1.json',dict(schema='Theory396TrajectoryAdvisory-v1',status='PASS',role='Bounded verifier-constrained trajectory evaluator after independent runtime-review role',role_coupling_disclosed=True,root_adoption_required=True,automatic_promotions=0,manifest=manifest,evaluation=evref,publication_qualification=qual,reference_only_selected=selected_ref,readiness_gate=False,training_ESS=0,canonical_states=21,executed_families=2,policy_results={n:dict(allocated=21,used=12,unused=9,terminal_counts=r['terminal_counts'])for n,r in ev['policies'].items()},successor_question=card['successor_research_question'],substantive_effort_units=8,protected_paper_to_execution_units=0))
# Verify every manifest-like path/hash pair recursively across the produced metadata.
def walk(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():check({k:x[k]for k in ['path','bytes','sha256']})
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for name in ['advisory-packet-v1.json','manifest-v1.json','model-card-v1.json','publication-qualification-v1.json','scope-qualification-v1.json','evaluation-v1.json']:walk(read(D/name))
paths=[p for p in D.rglob('*')if p.is_file()and p.name!='seal-v1.json'and '__pycache__'not in p.parts]
save('seal-v1.json',dict(schema='Theory396TrajectorySeal-v1',automatic_promotions=0,files=[pin(p)for p in sorted(paths)]))
print(json.dumps(dict(status='PASS',manifest=manifest,packet=pin(D/'advisory-packet-v1.json'),qualification=qual)))
