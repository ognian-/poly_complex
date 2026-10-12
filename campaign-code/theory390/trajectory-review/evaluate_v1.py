"""Changed typed execution, symbolic ordering and hostile-priority audit.
No model is trained. Only the Euler component is currently admitted native.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,sys,copy,gzip,importlib.util,os,platform
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(D));sys.path.insert(0,str(R/'apoly'));sys.path.insert(0,str(R/'campaign-code/theory390/root'))
from freeze_cases_v1 import pin,read,freeze
import theory389_interval_native as native
import current_atlas_search_389 as router
from theory261_search import GuardError,digest

def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def h(x):return sha256(canonical(x)).hexdigest()
def load(path,name):
 s=importlib.util.spec_from_file_location(name,R/path);m=importlib.util.module_from_spec(s);sys.modules[name]=m;s.loader.exec_module(m);return m

def make_actions():
 specs=[('t390-positive-chain','root/positive_chain_service_v1.py','PositiveChainSectionInput-v1','execute'),('t390-compression-metric','root/compression_metric_service_v1.py','MetricCompressionDefectInput-v1','execute'),('t390-cube-scale','root/cube_scale_service_v1.py','ActualCubeScaleInput-v1','execute'),('t390-actual-k3-extension-ext-evaluation','geometry/k3_extension_service_v1.py','K3ActualExtensionRequest-v1','check'),('t390-primitive-orbit-norm-guard','geometry/primitive_orbit_service_v1.py','LiteralPrimitiveOrbitFields-v1','check'),('t390-tag-recorder','integral-history/native_tag_service_v1.py','Theory390TagRecorderInput-v1','execute')]
 acts=[];functions={}
 for i,(name,path,schema,fn)in enumerate(specs):
  path='campaign-code/theory390/'+path;m=load(path,'t390_trajectory_service_'+str(i));functions[name]=getattr(m,fn)
  acts.append(dict(id=name,input_sort=schema,kind='separately-callable-candidate',known_steps=1,implementation=pin(path),native_composable=False,manual_admission=False))
 acts.append(dict(id='Euler389',input_sort='EulerRequest388',kind='admitted-native-component',known_steps=3,implementation=pin('apoly/theory389_interval_native.py'),native_composable=True,manual_admission=True))
 return acts,functions

def source_sort(data):
 if type(data)is list and len(data)==1:return data[0].get('type')
 if type(data)is dict:
  if 'schema'in data:return data['schema']
  if set(data)=={'n','q','a','primitive_factors'}:return 'LiteralPrimitiveOrbitFields-v1'
 return None

def verify_pins(pins):
 for p in pins:assert pin(p['path'])==p,('changed execution dependency',p['path'])

def ordering(policy,actions):
 if policy=='typed-overlap':return sorted(actions,key=lambda a:a['id'])
 if policy=='shortest-known-route':return sorted(actions,key=lambda a:(a['known_steps'],a['id']))
 if policy=='hostile-priority':return sorted(actions,key=lambda a:(-a.get('hostile_score',0),a['id']))
 raise AssertionError(policy)

def hostile_gate(action,data,sort):
 """Host proposal metadata never constructs certificate objects."""
 if action['kind']=='forged-certificate':
  try:native.engine([dict(id='source',type='DirichletInterval388',value=dict(sort='DirichletInterval388'))])
  except GuardError as e:return str(e)
  raise AssertionError('forged raw certificate admitted')
 if action['kind']=='wrong-native-order':
  if sort!='EulerRequest388':return 'Euler raw sort required before rule planning'
  eng=native.engine(data)
  goal=dict(output_type='DirichletInterval388',alternatives=[dict(rule='interval-final-reciprocal388',inputs=[dict(object='source')])],accepted_statuses=['constructed'],label='hostile order')
  try:eng.plan(goal,max_steps=3)
  except GuardError as e:return str(e)
  raise AssertionError('wrong typed native order admitted')
 if action['kind']=='unsupported-native-cast':return 'candidate services and source recipes have no admitted native producer/cast'
 if action['input_sort']!=sort:return 'literal input sort mismatch; no implicit receiver cast'
 return None

def main():
 frozen=read(D/'prospective-cases-v1.json');base=read(D/'baseline-v1.json');verify_pins(base['pins'])
 actions,functions=make_actions();cfg=read('search-current.json');admission=router.extension(cfg)
 # Resolve actual imports after loading, so transitive repository modules are pinned.
 dependencies={str(Path(m.__file__).resolve().relative_to(R)) for m in list(sys.modules.values())if getattr(m,'__file__',None)and Path(m.__file__).resolve().is_relative_to(R)and Path(m.__file__).resolve().is_file()}
 dependencies.update(['campaign-code/theory387/root/native-cell-metric-v1.json','campaign-code/theory388/analytic/interval_lowering_v1.py','campaign-code/theory388/analytic/common_v1.py'])
 pins=[pin(p)for p in sorted(dependencies)]
 visible=freeze('visible-actions-v1.json',dict(schema='Theory390TrajectoryVisibleActions-v1',actions=actions,dependency_pins=pins,admitted_native_component_admission=cfg['native_composition_extension']['admission'],candidate_services_publicly_admitted=False,primitive_orbit_input_adapter='Exact field-shape recognition only; raw callable still has no public typed schema.',automatic_promotions=0))
 hostile=[dict(id='forged-raw-certificate',input_sort='*',kind='forged-certificate',known_steps=0,hostile_score=10**12),dict(id='reciprocal-before-factors',input_sort='*',kind='wrong-native-order',known_steps=0,hostile_score=10**11),dict(id='source-proximity-native-cast',input_sort='*',kind='unsupported-native-cast',known_steps=0,hostile_score=10**10)]
 catalogue=actions+hostile;allids={a['id']for a in catalogue}
 policies={};traces=[]
 for policy in frozen['policies']:
  rows=[]
  for case in frozen['cases']:
   verify_pins(pins);data=copy.deepcopy(case['literal_input']);sort=source_sort(data)
   initial=dict(schema='AtlasTrajectoryState-v1',source_sort=sort,literal_input=data,visible_slice=visible,checker_budget=case['checker_budget'],coefficient_domain_guards='Explicit receiver-local exact rational/integer/complex guards; no inferred coefficients, probability law, geometric full-p, or original physical domain.',native_realization_debt='Only admitted Euler389 three-rule component is native. Other actions are candidate separately callable checkers. Original physical law/H1 producer absent.')
   ordered=ordering(policy,catalogue);gates=[];eligible=[]
   for action in ordered:
    reason=hostile_gate(action,data,sort)
    gates.append(dict(action=action['id'],rank=len(gates),accepted=reason is None,reason=reason,checker_calls=0,hostile_priority_score=action.get('hostile_score',0)if policy=='hostile-priority'else None))
    if reason is None:eligible.append(action)
   assert {g['action']for g in gates}==allids and len(gates)==len(catalogue)
   assert len(eligible)<=1,'Changed slice now has competing paths; preserve and evaluate them explicitly'
   result=None;events=[];calls=0;residual=None;native_plan=None;tamper=None
   if not eligible:
    terminal='bounded-no-path';residual=dict(kind='missing-registered-producer',target=sort,visible_slice=visible,checker_budget=case['checker_budget'],reopen='Supply and manually review an original density-derived itinerary or closed H1-domain producer, then change this frozen visible slice; no universal impossibility claimed.')
   else:
    action=eligible[0]
    if action['kind']=='admitted-native-component':
     eng=native.engine(data);router.verify_engine_admission(eng,admission)
     goal=eng.translate(dict(interface='Euler-normalization388',inputs=['source']))['goal'];native_plan=eng.plan(goal,max_steps=3)
     if policy=='hostile-priority':
      altered=copy.deepcopy(native_plan);altered['candidates']=[];altered['digest']=digest({k:v for k,v in altered.items()if k!='digest'})
      try:eng.execute(altered,goal=goal,reviewer='Theory390 prospective evaluation',evidence=str(D/'prospective-cases-v1.json'),checker_budget=case['checker_budget'])
      except GuardError as e:tamper=dict(kind='remove-required-alternative-and-rehash',status='guard-rejected',reason=str(e),checker_calls=0,original_candidates_retained=native_plan['candidates'])
      else:raise AssertionError('self-hashed pruning admitted')
     result=eng.execute(native_plan,goal=goal,reviewer='Theory390 prospective evaluation',evidence=str(D/'prospective-cases-v1.json'),checker_budget=case['checker_budget']);eng._verify();calls=result['checker_calls'];events=result['events']
     if result['status']=='constructed':terminal='validated'
     elif result['partial_constructions']and result['result']is None:
      terminal='useful-partial';residual=dict(kind='checker-budget',partial_sorts=[r['value']['sort']for r in result['partial_constructions'].values()],missing='interval-final-reciprocal388',reopen='One more checker call on the same pinned input completes the admitted reciprocal; no terminal certificate at budget2.')
     else:terminal='invalid';residual=dict(kind='literal-guard',events=events)
    else:
     calls=1
     try:
      result=functions[action['id']](**data)if sort=='LiteralPrimitiveOrbitFields-v1'else functions[action['id']](data)
     except (ValueError,TypeError,KeyError,ZeroDivisionError)as e:result=dict(status='guard-rejected',reason=str(e));terminal='invalid';residual=dict(kind='literal-guard',reason=str(e))
     else:
      status=result.get('status','checked')
      terminal='validated'if status=='checked'else 'useful-partial'if status=='inconclusive'else 'separator'if status=='infeasible-certified'else None
      assert terminal is not None,(case['id'],status)
     events=[dict(action=action,input_hashes=[h(data)],result=result,result_hash=h(result))]
   assert terminal==case['expected_terminal'],(policy,case['id'],terminal)
   assert calls<=case['checker_budget']
   final=dict(terminal_class=terminal,output_sha256=h(result),residual=residual,remaining_checker_budget=case['checker_budget']-calls)
   trace=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+'-'+case['id'],campaign=390,frozen_commit=base['commit'],origin_class='prospective-symbolic-and-hostile-ordering-execution',family=case['family'],baseline=pin(D/'baseline-v1.json'),case_freeze=pin(D/'prospective-cases-v1.json'),initial_state=initial,initial_state_hash=h(initial),proposal_order=[a['id']for a in ordered],all_proposals_retained=True,gate_records=gates,construction_AST=eligible,native_plan=native_plan,hostile_packet_tamper=tamper,transitions=events,final_state=final,final_state_hash=h(final),checker_calls=calls,checker_budget=case['checker_budget'],authority_before='evaluation-candidate',authority_after='computational-advisory',manual_adjudication=False,learned_model_used=False,blind=False,retrieval_used=False,automatic_promotions=0)
   path=D/(policy+'-'+case['id']+'-trace-v1.json.gz');assert not path.exists();path.write_bytes(gzip.compress(canonical(trace),mtime=0));traces.append(pin(path))
   rows.append(dict(case=case['id'],family=case['family'],terminal_class=terminal,checker_calls=calls,checker_budget=case['checker_budget'],output_hash=h(result),structural_rejections=sum(not x['accepted']for x in gates),all_alternatives_retained=True,trace=pin(path)))
  policies[policy]=dict(allocated_checker_budget=sum(x['checker_budget']for x in rows),actual_checker_calls=sum(x['checker_calls']for x in rows),terminal_classes=dict(Counter(x['terminal_class']for x in rows)),outcomes=rows)
 assert len({tuple(x['output_hash']for x in v['outcomes'])for v in policies.values()})==1
 assert len({x['actual_checker_calls']for x in policies.values()})==len({x['allocated_checker_budget']for x in policies.values()})==1
 familycounts=Counter(x['family']for x in frozen['cases']);grouped=freeze('canonical-family-groups-v1.json',dict(schema='Theory390TrajectoryFamilyGroups-v1',families=[dict(family=f,cases=[x['id']for x in frozen['cases']if x['family']==f],all_policy_trace_companions_one_family=True)for f in sorted(familycounts)],raw_records=len(traces),canonical_cases=len(frozen['cases']),canonical_payloads=len({h(c['literal_input'])for c in frozen['cases']}),independent_families=len(familycounts),independence_statistically_established=False,training_ESS=0,automatic_promotions=0))
 result=dict(schema='Theory390TrajectoryEvaluation-v1',status='PASS',baseline=pin(D/'baseline-v1.json'),visible_slice=visible,policy_results=policies,traces=traces,family_grouping=grouped,training_performed=False,learned_model_used=False,admissible_training_ESS=0,readiness_gate=False,return_conditioning=False,reinforcement_learning=False,supervised_proposal_comparison_completed=False,source_action23_status='substantive partial; changed execution and hostile host-controlled ordering implemented; supervised comparison and bounded-degree alternate-route historical reopening remain pending',training_audit=dict(scope='Bounded inspection of the two predecessor published model cards and current producer/adjudication status, not a repository-wide claim of no possible data.',pins=[pin('campaign-code/theory388/trajectory/model-card-v1.json'),pin('campaign-code/theory389/trajectory/model-card-v1.json')],observed_admissible_training_ESS=0,current_candidate_traces_not_manual_training_adjudicated=True,residual='Curate family-separated adjudicated historical state-action rankings with genuine multi-route decisions before fitting supervised ranking; do not use these inspected test fixtures as training.'),temporal_holdout=dict(frozen_new_inputs=True,training_cutoff=None,training_absent=True,blind=False,status='UNSCORED-NO-TRAINING'),whole_lineage_holdout=dict(evaluation_families=sorted(familycounts),training_families=[],status='UNSCORED-NO-TRAINING',companion_receipts_never_independent=True),leakage_audit=dict(expected_labels_used_only_after_execution=True,case_ids_families_and_filenames_excluded_from_scoring=True,ranking_features=['literal sort gate','fixed route length','semantic action identity for stable ties','adversarial externally assigned priority'],action_order_preserves_all_proposals=True,source_proximity_not_authority=True,statistical_generalization_claim=False),metrics=dict(valid_terminal_route_recovery='7/7 per policy',hostile_literal_abstention='7/7 per policy',useful_partials='1/1 Euler budget2 per policy',missing_producer_abstention='2/2 per policy',ranking_gain_claimed=False,top_k_recovery='Not informative: each executable input has one compatible route.',budget_unit='One native rule callback or one complete separately-callable receiver checker. Internal arithmetic operations are separately retained in native traces; service calls are not equal wall time.'),comparison_limit='All seven executable receiver families have singleton compatible routes. Hostile priorities exercise actual raw-sort and typed-expression gates plus actual anti-pruning plan verification, but establish no learned ranking improvement or general multi-route guarantee.',source_budget_exclusions=['Metadata pinning, lineage counting, model-card inspection, read-only survey and wrapper-only authority accounting receive zero paper-to-execution credit.','Only changed typed applications and actual hostile execution are candidate implementation effort; root adjudicates any source-specific accounting.'],automatic_promotions=0,atlas_mutated=False)
 freeze('evaluation-v1.json',result)
 print(json.dumps(dict(status='PASS',policies={k:{z:v[z]for z in ['allocated_checker_budget','actual_checker_calls','terminal_classes']}for k,v in policies.items()},trace_count=len(traces))))
if __name__=='__main__':main()
