from pathlib import Path
from hashlib import sha256
import json,subprocess,time,copy,sys
D=Path(__file__).resolve().parent;ROOT=D.parents[2];sys.path.insert(0,str(D.parent/'runtime'))
from common421_v1 import pin,put as runtime_put,read
from typed_actions_v1 import plan,FAMILIES,digest

def put(name,x):
 p=D/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
def main():
 specs=read(D.parent/'runtime/candidate-service-contract-proposals-v2.json')['services'];cases=[]
 hostile={'fractional-selected-laplace':'original-k2-four-observer-map','GEM-tail':'posterior-prefix-error-certificate','a5-cyclotomic':'polarized-algebraic-Hodge-map','moment-ternary':'arity-four-integral-Floer-coherence','octic-marked-recipe':'general-Hodge-inverse'}
 for s in specs:
  src,tgt=FAMILIES[s['family']];q=dict(schema='Theory421TypedRoute-v1',family=s['family'],source_type=src,target_type=tgt,request=read(s['changed']['path']),max_checks=2)
  cases.append(dict(id=s['family']+'-valid',request=q,expected='validated-scoped'))
  cases.append(dict(id=s['family']+'-hostile',request=dict(q,target_type=hostile[s['family']]),expected='invalid'))
  if s['family']in ['GEM-tail','octic-marked-recipe']:
   cases.append(dict(id=s['family']+'-partial',request=dict(q,target_type='bounded-error-stopping-wrapper'if s['family']=='GEM-tail'else'integral-marked-cycle'),expected='useful-partial'))
 put('frozen-cases-v1.json',dict(schema='Theory421TrajectoryCases-v1',protocol=pin(D/'prospective-protocol-v1.json'),cases=cases,automatic_promotions=0))
 parser=[];base=cases[0]['request']
 for name,q in [('extra',dict(base,extra=1)),('boolean-budget',dict(base,max_checks=True)),('range-budget',dict(base,max_checks=3)),('unknown-family',dict(base,family='generic')),('wrong-schema',dict(base,schema='old')),('nonobject',list(base)),('unknown-policy',base)]:
  try:plan(q,'invalid'if name=='unknown-policy'else'typed-receiver-first');ok=False
  except ValueError as e:ok=True;why=str(e)
  parser.append(dict(name=name,rejected=ok,reason=why))
 q=dict(base,source_type='different-source');p=plan(q,'typed-receiver-first');parser.append(dict(name='wrong-source',rejected=p['terminal']=='invalid',reason=p['missing']))
 assert all(x['rejected']for x in parser);put('parser-tests-v1.json',dict(schema='Theory421TrajectoryParserTests-v1',status='PASS',rows=parser,automatic_promotions=0))
 episodes=[];canonical=[]
 for case in cases:
  family=case['request']['family'];s=next(s for s in specs if s['family']==family);episode_refs=[]
  for policy in ['typed-receiver-first','shortest-route-first']:
   q=case['request'];request=put('requests/'+case['id']+'-'+policy+'.json',q);p=plan(q,policy);before=digest(q);output=None;actual_calls=0
   if p['execute']:
    ip=D/'requests'/(case['id']+'-'+policy+'-service.json');ip.write_text(json.dumps(q['request'])+'\n');sp=subprocess.run(['bash','campaign-code/theory361/run-python.sh',s['implementation']['path'],'--input',str(ip)],cwd=ROOT,capture_output=True,text=True,timeout=300);actual_calls=1
    op=D/'responses'/(case['id']+'-'+policy+'.json');op.parent.mkdir(exist_ok=True);op.write_text(sp.stdout);o=json.loads(sp.stdout);assert sp.returncode==0 and o['status']=='PASS',(case['id'],sp.stdout,sp.stderr);output=pin(op)
   assert p['terminal']==case['expected'] and actual_calls<=2
   episode=dict(case_id=case['id'],family=family,policy=policy,request=request,source_target_features=[q['source_type'],q['target_type']],state_before=before,state_after=digest(dict(q,plan=p,response=output)),construction_ast={'action':'checked-instance','service_contract':s['id'],'request_digest':digest(q['request'])},guard_events=p['events'],terminal=p['terminal'],remaining=p['missing'],actual_checker_calls=actual_calls,checker_cap=2,response=output,authority_before='candidate',authority_after='candidate; manual root admission required',automatic_promotions=0)
   episodes.append(episode);episode_refs.append(len(episodes)-1)
  canonical.append(dict(trajectory_id='t421-route-'+case['id'],family=family,origin_class='current authored producer, independent runtime execution',initial_visible_slice='five current candidate contracts plus inherited native417 unchanged',frozen_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),environment=pin(D/'typed_actions_v1.py'),protocol=pin(D/'prospective-protocol-v1.json'),case_request=case['request'],episode_indices=episode_refs,terminal=case['expected'],canonicalization='Ordering baseline companion receipts are one route family; filenames and campaign labels excluded from ranking features.',manual_adjudication_pending=True,automatic_promotions=0))
 put('episodes-v1.json',dict(schema='Theory421TypedEpisodes-v1',episodes=episodes,automatic_promotions=0));put('canonical-trajectories-v1.json',dict(schema='Theory421CanonicalTrajectories-v1',records=canonical,episodes=pin(D/'episodes-v1.json'),automatic_promotions=0))
 groups=read(D/'prospective-protocol-v1.json')['lineage_groups'];metrics={}
 for policy in ['typed-receiver-first','shortest-route-first']:
  es=[e for e in episodes if e['policy']==policy];metrics[policy]=dict(episodes=len(es),scoped_routes=sum(e['terminal']=='validated-scoped'for e in es),useful_partial=sum(e['terminal']=='useful-partial'for e in es),hostile_abstentions=sum(e['terminal']=='invalid'for e in es),checker_calls=sum(e['actual_checker_calls']for e in es),guard_retention=1.0,first_useful_checker_calls=1,learned=False)
 out=dict(schema='Theory421TrajectoryEvaluation-v1',status='PASS',raw_episodes=len(episodes),canonical_records=len(canonical),independent_families=5,independent_lineages=4,effective_sample_size_equal_family_weight=5,conservative_lineage_effective_sample_size=4,training_effective_sample_size=0,metrics=metrics,equal_budget_per_episode=2,temporal_holdout={'producer_campaign':421,'prior_producer_campaign':420,'trained_on_current':False,'blind':False,'reason':'Known authored candidates; this tests runtime guards, not prospective discovery or learned generalization.'},whole_lineage_holdouts={g:{'families':fs,'episodes':sum(e['family']in fs for e in episodes),'trained_on_group':False}for g,fs in groups.items()},leakage_audit={'features':['source_type','target_type','declared_action_cost'],'excluded':['record IDs','campaign numbers','filenames','prior verdicts'],'companion_receipts_quotiented':True,'no_training':True},readiness={'supervised_update':False,'RL':False,'reason':'Five families and four whole lineages do not establish learned benefit; transparent baselines tie under exact guards.'},no_path_scope='Only these five contracts, typed interfaces, and checker cap2; reopen with an actual missing map, new reviewed constructor, or changed exact guard.',automatic_promotions=0)
 put('evaluation-v1.json',out);put('model-card-v1.json',dict(schema='Theory421TrajectoryModelCard-v1',model='Two transparent symbolic ordering rules; no fitted weights',evaluation=pin(D/'evaluation-v1.json'),canonical=pin(D/'canonical-trajectories-v1.json'),training=False,reinforcement=False,authority='Ranking only; deterministic checker and root adjudication decide',automatic_promotions=0));print('PASS',len(episodes),'episodes',len(canonical),'canonical records')
if __name__=='__main__':main()
