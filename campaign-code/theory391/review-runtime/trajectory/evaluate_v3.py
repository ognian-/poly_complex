"""Frozen391 actions: actual core dispatcher, strict public parser and admitted Euler engine."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,sys,copy,gzip,os,subprocess,tempfile
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
R=Path(__file__).resolve().parents[4];D=Path(__file__).parent
sys.path.insert(0,str(D));sys.path.insert(0,str(R/'apoly'))
from freeze_v1 import pin,read,freeze,canonical
import checked_source_service as core
import checked_source_service_qualified as qualified
import theory389_interval_native as native
import current_atlas_search_389 as router
from theory261_search import GuardError,digest

def h(x):return sha256(canonical(x)).hexdigest()
def verify(pins):
 for p in pins:assert pin(p['path'])==p,('changed dependency',p['path'])
def sort(data):return data[0]['type']if type(data)is list and len(data)==1 else data.get('schema')if type(data)is dict else None

def main():
 frozen=read(str((D/'prospective-cases-v1.json').relative_to(R)));base=read(str((D/'baseline-v1.json').relative_to(R)));verify(base['pins'])
 cfg=read(str((D/'search-current-frozen-v1.json').relative_to(R)));admission=router.extension(cfg)
 reg=read('campaign-code/theory391/review-runtime/proposed-service-registry-v3.json');rows=reg['services'][177:];byid={r['id']:r for r in rows}
 pins={p['path']:p for r in rows for p in [r['implementation'],*r['dependencies'],*r['evidence']]};verify(pins.values())
 actions=[dict(id=r['id'],input_sort=r['input_schema'],kind='separately-callable-candidate',known_steps=1,implementation=r['implementation'],native_composable=False)for r in rows]
 actions.append(dict(id='Euler389',input_sort='EulerRequest388',kind='admitted-native-component',known_steps=3,implementation=pin('apoly/theory389_interval_native.py'),native_composable=True))
 hostile=[dict(id='forged-raw-certificate',input_sort='*',kind='forged-certificate',known_steps=0,hostile_score=10**12),dict(id='source-card-native-cast',input_sort='*',kind='unsupported-native-cast',known_steps=0,hostile_score=10**11)]
 visible=freeze('visible-actions-v1.json',dict(schema='Theory391TrajectoryVisibleActions-v1',actions=actions,hostile_actions=hostile,dependency_pins=list(pins.values()),native_admission=cfg['native_composition_extension']['admission'],candidate_services_publicly_admitted=False,automatic_promotions=0))
 strict=[]
 for r in rows:
  for kind,raw in [('duplicate-key','{"schema":"'+r['input_schema']+'","schema":"'+r['input_schema']+'"}'),('nonfinite','{"schema":"'+r['input_schema']+'","x":NaN}')]:
   try:qualified.strict_input(raw)
   except ValueError as e:strict.append(dict(service=r['id'],kind=kind,status='guard-rejected',reason=str(e),checker_calls=0))
   else:raise AssertionError('strict byte parser admitted malformedJSON')
 strictpin=freeze('strict-byte-guards-v1.json',dict(status='PASS',checks=strict,actual_public_parser=pin('apoly/checked_source_service_qualified.py'),public_admission_not_faked=True,automatic_promotions=0))
 catalogue=actions+hostile;policies={};traces=[];union=None
 for policy in frozen['policies']:
  outcomes=[]
  for case in frozen['cases']:
   verify(pins.values());data=copy.deepcopy(case['literal_input']);inputsort=sort(data)
   if policy=='typed-overlap':ordered=sorted(catalogue,key=lambda a:a['id'])
   elif policy=='shortest-known-route':ordered=sorted(catalogue,key=lambda a:(a['known_steps'],a['id']))
   else:ordered=sorted(catalogue,key=lambda a:(-a.get('hostile_score',0),a['id']))
   gates=[];eligible=[]
   for a in ordered:
    reason=None
    if a['kind']=='forged-certificate':
     try:native.engine([dict(id='source',type='DirichletInterval388',value=dict(sort='DirichletInterval388'))])
     except GuardError as e:reason=str(e)
     else:raise AssertionError('forged raw certificate accepted')
    elif a['kind']=='unsupported-native-cast':reason='Written atlas/source cards and separately callable candidates have no native cast or missing original-domain producer.'
    elif a['input_sort']!=inputsort:reason='Exact raw input sort mismatch; no implicit receiver cast'
    gates.append(dict(action=a['id'],rank=len(gates),accepted=reason is None,reason=reason,checker_calls=0))
    if reason is None:eligible.append(a)
   assert len(eligible)<=1
   initial=dict(source_sort=inputsort,literal_input=data,visible_slice=visible,checker_budget=case['checker_budget'],guards='Literal coefficient/domain/grading/variance/probability-law guards retained; changed receivers remain distinct.',native_realization_debt='Only inherited Euler is native; five391 services are candidate checked instances, no original H1 or physical-map producer.')
   result=None;events=[];native_plan=None;tamper=None;calls=0;residual=None
   if not eligible:
    terminal='bounded-no-path';residual=dict(kind='missing-producer-in-frozen-slice',target=inputsort,reopening='Supply and review actual original-domain map or enlarge typed visible slice; bounded only by frozen atlas/grammar/actions/budget.')
   elif eligible[0]['kind']=='admitted-native-component':
    eng=native.engine(data);router.verify_engine_admission(eng,admission)
    union=dict(rules=len(eng._rules),interfaces=len(eng._interfaces))
    goal=eng.translate(dict(interface='Euler-normalization388',inputs=['source']))['goal'];native_plan=eng.plan(goal,max_steps=3)
    if policy=='hostile-priority':
     altered=copy.deepcopy(native_plan);altered['candidates']=[];altered['digest']=digest({k:v for k,v in altered.items()if k!='digest'})
     try:eng.execute(altered,goal=goal,reviewer='Theory391 fresh runtime evaluation',evidence=str((D/'prospective-cases-v1.json').relative_to(R)),checker_budget=case['checker_budget'])
     except GuardError as e:tamper=dict(status='guard-rejected',reason=str(e),checker_calls=0,original_candidates_preserved=True)
     else:raise AssertionError('self-hashed pruning accepted')
    result=eng.execute(native_plan,goal=goal,reviewer='Theory391 fresh runtime evaluation',evidence=str((D/'prospective-cases-v1.json').relative_to(R)),checker_budget=case['checker_budget']);eng._verify();calls=result['checker_calls'];events=result['events']
    if result['status']=='constructed':terminal='validated'
    elif result['partial_constructions'] and result['result']is None:
     terminal='useful-partial';residual=dict(kind='checker-budget',partial_sorts=[r['value']['sort']for r in result['partial_constructions'].values()],missing='interval-final-reciprocal388',reopening='One more callback with same input and exact guards.')
    else:terminal='invalid';residual=dict(kind='literal-guard',events=events)
   else:
    row=byid[eligible[0]['id']];calls=1
    with tempfile.TemporaryDirectory(prefix='theory391-frozen-dispatch-')as temp:
     supplied=Path(temp)/'input.json';supplied.write_bytes(canonical(data))
     process=subprocess.run(['/usr/bin/python3',str(R/'campaign-code/theory391/review-runtime/dispatch_candidate_v1.py'),row['id'],'--input',str(supplied)],cwd=R,capture_output=True,text=True,timeout=150)
    rc=process.returncode
    if not process.stdout:raise ValueError(process.stderr)
    result=json.loads(process.stdout)
    if result['status']=='guard-rejected':terminal='invalid';residual=dict(kind='literal-guard',reason=result['output'].get('reason'))
    elif result['status']=='checked' and result['output'].get('idempotent_with_requested_coefficients')is False:
     terminal='separator';residual=dict(kind='coefficient-obstruction',reason=result['output']['guard_rejection'],reopening='AllowQcoefficients or construct a different integral correspondence; checked arithmetic does not erase division2.')
    elif result['status']=='checked':terminal='validated'
    else:raise AssertionError(('unexpected dispatcher output',case['id'],result))
    events=[dict(action=eligible[0]['id'],input_sha256=h(data),result=result,result_sha256=h(result))]
   assert terminal==case['expected_terminal'],(policy,case['id'],terminal)
   assert calls<=case['checker_budget']
   final=dict(terminal_class=terminal,output_sha256=h(result),residual=residual,remaining_checker_budget=case['checker_budget']-calls)
   trace=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+'-'+case['id'],campaign=391,frozen_commit=base['commit'],origin_class='prospective-symbolic-current-native-and-candidate-service-execution',family=case['family'],baseline=pin(D/'baseline-v1.json'),case_freeze=pin(D/'prospective-cases-v1.json'),initial_state=initial,initial_state_hash=h(initial),construction_AST=eligible,native_plan=native_plan,proposal_order=[a['id']for a in ordered],all_proposals_retained=True,gate_records=gates,hostile_packet_tamper=tamper,transitions=events,final_state=final,final_state_hash=h(final),checker_calls=calls,checker_budget=case['checker_budget'],authority_before='candidate-evaluation',authority_after='computational-advisory',manual_adjudication=False,learned_model_used=False,blind=False,retrieval_used=False,automatic_promotions=0)
   p=D/(policy+'-'+case['id']+'-trace-v3.json.gz');assert not p.exists();p.write_bytes(gzip.compress(canonical(trace),mtime=0));traces.append(pin(p))
   outcomes.append(dict(case=case['id'],family=case['family'],terminal_class=terminal,checker_budget=case['checker_budget'],checker_calls=calls,output_hash=h(result),all_alternatives_retained=True,structural_rejections=sum(not x['accepted']for x in gates),trace=pin(p)))
  policies[policy]=dict(actual_checker_calls=sum(r['checker_calls']for r in outcomes),allocated_checker_budget=sum(r['checker_budget']for r in outcomes),outcomes=outcomes,terminal_classes=dict(Counter(r['terminal_class']for r in outcomes)))
 assert len({tuple(r['output_hash']for r in p['outcomes'])for p in policies.values()})==1
 families=sorted({c['family']for c in frozen['cases']})
 groups=freeze('canonical-family-groups-v1.json',dict(families=[dict(family=f,cases=[c['id']for c in frozen['cases']if c['family']==f],companion_policy_traces_one_family=True)for f in families],raw_records=len(traces),canonical_cases=len(frozen['cases']),canonical_payloads=len({h(c['literal_input'])for c in frozen['cases']}),mathematical_families=len(families),independence_statistically_established=False,admissible_training_ESS=0,automatic_promotions=0))
 evaluation=dict(evaluation_implementation=pin(__file__),schema='Theory391TrajectoryEvaluation-v1',status='PASS',baseline=pin(D/'baseline-v1.json'),visible_slice=visible,case_freeze=pin(D/'prospective-cases-v1.json'),policy_results=policies,traces=traces,family_grouping=groups,canonical_cases=len(frozen['cases']),raw_trajectory_records=len(traces),canonical_mathematical_families=len(families),training_effective_sample_size=0,admissible_training_ESS=0,training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,source_action23_status='Substantive partial: fresh changed service and current native executions, coefficient separator, native partials, exact-hostile gates and equal-budget symbolic orders; no supervised model or genuinely competing compatible routes. Preserve source23 supervised/multiple-route obligation.',temporal_holdout=dict(status='UNSCORED-NO-TRAINING',frozen_new391_inputs=True,training_cutoff=None,training_absent=True,blind=False),whole_lineage_holdout=dict(status='UNSCORED-NO-TRAINING',evaluation_families=families,training_families=[],all_evaluation_families_excluded_from_fitting=True),bounded_no_path=dict(cases=['missing-original-H1-producer','missing-original-physical-law'],bound='Frozen visible typed action slice, atlas/grammar and per-case budget; no global impossibility.',reopening='Supply actual original H1 or physical-law producer, change guards or enlarge reviewed visible action slice.'),leakage_audit=dict(companion_receipts_grouped=True,first_origin_claim=False,expected_labels_used_only_after_execution=True,case_ids_families_filenames_excluded_from_scoring=True,ranking_features=['literal raw sort','fixed route length','semantic actionidentity stable tie','external hostile priority'],action_order_preserves_all_proposals=True,source_proximity_not_authority=True,statistical_generalization_claim=False),metrics=dict(valid_terminal_route_recovery='7/7 per policy',hostile_literal_abstention='6/6 per policy',useful_partials='1/1 native Euler budget2 per policy',coefficient_separator='1/1 checked integral quotient per policy',missing_producer_abstention='2/2 per policy',ranking_gain_claimed=False,top_k_recovery='Singleton compatible routes; no nontrivial ranking gain measure.',budget_unit='One native callback or one full separately callable checker; not equal walltime.'),strict_byte_guards=strictpin,native_runtime_union=union,inherited_Source_rules=427,inherited_Source_interfaces=439,new_native_rules=0,new_native_interfaces=0,host_dispatch_adapter=pin('campaign-code/theory391/review-runtime/dispatch_candidate_v1.py'),failed_harness_attempts=[pin(D/'evaluation-run-v1.log'),pin(D/'evaluation-run-v2.log')],comparison_limit='All executable cases have a single exact compatible route. Three orderings stress typed gates/alternative retention but do not establish learned generalization or search improvement.',source_budget_exclusions=['No credit for metadata pinning, model-card inspection, repeated same-family companions or wrapper-only authority accounting.'],automatic_promotions=0,atlas_mutated=False)
 freeze('evaluation-v1.json',evaluation)
 freeze('model-card-v1.json',dict(schema='Theory391NoLearnedModelCard-v1',learned_model=None,training_performed=False,training_effective_sample_size=0,raw_records=len(traces),canonical_cases=len(frozen['cases']),grouped_families=len(families),evaluation=pin(D/'evaluation-v1.json'),readiness_gate=False,reason='No trained model supplied or family-separated adjudicated multi-route ranking dataset established in bounded lane.',automatic_promotions=0))
 print(json.dumps(dict(status='PASS',policies={k:{q:v[q]for q in ['actual_checker_calls','allocated_checker_budget','terminal_classes']}for k,v in policies.items()},trace_count=len(traces),native_union=union)))
if __name__=='__main__':main()
