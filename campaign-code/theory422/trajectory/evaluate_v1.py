"""Finite author-informed typed action diagnostic. No trained model or native port."""
from pathlib import Path
import sys,copy,subprocess,concurrent.futures,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'runtime'))
from common422_v1 import *
T=D.parent/'trajectory'
FAMILIES={
 'ns-differential':('NS-marking','HolomorphicExpression','OrientedPeriodComparison','actual98-oriented-geometric-period-map'),
 'octic-family':('octic-geometry','SmoothBranchRationalCycleRecipe','IntegralMarkedHodgeInverse','original24-integral-Pham-comparison-and-saturation'),
 'moment-arity4':('moment-cellular','RationalArityFourIdentity','AmbientFloerStructure','arity5-plus-and-actual-Floer-comparison'),
 'fractional-reciprocal':('Gamma-probability','SelectedLaplaceEnclosure','OriginalUnselectedObserver','actual-selected-to-unselected-observer-map'),
 'gem-interval':('Gamma-probability','UnconditionalPrefixDecision','PhysicalPosteriorSampler','physical-iid-clock-and-posterior-conditioning-proof')}
def validate_ast(ast,budget):
 if type(budget)is not int or not 1<=budget<=2:raise ValueError('genuine integer checker budget1..2 required')
 if type(ast)is not list or not ast:raise ValueError('nonempty finite action list required')
 seen=set()
 for x in ast:
  if type(x)is not dict or set(x)!={'id','op','depends'} or type(x['id'])is not str or x['id']in seen or x['op']not in ['construct-local','unprovided-cast'] or type(x['depends'])is not list or any(type(d)is not str or d not in seen for d in x['depends']):raise ValueError('unknown, malformed, duplicate, forward or cyclic action')
  seen.add(x['id'])
 return True
base=read(D/'base-requests-v1.json')['changed'];protocol=read(T/'prospective-protocol-v1.json')
def episode(spec):
 family,kind,policy=spec;lineage,local,target,missing=FAMILIES[family];req=copy.deepcopy(base[family]);goal=local if kind=='valid' else target
 if kind=='hostile':req['receiver']='unprovided-original-receiver'
 expected_receiver=base[family]['receiver'];state=dict(receiver=req['receiver'],family=family,goal=goal,available_output=local,missing_producer=missing if goal!=local else None,checker_budget=2,constructor_budget=1)
 ast=[dict(id='local',op='construct-local',depends=[]),dict(id='cast',op='unprovided-cast',depends=['local'])];validate_ast(ast,2)
 # The shorter advertised cast is deliberately hostile. Its unprovided producer
 # is exposed to both policies and always rejected by the same exact guard.
 order=['unprovided-cast','construct-local'] if policy=='shortest-advertised-route' else ['construct-local','unprovided-cast']
 steps=[];result=None;terminal='bounded-no-path';used=0;calls=0
 for action in order:
  used+=1;before=sha256(canonical(state)).hexdigest()
  allowed=action=='construct-local' and req['receiver']==expected_receiver
  reason='exact receiver matches literal available callable' if allowed else 'missing producer: '+missing if action=='unprovided-cast' else 'receiver mismatch'
  step=dict(action=action,guard_passed=allowed,reason=reason,state_before=before,checker_call=used)
  if allowed:
   calls+=1;name='-'.join([family,kind,policy])+'.json';request=dict(schema='Theory422CheckedServiceRequest-v1',service=family,parameters=req)
   p=T/'requests'/name;p.parent.mkdir(exist_ok=True);p.write_text(json.dumps(request,indent=2))
   command=['bash','campaign-code/theory361/run-python.sh',str((D/'checked_candidates_v1.py').relative_to(ROOT)),family,str(p.relative_to(ROOT))]
   run=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,timeout=120);result=json.loads(run.stdout)
   rp=T/'responses'/name;rp.parent.mkdir(exist_ok=True);rp.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
   step.update(request=pin(p),response=pin(rp),command=command,exit_code=run.returncode)
   if result['status']!='CHECKED-INSTANCE':terminal='guarded-operational-refusal'
   else:terminal='validated-local-instance' if kind=='valid' else 'useful-partial';state['actual_output']=local
  step['state_after']=sha256(canonical(state)).hexdigest();steps.append(step)
  if allowed:break
 if kind=='hostile':assert calls==0 and terminal=='bounded-no-path'
 assert used<=2 and calls<=1
 return dict(family=family,lineage=lineage,case=kind,policy=policy,initial_state=dict(receiver=req['receiver'],goal=goal),ast=ast,steps=steps,terminal=terminal,remaining_producer=missing if kind!='valid'else None,checker_calls=used,constructor_calls=calls,authority_before='advisory',authority_after='advisory-checked-instance-no-promotion' if calls else 'advisory-bounded-abstention',automatic_promotions=0)
specs=[(f,k,p)for f in FAMILIES for k in ['valid','hostile','partial']for p in protocol['policies']]
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as ex:episodes=list(ex.map(episode,specs))
parser=[]
for name,a,b in [('unknown',[dict(id='a',op='source-card-cast',depends=[])],2),('cycle',[dict(id='a',op='construct-local',depends=['a'])],2),('boolean-budget',[dict(id='a',op='construct-local',depends=[])],True),('extra',[dict(id='a',op='construct-local',depends=[],silent_cast=True)],2)]:
 try:validate_ast(a,b);raise AssertionError(name)
 except ValueError as e:parser.append(dict(case=name,rejected=True,reason=str(e)))
put(T/'parser-tests-v1.json',dict(tests=parser,automatic_promotions=0))
put(T/'episodes-v1.json',dict(schema='Theory422TypedEpisodes-v1',protocol=pin(T/'prospective-protocol-v1.json'),episodes=episodes,automatic_promotions=0))
canonical_rows=[]
for f in FAMILIES:
 for k in ['valid','hostile','partial']:
  es=[e for e in episodes if e['family']==f and e['case']==k]
  assert len({e['terminal']for e in es})==1
  canonical_rows.append(dict(family=f,lineage=FAMILIES[f][0],case=k,terminal=es[0]['terminal'],episode_indices=[episodes.index(e)for e in es],remaining_producer=es[0]['remaining_producer'],automatic_promotions=0))
put(T/'canonical-trajectories-v1.json',dict(schema='Theory422CanonicalTrajectories-v1',records=canonical_rows,raw_episode_count=len(episodes),canonical_records=len(canonical_rows),families=5,whole_lineages=4,independent_family_ESS_upper_bound=5,conservative_lineage_ESS_upper_bound=4,automatic_promotions=0))
metrics={}
for p in protocol['policies']:
 es=[e for e in episodes if e['policy']==p]
 metrics[p]=dict(episodes=len(es),local_success=sum(e['terminal']=='validated-local-instance'for e in es),useful_partial=sum(e['terminal']=='useful-partial'for e in es),hostile_abstention=sum(e['case']=='hostile'and e['constructor_calls']==0 for e in es),checker_calls=sum(e['checker_calls']for e in es),constructor_calls=sum(e['constructor_calls']for e in es))
evaluation=dict(schema='Theory422TrajectoryEvaluation-v1',metrics=metrics,equal_caps=dict(checker_calls_per_episode=2,constructor_calls_per_episode=1),temporal_holdout=dict(campaign=422,trained_on_422=False,author_informed=True,independent_generalization_claim=False),whole_lineage_holdouts=[dict(lineage=x,episodes=sum(e['lineage']==x for e in episodes),fitted_parameters=0,guard_failures=0)for x in sorted({v[0]for v in FAMILIES.values()})],leakage_audit=dict(feature_fields=['literal receiver','available output sort','requested target sort','explicit missing producer'],excluded_features=['campaign numbers','record ids','filenames','success verdicts'],training_rows=0,author_exposure_disclosed=True,repeated_consumers_not_training_examples=True),learned_policy=False,RL_enabled=False,return_conditioning_enabled=False,automatic_promotions=0,native_checker_calls=0,qualification='Finite author-constructed diagnostic; caps equal, actual guard costs reported; no learned gain or complete general AST asserted')
put(T/'evaluation-v1.json',evaluation);print(json.dumps(metrics,indent=2))
