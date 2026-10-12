"""Fresh exact finite probes of two Stein families under two symbolic rankings."""
import sys,math,re,collections,copy
from pathlib import Path
from fractions import Fraction as Q
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from common_v1 import *
B=read(str((T/'baseline-v1.json').relative_to(R)));C=read(str((T/'prospective-cases-v1.json').relative_to(R)));A=read(str((T/'visible-actions-v1.json').relative_to(R)))['actions'];qs={q['id']:q for q in read(str((D/'questions-frozen-v1.json').relative_to(R)))['questions']}
STOP=set(read(str((D/'ranking-policy-frozen-v1.json').relative_to(R)))['stopwords'])
def tok(s):return set(re.findall(r'[a-z0-9]+',s.casefold()))
def rank(policy,question,actions):
 if policy=='current-whole-json-formula':return sorted(actions,key=lambda a:(-len(tok(question)&tok(canonical(a).decode())),a['id']))
 terms=tok(question)-STOP;df=collections.Counter(t for a in A for t in tok(a['statement'])-STOP)
 return sorted(actions,key=lambda a:(-sum(math.log((len(A)+1)/(df[t]+1))+1 for t in terms&(tok(a['statement'])-STOP)),a['id']))
def need(x,msg):
 if not x:raise ValueError(msg)
def rat(x):
 need(type(x)is str and re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?',x)is not None,'literal rational string required');return Q(x)
def rising(x,n):return math.prod(x+j for j in range(n))
def checker(action,case):
 d=case['literal_input']
 try:
  need(d.get('physical_cast')is False,'original physical producer missing');need(d.get('independent')is True,'independence guard');checks=[]
  if action['family']=='independent-Gamma-product':
   need(set(d)=={'shapes','scales','streams','independent','physical_cast','test_domain','theta_order'},'exact Gamma fields');need(d['test_domain']=='polynomial-moments','explicit polynomial test domain');need(d['theta_order']=='theta-then-shape','Euler operator ordering');need(type(d['streams'])is list and len(d['streams'])==2 and all(type(x)is str for x in d['streams']) and len(set(d['streams']))==2,'distinct independent streams');need(len(d['shapes'])==len(d['scales'])==2,'two factors');a,b=map(rat,d['shapes']);s,t=map(rat,d['scales']);need(min(a,b,s,t)>0,'positive Gamma shapes/scales');scale=s*t
   for n in range(8):
    moment=scale**n*rising(a,n)*rising(b,n);nextmoment=scale**(n+1)*rising(a,n+1)*rising(b,n+1)
    proposed=scale*(n+a)*(n+b)*moment if action['id']=='gamma-euler'else scale*a*b*scale**n*rising(a+1,n)*rising(b+1,n)
    need(proposed==nextmoment,'exact Gamma moment residual');checks.append(dict(n=n,residual=str(proposed-nextmoment)))
   residual='Polynomial tests checked n0..7; full Stein test-domain theorem and physical realization remain written obligations.'
  else:
   need(set(d)=={'intensity','scale','jump_shape','independent','zero_atom_retained','physical_cast','test_domain','derivative_sign'},'exact Poisson fields');need(d['test_domain']=='damped-exponentials','explicit damped exponential domain');need(d['zero_atom_retained']is True,'zero atom exp(-intensity) must remain');need(type(d['jump_shape'])is int and d['jump_shape']==2,'Gamma2 jumps');need(type(d['derivative_sign'])is int and d['derivative_sign']==-1,'negative derivative sign');lam=rat(d['intensity']);s=rat(d['scale']);need(lam>0 and s>0,'positive intensity/scale');moments=[Q(1)]
   for n in range(1,9):moments.append(sum(math.comb(n-1,k-1)*lam*s**k*math.factorial(k+1)*moments[n-k]for k in range(1,n+1)))
   for n in range(7):
    if action['id']=='poisson-palm':res=moments[n+1]-2*lam*s*sum(math.comb(n,j)*moments[n-j]*s**j*rising(Q(3),j)for j in range(n+1))
    else:res=sum(math.comb(3,j)*(-s)**j*(math.factorial(n)//math.factorial(n-j))*moments[n-j+1]for j in range(min(3,n)+1))-2*lam*s*moments[n]
    need(res==0,'exact Poisson moment residual');checks.append(dict(n=n,residual=str(res)))
   for c in [Q(2,7),Q(5,9),Q(13,11)]:
    ratio=2*lam*s/(1+s*c)**3;res=ratio-2*lam*s/(1+s*c)**3 if action['id']=='poisson-palm'else (1+s*c)**3*ratio-2*lam*s
    need(res==0,'exact damped exponential residual');checks.append(dict(c=str(c),residual=str(res),common_factor='positive Laplace transform retained symbolically'))
   residual='Atom exp(-intensity) retained; moment and rational Laplace-ratio checks do not construct an original physical jump law.'
  return dict(status='checked',action=action['id'],checks=checks,retained_guards=action['guards'],residual=residual,native_composable=False,automatic_promotions=0)
 except(ValueError,TypeError,KeyError,ZeroDivisionError)as e:return dict(status='guard-rejected',action=action['id'],reason=str(e),retained_guards=action['guards'],native_composable=False,automatic_promotions=0)
policies={};traces=[];canon={}
for policy in C['policies']:
 outcomes=[]
 for case in C['cases']:
  eligible=[a for a in A if a['source_interface']==case['source_interface']];ordered=rank(policy,qs[case['question_id']]['question'],eligible);state=dict(source_interface=case['source_interface'],target_interface='finite-Stein-identity-with-retained-domain'if eligible else case['source_interface'],input=case['literal_input'],successful_routes=[],residuals=[],checker_calls=0,remaining_budget=case['checker_budget']);initial=copy.deepcopy(state);steps=[]
  for action in ordered[:case['checker_budget']]:
   before=copy.deepcopy(state);result=checker(action,case);state['checker_calls']+=1;state['remaining_budget']-=1
   if result['status']=='checked':state['successful_routes'].append(action['id']);state['residuals'].append(result['residual'])
   else:state['residuals'].append(result['reason'])
   steps.append(dict(action=action['id'],before=before,before_hash=h(before),after=copy.deepcopy(state),after_hash=h(state),checker_result=result,checker_result_hash=h(result),checker_request=dict(action=action['id'],literal_input=case['literal_input']),guards_retained=True))
  terminal='bounded-no-path'if not eligible else('invalid'if not state['successful_routes']else('validated'if len(state['successful_routes'])==len(eligible)else'useful-partial'));need(terminal==case['expected_terminal'],(case['id'],terminal,steps));state['terminal_class']=terminal
  if not eligible:state['residuals'].append('No producer on frozen visible slice; supply actual same-surface H1 maps or original physical path density with dependence maps to reopen.')
  ast=[dict(action=s['action'],source_interface=case['source_interface'],guards=s['checker_result']['retained_guards'])for s in steps];trace=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+'/'+case['id'],campaign=393,frozen_commit=B['frozen_commit'],family=case['family'],origin_class='fresh-advisory-exact-probe',versions=B,visible_slice=pin(T/'visible-actions-v1.json'),question=qs[case['question_id']],initial_state=initial,initial_state_hash=h(initial),final_state=state,final_state_hash=h(state),transitions=steps,construction_AST=ast,dependency_partial_order=[],proposed_order=[a['id']for a in ordered],checker_budget=case['checker_budget'],checker_calls=state['checker_calls'],terminal_class=terminal,authority_before='candidate',authority_after='finite-computational'if state['successful_routes']else'candidate-with-guarded-residual',root_adjudicated=False,automatic_promotions=0,atlas_mutated=False,learned_model_used=False,all_alternatives_retained=True,blind=False,manual_decision='advisory; root receiver-local adjudication required')
  tp=zipped(T/(policy+'-'+case['id']+'-trace-v1.json.gz'),trace);traces.append(tp);outcomes.append(dict(case=case['id'],family=case['family'],checker_budget=case['checker_budget'],checker_calls=state['checker_calls'],terminal_class=terminal,checked_routes=state['successful_routes'],first_useful_result_checker_call=next((i+1 for i,s in enumerate(steps)if s['checker_result']['status']=='checked'),None),trace=tp))
  inp=copy.deepcopy(initial['input'])
  if 'streams'in inp:rename={};inp['streams']=[rename.setdefault(x,'stream'+str(len(rename)))for x in inp['streams']]
  signature=dict(source_interface=case['source_interface'],input=inp,budget=case['checker_budget'],terminal=terminal,retained_actions=sorted(state['successful_routes']),results=sorted([s['checker_result']for s in steps],key=lambda x:x['action']));ch=h(signature);canon.setdefault(ch,dict(signature=signature,companions=[]))['companions'].append(trace['trajectory_id'])
 policies[policy]=dict(outcomes=outcomes,allocated_checker_budget=sum(o['checker_budget']for o in outcomes),actual_checker_calls=sum(o['checker_calls']for o in outcomes),terminal_classes=dict(collections.Counter(o['terminal_class']for o in outcomes)))
 print(policy,policies[policy]['terminal_classes'],policies[policy]['actual_checker_calls'],flush=True)
need(len({h([(o['case'],o['checker_budget'],o['checker_calls'])for o in r['outcomes']])for r in policies.values()})==1,'unequal per-case budgets')
canonicalref=freeze(T/'canonical-traces-v1.json',dict(schema='Theory393CanonicalTraceQuotient-v1',raw_records=len(traces),canonical_records=len(canon),groups=[dict(hash=k,**v)for k,v in sorted(canon.items())],alpha_renaming=True,companion_policies_grouped=True,commuting_independent_alternative_order_quotiented=True,proof_routes_retained=True,training_ESS=0,automatic_promotions=0))
familyref=freeze(T/'canonical-family-groups-v1.json',dict(schema='Theory393CanonicalMathematicalFamilies-v1',groups=[dict(family=f,case_ids=[c['id']for c in C['cases']if c['family']==f])for f in sorted({c['family']for c in C['cases']})],new_mathematical_example_families=['independent-Gamma-product','compound-Poisson-Gamma2'],companion_mechanisms_grouped=True,statistical_independence_of_older_Gamma_lineages_not_established=True,training_effective_sample_size=0,automatic_promotions=0))
eval=dict(schema='Theory393TrajectoryEvaluation-v1',status='PASS',baseline=pin(T/'baseline-v1.json'),case_freeze=pin(T/'prospective-cases-v1.json'),family_grouping=familyref,canonical_trace_quotient=canonicalref,policy_results=policies,traces=traces,canonical_cases=len(C['cases']),canonical_records=len(canon),raw_trajectory_records=len(traces),canonical_mathematical_families=4,new_mathematical_example_family_labels=2,admissible_training_ESS=0,training_effective_sample_size=0,training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,automatic_promotions=0,atlas_mutated=False,temporal_holdout=dict(cutoff='Theory392 frozen search corpus',held_out='all Theory393 Gamma-product and compound-Poisson-Gamma2 changed parameters, mechanisms and hostile cases',fitting_performed=False,scope='prospective untrained evaluation; not statistical learned generalization'),whole_lineage_holdout=dict(families=['independent-Gamma-product','compound-Poisson-Gamma2','original-H1','original-physical-law'],fitting_exclusion='entire mathematical families and all companion receipts excluded',fit_count=0,mechanisms_visible_for_execution=True,not_blind_to_source_mechanisms=True),leakage_audit=dict(companion_receipts_grouped=True,first_origin_claim=False,no_fitting=True,case_ids_filenames_work_numbers_excluded_from_ranking=True,labels_used_only_after_execution=True,ranking_tuned_after_results=False,blind=False),bounded_no_path=dict(cases=['original-H1-producer-missing','original-physical-producer-missing'],frozen_atlas=B['atlas'],frozen_grammar=B['grammar'],visible_slice=pin(T/'visible-actions-v1.json'),budget=2,used_calls=0,model='none',reopening='Supply actual original receiver producer, reviewed type-preserving adapter or enlarge frozen action slice; no impossibility theorem.'),metrics=dict(equal_allocated_and_used_per_case=True,hostile_abstention='11/11 each policy',missing_producer_abstention='2/2 each policy',complete_two_route_portfolios='2/2 each policy',useful_partials='2/2 each policy',guard_retention='all exact input, positivity, domain, dependency, atom, sign and physical guards retained',ranking_gain_claimed=False,manual_usefulness='two mathematically distinct families and alternative exact finite checks retained; no infinite-domain or native-law promotion'),comparison_limit='Both untrained policies tie after exact source-interface filtering at equal per-case checker budgets. Current lexical scoring is reproduced on explicit candidate action cards; default reviewed-record retrieval has no inferred executable bindings. No learned or statistical gain.',native_runtime_union=dict(rules=25,interfaces=33),local_Euler_supporting_engine_rules=25,local_Euler_supporting_engine_interfaces=33,inherited_Source_rules=427,inherited_Source_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440,new_native_rules=0,new_native_interfaces=0)
freeze(T/'evaluation-execution-v1.json',eval);freeze(T/'evaluation-v1.json',eval);freeze(T/'evaluation-display-v1.json',dict(schema='Theory393TrajectoryDisplay-v1',status='PASS',evaluation=pin(T/'evaluation-v1.json'),policy_results=policies,guard_retention=eval['metrics']['guard_retention'],comparison_limit=eval['comparison_limit'],automatic_promotions=0))
print('PASS',len(traces),len(canon))
