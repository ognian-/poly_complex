"""Execute two cheap proposal policies against the actual admitted V2 dispatcher."""
from runtime_common_v1 import *
from collections import Counter
from concurrent.futures import ThreadPoolExecutor,as_completed
import argparse,re

_actual_invoke=invoke
def invoke(label,cmd,timeout=350):
 label=label+'-literal-v2' if label.startswith('t386-gamma--') else label
 process_path=HERE/'public-installation'/(label+'-process.json')
 if process_path.exists():
  p=read(process_path);assert p['command']==cmd
  for field in ('stdout','stderr'):assert pin(p[field]['path'])==p[field]
  raw=(ROOT/p['stdout']['path']).read_text() or (ROOT/p['stderr']['path']).read_text()
  return p['exit_code'],json.loads(raw),pin(process_path)
 return _actual_invoke(label,cmd,timeout)

def terminal(envelope):
 if envelope['status'] in ('guard-rejected','rejected','execution-failed'):return 'invalid'
 out=envelope['output'];status=str(out.get('status','')).lower()
 if 'stop' in status or status=='no-certificate' or out.get('Hessian_sign')=='unresolved':return 'useful-partial'
 nested=out.get('actual_planner_execution',{})
 if nested.get('status')=='no-certificate':return 'useful-partial'
 return 'validated'

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);a=ap.parse_args()
 q=read(HERE/'case-freeze-v2.json');assert q['configuration']==pin(a.config)
 reg=read(q['registry']);old=read(q['inherited_registry']);assert reg['services'][:len(old['services'])]==old['services']
 rows={r['id']:r for r in reg['services']};new=[r for r in reg['services'] if r['id'] in GROUPS]
 analytic={r['service_id']:r for r in read('campaign-code/theory386/review-analytic/reviewed-service-contracts-v1.json')['services']}
 refs=[q['configuration'],q['registry'],q['root_admission'],pin(DISPATCHER)]
 dependencies={p['path']:p for r in new for p in [r['implementation'],*r['dependencies'],*r['evidence']]}
 for p in dependencies.values():assert pin(p['path'])==p,p
 env=write('trajectory/environment-v1.json',dict(schema='Theory386RuntimeEnvironment-v1',services=new,distinct_dependency_count=len(dependencies),all_dependency_pins_verified=True,authority='Bounded separately callable instances, no native construction',automatic_promotions=0))
 freeze=write('trajectory/frozen-v3.json',dict(schema='Theory386CanonicalTrajectoryFreeze-v1',question_freeze=pin(HERE/'case-freeze-v2.json'),configuration=q['configuration'],registry=q['registry'],root_admission=q['root_admission'],dispatcher=pin(DISPATCHER),evaluator=pin(Path(__file__)),atlas=q['atlas'],grammar=q['grammar'],coordinates=q['coordinates'],benchmark=pin(HERE.parent/'blind/seal-v1.json'),environment=env,automatic_promotions=0))
 base=[sys.executable,DISPATCHER,'--config',a.config]
 rc,discovery,proc=invoke('discovery-all',base+['list']);assert rc==0 and len(discovery['matches'])==len(reg['services'])
 assert {r['id'] for r in discovery['matches']}==set(rows)
 write('discovery-v1.json',dict(status='PASS',process=proc,services=len(rows),qualified_service_ids=[r['id'] for r in discovery['matches'] if 'current_receiver_qualification' in r],automatic_promotions=0))
 def episode(case,policy):
  supplied=read(case['input']);schema=supplied['schema'];tokens=set(re.findall('[a-z]+',case['question'].lower()))
  rank=sorted(q['families'],key=(lambda f:(f['input_schema']!=schema,f['id'])) if policy=='typed-schema-then-id' else (lambda f:(-len(tokens&set(re.findall('[a-z]+',f['description'].lower()))),f['id'])))
  state=dict(input_schema=schema,input_sha256=digest(supplied),visible_slice=sorted(GROUPS),remaining_checker_budget=1,atlas_sha256=q['atlas']['sha256'],grammar_sha256=q['grammar']['sha256'],automatic_promotions=0)
  initial=dict(state);trace=[];output=None;selected=None;calls=0;nested=0
  for f in rank:
   before=digest(state);action=dict(kind='invoke-checked-instance',service=f['id'],input_sha256=digest(supplied))
   if f['input_schema']!=schema:
    trace.append(dict(action=action,state_before=before,state_after=before,guard='exact input schema',feedback='typed-schema-rejected',checker_calls=0));continue
   selected=f['id'];cmd=base+['execute',selected,'--input',case['input']['path']]
   rc,envelope,process=invoke(case['id']+'--'+policy,cmd,rows[selected]['timeout_seconds']+60)
   assert envelope is not None,(case,rc,process)
   assert envelope['automatic_promotions']==0,(case,envelope)
   assert envelope.get('atlas_mutated',False) is False and envelope.get('native_source_port',False) is False
   assert envelope.get('geometry_or_unsupplied_receiver_inferred',False) is False
   if case['role']=='hostile':assert rc==2 and envelope['status'] in ('guard-rejected','rejected'),(case,envelope)
   else:assert rc==0 and envelope['status'] in ('checked','checked-partial'),(case,envelope)
   output=envelope.get('output',envelope);outcome=terminal(envelope);calls=1
   if selected in analytic and case['role'] in ('positive','changed','hostile'):
    assert payload(output)==payload(read(analytic[selected][case['role']+'_output'])),(case['id'],'public output differs from independent reviewed fixture')
   if case['expected_terminal']=='useful-partial':assert outcome=='useful-partial',(case,output)
   nested=output.get('actual_planner_execution',{}).get('checker_calls',0)
   state.update(remaining_checker_budget=0,feedback_sha256=digest(payload(output)),residual='Only supplied finite receiver checked; broader original construction and native realization remain open')
   trace.append(dict(action=action,state_before=before,state_after=digest(state),guard='admitted receiver and exact finite guards',feedback=outcome,checker_calls=1,nested_checker_calls=nested,process=process));break
  if output is None:
   assert case['service'] is None or case['role']=='hostile'
   outcome='bounded-no-path';output=dict(status=outcome,scope='Frozen 21-service slice, pinned baseline atlas and grammar, no model, one outer checker budget',residual='No action accepts this literal schema; native H1 producer remains missing for its dedicated question',reopen_on=['Actual rational geometric H1 maps','New compatible admitted native constructor'])
  return dict(schema='AtlasTrajectory-v1',trajectory_id=case['id']+'/'+policy,campaign=386,frozen_commit=q['repository_commit'],canonical_family=case['canonical_family'],origin_class='conditioned-independent-runtime-review',freeze=freeze,input=case['input'],supplied_input=supplied,source_typed_interface={'schema':schema},target_typed_interface={'schema':rows[selected]['output_schema'] if selected else 'UnavailableNativeGeometricSource-v1'},initial_state=initial,construction_AST={'kind':'bounded-checked-service-selection','children':[t['action'] for t in trace]},dependency_partial_order=[[i,i+1] for i in range(len(trace)-1)],trace=trace,atlas=q['atlas'],grammar=q['grammar'],coordinates=q['coordinates'],benchmark=pin(HERE.parent/'blind/seal-v1.json'),environment=env,proposal_policy=policy,proposal_order=[f['id'] for f in rank],compatible_action_rank=next((i+1 for i,f in enumerate(rank) if f['input_schema']==schema),None),checker_calls=calls,nested_checker_calls=nested,checker_budget=1,terminal_class=outcome,feedback=output,residual_AST={'kind':'receiver-local-result','scope':'supplied instance only','full_parent_closed':False},canonical_execution_sha256=digest(dict(input=supplied,service=selected,feedback=payload(output))),authority_before='root-admitted checked service',authority_after='unchanged runtime advisory',blindness=False,retrieval=False,learned_model=False,training=False,expected_outcome_used_only_after_execution=True,manual_decision={'root_admission':q['root_admission'],'runtime_advisory_only':True},hostile_abstention=case['role'].startswith('hostile') and outcome in ('invalid','bounded-no-path'),automatic_promotions=0)
 traces=[]
 with ThreadPoolExecutor(max_workers=2) as pool:
  jobs=[pool.submit(episode,c,p) for c in q['cases'] for p in q['policies']]
  for f in as_completed(jobs):
   t=f.result();traces.append(t);print(json.dumps(dict(case=t['trajectory_id'],terminal=t['terminal_class'])),flush=True)
 traces.sort(key=lambda t:t['trajectory_id']);quotient=Counter(t['canonical_execution_sha256'] for t in traces)
 assert all(n%2==0 for n in quotient.values()),quotient
 for ref in refs+list(dependencies.values()):assert pin(ref['path'])==ref
 path=HERE/'trajectory/trajectories-v1.jsonl';assert not path.exists();path.write_text(''.join(json.dumps(t,sort_keys=True)+'\n' for t in traces))
 metrics={}
 for policy in q['policies']:
  rr=[t for t in traces if t['proposal_policy']==policy];matched=[t for t in rr if t['compatible_action_rank'] is not None]
  metrics[policy]=dict(questions=len(rr),checker_budget_per_question=1,checker_calls=sum(t['checker_calls'] for t in rr),nested_checker_calls=sum(t['nested_checker_calls'] for t in rr),terminal_classes=dict(Counter(t['terminal_class'] for t in rr)),hostile_abstentions=sum(t['hostile_abstention'] for t in rr),useful_partials=sum(t['terminal_class']=='useful-partial' for t in rr),complete_checked_instance_routes=sum(t['terminal_class']=='validated' for t in rr),top_k_compatible_action_recovery={str(k):sum(t['compatible_action_rank']<=k for t in matched) for k in (1,2,21)},proposal_expansions=sum(len(t['trace']) for t in rr),calls_to_first_useful_result=1,guard_retention='All hostile typed inputs rejected; missing native producer abstained; partials retain missing conclusions')
 evaluation=dict(schema='Theory386FreshTrajectoryEvaluation-v3',evaluator_correction='V1 incorrectly asserted every pre-checker typed abstention was the dedicated missing-H1 case; v2 preserves all actual completed process receipts and recognizes schema-invalid hostile abstention. V3 additionally preserves exact pinned Gamma input bytes after v1 review pretty printing exceeded the byte budget. Only those transport-affected cases are rerun; authority unchanged.',status='PASS',freeze=freeze,trajectories=pin(path),policy_results=metrics,raw_case_count=len(q['cases']),raw_trace_count=len(traces),canonical_execution_count=len(quotient),canonical_mathematical_families=len(set(v[0] for v in GROUPS.values())),distinct_missing_producer_control_families=1,service_interfaces=len(new),duplicate_quotient_sizes=sorted(quotient.values()),family_groups={k:v[0] for k,v in GROUPS.items()},training_effective_sample_size=0,training_performed=False,learned_model_used=False,reinforcement_readiness=False,readiness_reason='No trained model or independently held out gain; no sample-size inflation from companions',temporal_holdout={'status':'UNSCORED','reason':'No trained policy exists; current conditioned cases are not blind generalization data'},whole_lineage_holdout={'status':'UNSCORED','reason':'Conservative full-family groups declared for future holdouts, no learned model'},leakage_audit={'status':'PASS-DECLARED-VISIBILITY','ranking_features':['literal input schema','question tokens','service semantic description','stable identity tie-break'],'excluded_features':['expected outcome','case role','proof text','successor decisions','source path','work number'],'expected_outcome_used_only_after_execution':True,'input_role_never_used_for_ranking':True,'no_test_independence_claim':True,'canonicalization':'Quotient JSON ordering, file addresses, declared elapsed_seconds instrumentation and repeated policy executions; companion cases grouped by mathematical family'},ranking_gain_claimed=False,comparison_limit='Unique schemas make this a deterministic execution/guard audit; equal outer budgets and counted nested calls, no learned ranking advantage claimed',bounded_no_path={'scope':'Frozen 21-service visible slice and original baseline atlas/grammar; one outer checker budget','reopen_on':['Actual geometric H1 producer','New admitted compatible constructor']},automatic_promotions=0)
 write('trajectory/evaluation-v1.json',evaluation)
 write('service-checks-v1.json',dict(schema='Theory386RuntimeServiceChecks-v1',status='PASS',new_services=len(new),total_services=len(rows),inherited_records_unchanged=len(old['services']),actual_public_invocations=1+sum(t['checker_calls'] for t in traces),all_positive_changed_hostile_pass=True,dependencies_verified=list(dependencies.values()),trajectory_evaluation=pin(HERE/'trajectory/evaluation-v1.json'),automatic_promotions=0))
 print(json.dumps(dict(status='PASS',invocations=sum(t['checker_calls'] for t in traces),canonical_cases=len(quotient))))
if __name__=='__main__':main()
