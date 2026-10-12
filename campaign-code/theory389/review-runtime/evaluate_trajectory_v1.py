"""Prospective frozen evaluation of two cheap symbolic policies; no training."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import sys,json,gzip,copy,os
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(Path(__file__).parent))
from prepare_review_v1 import read,pin,freeze,D
import theory389_interval_native as native
import current_atlas_search_389 as router
import checked_source_service as core
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
def h(value):return sha256(core.canonical(value)).hexdigest()
def main():
 frozen=read(D/'trajectory/prospective-cases-v1.json');cases=frozen['cases']
 rows={r['id']:r for r in read(D/'proposed-registry-v1.json')['services'][155:]}
 admission=router.extension(read('campaign-code/theory389/root/native-probes/configuration-v1.json'))
 expected_goal=read('campaign-code/theory389/root/native-probes/positive-goal-v1.json')
 # A literal schema controls the action, never the expected terminal label.
 actions={r['input_schema']:dict(kind='checked-service',identity=r['id'],steps=1)for r in rows.values()}
 actions['EulerRequest388']=dict(kind='native-component',identity='Euler389',steps=3)
 policies={};output_hashes={};tracepins=[]
 for policy in frozen['policies']:
  outcomes=[]
  for case in cases:
   data=copy.deepcopy(case['literal_input'])
   schema=data[0]['type']if type(data)is list and len(data)==1 else data.get('schema')if type(data)is dict else None
   candidates=[a for s,a in actions.items()if s==schema]
   if policy=='typed-overlap':ordered=sorted(candidates,key=lambda a:a['identity'])
   elif policy=='shortest-known-route':ordered=sorted(candidates,key=lambda a:(a['steps'],a['identity']))
   else:raise AssertionError('unfrozen policy')
   state=dict(schema='AtlasTrajectoryState-v1',source_schema=schema,literal_input_sha256=h(data),target=case['route'],visible_actions=actions,checker_budget=case['checker_budget'],coefficient_domain_branch_guards='Exact raw Euler rational strings and grid; literal Q chain grading/metric; supplied independent carry law; receiver-local guards retained.',native_realization_debt='Only Euler actions are native component rules. Services are separately callable. Physical itinerary has no producer.')
   records=[];calls=0;output=None;residual=None
   if not ordered:
    terminal='bounded-no-path';residual=dict(kind='missing-producer',target=case['route'],reopen='Supply and independently review an actual physical itinerary law adapter, then extend the frozen visible action slice.')
   else:
    action=ordered[0]
    if action['kind']=='native-component':
     engine=native.engine(data);router.verify_engine_admission(engine,admission)
     translation=engine.translate(dict(interface='Euler-normalization388',inputs=['source']))
     plan=engine.plan(translation['goal'],max_steps=3)
     result=engine.execute(plan,goal=expected_goal,reviewer='Theory389-prospective-evaluation',evidence=str(D/'trajectory/prospective-cases-v1.json'),checker_budget=case['checker_budget'])
     engine._verify();calls=result['checker_calls'];output=result
     records=[dict(action=e['step'],input_hashes=e['input_hashes'],result_hash=e['result_hash'],result=e['result'])for e in result['events']]
     if result['status']=='constructed':terminal='validated'
     elif result['partial_constructions'] and result['result']is None:
      terminal='useful-partial';residual=dict(kind='checker-budget',missing_rule='interval-final-reciprocal388',remaining_checker_calls=1,partial_sorts=[r['value']['sort']for r in result['partial_constructions'].values()],no_terminal_certificate=True)
     else:terminal='invalid';residual=dict(kind='literal-guard',events=result['events'])
    else:
     row=rows[action['identity']]
     result,code=core.execute(row,data);calls=1;output=result
     records=[dict(action=action,input_hashes=[h(data)],result_hash=h(result),result=result)]
     if result['status']=='checked':terminal='validated'
     elif result['status']=='guard-rejected':terminal='invalid';residual=dict(kind='literal-guard',reason=result['output']['reason'])
     else:raise AssertionError((case['id'],result['status']))
   assert calls<=case['checker_budget'] and terminal==case['expected_terminal'],(policy,case['id'],terminal)
   end=dict(terminal_class=terminal,output_sha256=h(output),residual=residual,remaining_checker_budget=case['checker_budget']-calls)
   trajectory=dict(schema='AtlasTrajectory-v1',id=policy+'-'+case['id'],campaign=389,frozen_commit=read(D/'baseline-v1.json')['commit'],origin_class='prospective-symbolic-evaluation',family=case['family'],version_pins=pin(D/'baseline-v1.json'),case_freeze=pin(D/'trajectory/prospective-cases-v1.json'),construction_AST=ordered[0]if ordered else None,initial_state=state,initial_state_hash=h(state),transitions=records,final_state=end,final_state_hash=h(end),checker_calls=calls,checker_budget=case['checker_budget'],authority_before='evaluation-candidate',authority_after='computational-advisory',manual_mathematical_admission=False,blindness=False,retrieval_used=False,learned_model_used=False,automatic_promotions=0)
   p=R/D/'trajectory'/f'{policy}-{case["id"]}-trace-v1.json.gz';assert not p.exists();p.write_bytes(gzip.compress(core.canonical(trajectory),mtime=0));tracepins.append(pin(p))
   outcomes.append(dict(case=case['id'],family=case['family'],terminal_class=terminal,checker_calls=calls,checker_budget=case['checker_budget'],output_hash=h(output),trace=pin(p)))
  counts=Counter(o['terminal_class']for o in outcomes)
  policies[policy]=dict(allocated_checker_budget=sum(o['checker_budget']for o in outcomes),actual_checker_calls=sum(o['checker_calls']for o in outcomes),terminal_classes=dict(counts),validated=counts['validated'],useful_partials=counts['useful-partial'],hostile_abstentions=counts['invalid'],hostile_cases=4,bounded_no_path=counts['bounded-no-path'],complete_route_recovery='4/4 executable valid terminal requests; partial request intentionally budget2',guard_retention='4/4 hostile literal guards reject',outcomes=outcomes)
  output_hashes[policy]=[o['output_hash']for o in outcomes]
 assert len(set(tuple(v)for v in output_hashes.values()))==1,'same-input deterministic policies differ'
 assert len({p['actual_checker_calls']for p in policies.values()})==1 and len({p['allocated_checker_budget']for p in policies.values()})==1
 result=dict(schema='Theory389AtlasTrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,training_effective_sample_size=0,raw_trajectory_records=len(tracepins),canonical_cases=len(cases),canonical_mathematical_families=5,executable_mathematical_families=4,reference_only_missing_producer_families=1,policy_results=policies,
  temporal_holdout=dict(freeze=pin(D/'trajectory/prospective-cases-v1.json'),baseline=pin(D/'baseline-v1.json'),new_changed_inputs=True,training_cutoff=None,training_absent=True,blind=False,claim='Prospective temporal evaluation relative to the frozen pre-test suite; no learned temporal generalization claim.'),
  whole_lineage_holdout=dict(families=sorted({c['family']for c in cases}),training_members=0,evaluation_only=True,claim='Every mathematical family is excluded from training because no training exists; this is not evidence of cross-lineage generalization.'),
  leakage_audit=dict(companion_receipts_grouped=True,unit='mathematical family',policies_share_cases=True,expected_labels_used_for_scoring=False,case_id_and_family_used_for_scoring=False,action_features=['literal input schema','reviewed action type','known route length'],first_origin_claim=False,blind_evaluation=False,implementation_and_expected_labels_visible_to_reviewer=True,no_independent_examples_from_duplicate_receipts=True),
  useful_partial_constructions=dict(count_per_policy={p:r['useful_partials']for p,r in policies.items()},case='euler-partial-two',actual_sorts=['SharedEulerFactors388','BetaInterval388'],terminal_reciprocal_present=False,checker_calls=2,reopen='One additional checker call on the same pinned valid input executes the already reviewed reciprocal.'),
  bounded_no_path=dict(case='missing-physical-producer',frozen_atlas_grammar_and_environment=pin(D/'baseline-v1.json'),visible_slice=pin(D/'trajectory/prospective-cases-v1.json'),model=None,budget=1,meaning='No listed typed producer exists in this frozen visible slice; no mathematical impossibility conclusion.',reopen='Supply and review a physical itinerary law producer or change the receiver/visible slice.'),
  comparison_limit='Two deterministic cheap symbolic baselines share the same explicitly known single route for each executable receiver. Equal allocated and actual checker budgets and identical outputs are established; no ranking gain, first-origin success, learned performance or generalization is claimed.',
  traces=tracepins,root_adjudicated=False)
 freeze('trajectory/evaluation-v1.json',result)
 print(json.dumps(dict(status='PASS',families=5,per_policy={k:dict(calls=v['actual_checker_calls'],budget=v['allocated_checker_budget'],classes=v['terminal_classes'])for k,v in policies.items()})))
if __name__=='__main__':main()
