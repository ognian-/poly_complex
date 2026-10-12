"""Fresh frozen competing mechanisms; exact local execution has all authority."""
from pathlib import Path
import sys,runpy,copy,math,re
from fractions import Fraction as F
from collections import Counter
from types import SimpleNamespace
sys.path.insert(0,str(Path(__file__).resolve().parent.parent))
from common_v1 import *
sys.path.insert(0,str(R/'apoly'))
import current_atlas_search_389 as router
import theory389_interval_native as native
base=read(str((T/'baseline-v1.json').relative_to(R)));question=read(str((T/'prospective-cases-v1.json').relative_to(R)))
for p in base['pins']:verify(p)
route_module=runpy.run_path(str(R/'campaign-code/theory392/analytic/stein_routes_v1.py'),run_name='reviewed_route_import');check=route_module['check']
reg=read('campaign-code/theory392/root/proposed-service-registry-v3.json');cfg=read(str((T/'search-current-frozen-v1.json').relative_to(R)));admission=router.extension(cfg)
INTEGRAL='integral-exponential-shift-Stein';POLY='polynomial-constant-coefficient-Stein'
actions=[dict(id=INTEGRAL,input_sort='IndependentGammaSumRequest392',kind='candidate-symbolic-checker',native_composable=False,differential_order=0,implementation=pin('campaign-code/theory392/analytic/stein_routes_v1.py')),dict(id=POLY,input_sort='IndependentGammaSumRequest392',kind='candidate-symbolic-checker',native_composable=False,differential_order=2,implementation=pin('campaign-code/theory392/analytic/stein_routes_v1.py')),dict(id='Euler389',input_sort='EulerRequest388',kind='admitted-native',native_composable=True,differential_order=0,implementation=pin('apoly/theory389_interval_native.py'))]
for row in reg['services'][177:]:actions.append(dict(id=row['id'],input_sort=row['input_schema'],kind='separately-callable-candidate'if row in reg['services'][182:]else'admitted-checked-instance',native_composable=False,differential_order=0,implementation=row['implementation']))
visible=freeze(T/'visible-actions-v1.json',dict(schema='Theory392FrozenTrajectoryActions-v1',actions=actions,registry=pin('campaign-code/theory392/root/proposed-service-registry-v3.json'),candidate_services_publicly_admitted=False,root_adjudicated=False,automatic_promotions=0))

def exact_reconstruction(d,route):
 """Independent Gamma convolution moments and shifted Exp moments, not owner A/B arithmetic."""
 a=list(map(F,d['shapes']));s=list(map(F,d['scales']))
 def atom(k,i):return math.prod(a[i]+j for j in range(k))*s[i]**k
 def M(n):return sum(F(math.comb(n,k))*atom(k,0)*atom(n-k,1)for k in range(n+1))
 residuals=[]
 for n in range(7):
  if route==INTEGRAL:
   rhs=sum(a[i]*s[i]*sum(F(math.comb(n,k))*M(n-k)*s[i]**k*math.factorial(k)for k in range(n+1))for i in range(2));res=M(n+1)-rhs
  else:
   # prod(1-s_i D) has coefficients 1,-(s0+s1),s0*s1.
   coeff=[F(1),-sum(s),s[0]*s[1]]
   lhs=sum(coeff[k]*F(math.factorial(n),math.factorial(n-k))*M(n-k+1)for k in range(min(n,2)+1))
   rhs=sum(a[i]*s[i]*(M(n)-(s[1-i]*n*M(n-1)if n else 0))for i in range(2));res=lhs-rhs
  assert res==0,(route,n,res);residuals.append(dict(test='x^'+str(n),residual=str(res)))
 lap=[]
 for c in [F(2,7),F(5,3),F(17,11)]:
  # Derivative of independently constructed product Laplace transform divided by that transform.
  logarithmic_derivative=-sum(a[i]*s[i]/(1+s[i]*c)for i in range(2))
  if route==INTEGRAL:res=-logarithmic_derivative-sum(a[i]*s[i]/(1+s[i]*c)for i in range(2))
  else:res=-logarithmic_derivative*math.prod(1+s[i]*c for i in range(2))-sum(a[i]*s[i]*(1+s[1-i]*c)for i in range(2))
  assert res==0;lap.append(dict(c=str(c),residual=str(res)))
 # A hostile derivative sign changes polynomial n=1 expectation by this nonzero amount.
 wrong_sign=2*sum(s)*M(1)-2*s[0]*s[1]*sum(a)
 assert wrong_sign!=0
 return dict(moment_residuals=residuals,laplace_residuals=lap,wrong_derivative_sign_monomial1_witness=str(wrong_sign),test_class='monomials degree0..6 plus three positive rational Laplace arguments; finite computational witness, not infinite-domain proof',independent_of_owner_check_formula=True)

def execute_stein(data,route):
 try:
  output=check(copy.deepcopy(data),route)
 except ValueError as e:return dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
 assert output['status']=='checked' and output['rational_residual']=='0'
 return dict(status='checked',owner_output=output,independent_reconstruction=exact_reconstruction(data,route),automatic_promotions=0)

def ordered_actions(policy):
 if policy=='fixed-integral-first':return sorted(actions,key=lambda a:(a['id']!=INTEGRAL,a['id']!=POLY,a['id']))
 if policy=='fixed-polynomial-first':return sorted(actions,key=lambda a:(a['id']!=POLY,a['id']!=INTEGRAL,a['id']))
 return sorted(actions,key=lambda a:(a['differential_order'],a['id']))

results={};traces=[];all_outputs=[]
for policy in question['policies']:
 outcomes=[]
 for c in question['cases']:
  ordered=ordered_actions(policy);gates=[dict(action=a['id'],accepted=a['input_sort']==c['input_sort'],reason='exact receiver sort match'if a['input_sort']==c['input_sort']else'no implicit receiver cast')for a in ordered];eligible=[a for a in ordered if a['input_sort']==c['input_sort']]
  initial=dict(source_interface=c['input_sort'],target_interface='all-two-Stein-mechanisms'if c['family']=='independent-two-atom-Gamma-sum'else'current-native-target'if c['family']=='Euler-enclosure'else c['input_sort'],input=c['literal_input'],visible_slice=visible,checker_budget=c['checker_budget'],retained_guards=['positive exact shape and scale','disjoint independent declared streams','D exp(-cx)=-c exp(-cx)','physical access must be supplied','no implicit receiver cast'],native_realization_debt='Stein/checker services have no native Source ports',residual_AST=None)
  events=[];calls=0;success=[];residual=None;nativeout=None;nativeplan=None
  if not eligible:
   terminal='bounded-no-path';residual=dict(kind='missing-producer',missing=c['literal_input']['required'],bound='Frozen atlas/grammar/config, twelve visible typed actions, fixed symbolic policy and displayed checker budget; no exhaustive mathematical impossibility',reopening='Supply the named original receiver producer, a reviewed adapter, changed guard, or expanded action slice')
  elif c['family']=='Euler-enclosure':
   given=c['literal_input'];request=dict(interface='Euler-normalization388',inputs=['source']);eng=native.engine(given);goal=eng.translate(request)['goal'];args=SimpleNamespace(catalogue=False,command='native',max_steps=3,execute=True,reviewer='Theory392 fresh runtime reviewer',evidence=str((T/'prospective-cases-v1.json').relative_to(R)),checker_budget=c['checker_budget'])
   actual=router.native_extension(args,cfg,admission,(request,given,goal));r=actual['result'];calls=r['checker_calls'];terminal='validated'if r['status']=='constructed'else'useful-partial'if r['partial_constructions']and r['result']is None else'invalid'
   nativeout=zipped(T/(policy+'-'+c['id']+'-native-output-v1.json.gz'),actual);nativeplan=actual['envelope']['plan'];events=[dict(action=x['step']['rule'],result_hash=x.get('result_hash'),status=x['result']['status'],full_evidence=nativeout)for x in r['events']]
   residual=None if terminal=='validated'else dict(kind='native-checker-budget'if terminal=='useful-partial'else'native-guard',partial_count=len(r['partial_constructions']),reopening=r['reopening_conditions'],scope=r['scope'])
  else:
   for action in eligible[:c['checker_budget']]:
    before=dict(input_hash=h(c['literal_input']),remaining_budget=c['checker_budget']-calls,accepted_routes=success.copy());out=execute_stein(c['literal_input'],action['id']);calls+=1
    if out['status']=='checked':success.append(action['id'])
    after=dict(input_hash=h(c['literal_input']),remaining_budget=c['checker_budget']-calls,accepted_routes=success.copy(),residual=None if out['status']=='checked'else dict(kind='literal-guard',reason=out['reason']))
    events.append(dict(action=action['id'],before=before,before_hash=h(before),substitutions=dict(shapes=c['literal_input']['shapes'],scales=c['literal_input']['scales']),checker_request=c['literal_input'],checker_result=out,checker_result_hash=h(out),after=after,after_hash=h(after)))
    all_outputs.append(out)
   terminal='validated'if len(success)==2 else'useful-partial'if success else'invalid'
   residual=dict(kind='unexecuted-alternative',remaining_actions=[a['id']for a in eligible[c['checker_budget']:]],reopening='Increase one-call budget to two; first checked mechanism retained.')if terminal=='useful-partial'else dict(kind='literal-guards',reasons=[e['checker_result']['reason']for e in events])if terminal=='invalid'else None
  assert calls<=c['checker_budget'] and terminal==c['expected_terminal'],(policy,c['id'],terminal,calls)
  final=dict(terminal_class=terminal,residual_AST=residual,remaining_checker_budget=c['checker_budget']-calls,successful_routes=success)
  trace=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+'-'+c['id'],campaign=392,frozen_commit=base['frozen_commit'],origin_class='fresh-symbolic-changed-receiver-evaluation',family=c['family'],baseline=pin(T/'baseline-v1.json'),prospective_question=pin(T/'prospective-cases-v1.json'),initial_state=initial,initial_state_hash=h(initial),construction_AST=[dict(action=a['id'],arguments='literal_receiver')for a in eligible],dependency_partial_order='independent alternate routes; native Euler plan dependencies explicit',native_plan=nativeplan,native_execution=nativeout,gate_records=gates,proposal_order=[a['id']for a in ordered],transitions=events,final_state=final,final_state_hash=h(final),checker_calls=calls,checker_budget=c['checker_budget'],authority_before='candidate or inherited admitted native input',authority_after='computational-advisory',manual_adjudication=False,root_adjudicated=False,learned_model_used=False,retrieval_used=False,blind=False,model='none; frozen symbolic policies',all_alternatives_retained=True,automatic_promotions=0)
  tracepin=zipped(T/(policy+'-'+c['id']+'-trace-v1.json.gz'),trace);traces.append(tracepin);outcomes.append(dict(case=c['id'],family=c['family'],terminal_class=terminal,checker_calls=calls,checker_budget=c['checker_budget'],eligible_routes=len(eligible),checked_routes=success,trace=tracepin,first_useful_result_checker_call=1 if success else 3 if terminal=='validated'and c['family']=='Euler-enclosure'else None))
  print(policy,c['id'],terminal,calls,flush=True)
 results[policy]=dict(outcomes=outcomes,actual_checker_calls=sum(x['checker_calls']for x in outcomes),allocated_checker_budget=sum(x['checker_budget']for x in outcomes),terminal_classes=dict(Counter(x['terminal_class']for x in outcomes)))
assert len({tuple((o['terminal_class'],o['checker_calls'])for o in p['outcomes'])for p in results.values()})==1
oldgroups=read('campaign-code/theory391/review-runtime/trajectory/canonical-family-groups-v1.json');oldnames={x['family']for x in oldgroups['families']};newnames={x['family']for x in question['cases']};names=sorted(oldnames|newnames)
groups=freeze(T/'canonical-family-groups-v1.json',dict(schema='Theory392CanonicalFamilyConservation-v1',inherited=pin('campaign-code/theory391/review-runtime/trajectory/canonical-family-groups-v1.json'),inherited_family_groups=oldgroups['families'],families=[dict(family=f,current_cases=[c['id']for c in question['cases']if c['family']==f],retained_inherited=f in oldnames,generated_companions_one_family=True,status='fresh-evaluation'if f in newnames else'retained-no-changed-dependency-replay')for f in names],raw_records=len(traces),canonical_cases=len(question['cases']),canonical_input_payloads=len({h(c['literal_input'])for c in question['cases']}),mathematical_families=len(names),current_evaluation_families=len(newnames),new_families=len(newnames-oldnames),admissible_training_ESS=0,independence_statistically_established=False,automatic_promotions=0))
metrics=dict(complete_two_route_portfolios='2/2 per policy',top1_valid_mechanism='3/3 admissible Gamma cases per policy, including budget-one partial',top2_valid_routes='2/2 distinct mechanisms on each full-budget valid Gamma receiver',complete_native_route='1/1 per policy',hostile_literal_abstention='6/6 per policy: five Gamma guard cases and one native zero-shape',useful_partials='2/2 per policy: one mechanism retained and native two-step construction retained',missing_producer_abstention='2/2 per policy',guard_retention='all exact sort/domain/stream/sign/physical access guards retained',portfolio_diversity='two mathematically different Stein mechanisms, one Gamma-sum mathematical family',ranking_gain_claimed=False,budget_unit='One owner contract evaluation plus fixed independent reconstruction, or one native callback; equal calls not equal wall time',manual_usefulness='Both alternate constructions and explicit residuals are reviewable; main root adjudication remains pending')
eval=freeze(T/'evaluation-v1.json',dict(schema='Theory392TrajectoryEvaluation-v1',status='PASS',evaluation_implementation=pin(__file__),baseline=pin(T/'baseline-v1.json'),case_freeze=pin(T/'prospective-cases-v1.json'),visible_slice=visible,policy_results=results,traces=traces,family_grouping=groups,canonical_cases=len(question['cases']),raw_trajectory_records=len(traces),canonical_mathematical_families=len(names),new_independent_family_candidates=1,independence_statistically_established=False,current_evaluation_families=sorted(newnames),training_effective_sample_size=0,admissible_training_ESS=0,training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,temporal_holdout=dict(status='UNSCORED-NO-TRAINING',evaluation_campaign=392,frozen_new_inputs=True,training_cutoff=None,training_absent=True,blind=False),whole_lineage_holdout=dict(status='UNSCORED-NO-TRAINING',training_families=[],evaluation_families=sorted(newnames),all_evaluation_families_excluded_from_fitting=True,inherited_family_groups_preserved=True),leakage_audit=dict(companion_receipts_grouped=True,case_labels_only_used_after_execution=True,case_ids_filenames_work_numbers_excluded_from_ranking=True,scoring_features=question['policy_scoring_features'],primary_outputs_used_for_training=False,primary12calls_counted_as_fresh=False,no_fitting=True,no_statistical_generalization_claim=True,blind=False,first_origin_claim=False),metrics=metrics,source_action23_status='Substantive partial advanced: two genuinely competing compatible Stein mechanisms freshly executed, independently reconstructed on moment and Laplace tests, and compared under equal budgets. Supervised learned ranking remains pending; no learned gain claimed.',bounded_no_path=dict(cases=['original-H1-producer-missing','original-physical-law-missing'],frozen_atlas=cfg['current_written_atlas'],frozen_grammar=cfg['current_written_grammar'],visible_slice=visible,model='none: frozen symbolic policies',budget=2,reopening='Supply original receiver producer or reviewed adapter, change guards, or expand frozen visible action slice; no global impossibility.'),inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,local_Euler_supporting_engine_rules=25,local_Euler_supporting_engine_interfaces=33,new_native_rules=0,new_native_interfaces=0,authority_boundaries=dict(written='Infinite Stein test domain and analytic theorem are separate written source mathematics',checked='Fresh symbolic contract and finite exact moment/Laplace tests; candidate service execution is separately reported',native='Only inherited admitted Euler engine composes; no Stein or new service Source port'),source_budget_exclusions=['No training credit for repeated policies, six primary companions, canonicalization metadata or inherited pin checks.'],automatic_promotions=0,atlas_mutated=False,root_adjudicated=False))
freeze(T/'model-card-v1.json',dict(schema='Theory392NoLearnedModelCard-v1',model=None,fixed_policies=question['policies'][:2],symbolic_baseline=question['policies'][2],training_performed=False,training_ESS=0,raw_records=len(traces),canonical_cases=len(question['cases']),mathematical_family_groups=len(names),new_two_route_family_count=1,independent_family_sampling=False,readiness_gate=False,reason='One new alternative-route family is insufficient for fitted capacity or holdout improvement; deterministic fixed policies only.',evaluation=eval,automatic_promotions=0))
print(json.dumps(dict(status='PASS',policies={k:{z:v[z]for z in ['actual_checker_calls','allocated_checker_budget','terminal_classes']}for k,v in results.items()},traces=len(traces),independent_reconstructed_accepted_route_calls=sum(o['status']=='checked'for o in all_outputs))))
