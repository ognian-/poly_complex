"""Export actual receiver-routing traces; preserve mathematical and runtime authority."""
from pathlib import Path
import sys,copy
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'runtime'))
from common_v1 import *
reg=read(D/'producer-contracts-v2.json');cards={x['id']:x for x in reg['records']};experiment=read(D/'search-experiment-v2.json');baseline=read('theory423-baseline.json')
services={'NS-marking':D/'responses/ns-period-changed-valid-v1.json','moment-cellular':D/'responses/moment5-changed-valid-v1.json','Gamma-probability':D/'responses/gem-rational-changed-valid-v1.json','central-abelian':D/'responses/central-divisor-changed-valid-v1.json'}
episodes=[]
def state(q):return dict(receiver=q['receiver'],target=q['target'],visible_registry=pin(D/'producer-contracts-v2.json'),atlas=baseline['current_atlas'],grammar=baseline['current_grammar'],checker_budget=3,constructor_budget=1,automatic_promotions=0)
def append(kind,q,policy,checks,card=None):
 s=state(q);steps=[]
 for n,c in enumerate(checks):
  before=sha256(canonical(s)).hexdigest();s['checker_budget']-=1
  if s['checker_budget']<0:raise ValueError('checker cap')
  s['last_guard']=c;steps.append(dict(id='step'+str(n),op='check-reviewed-contract',depends=[]if n==0 else['step'+str(n-1)],before=before,guard=c,after=sha256(canonical(s)).hexdigest()))
 accepted=[c for c in checks if c.get('accepted')];terminal='useful-partial'if kind=='partial'and accepted else'validated-local-route'if accepted else'bounded-abstention'
 actual=None
 if card and card['family']in services and accepted:
  p=services[card['family']];out=read(p);assert out['status']=='CHECKED-INSTANCE';actual=pin(p)
  s['consumed_preexisting_execution']=actual
 # Shared execution evidence is never counted as a second mathematical run.
 episodes.append(dict(schema='AtlasTrajectory-Theory423-v1',id='episode-'+str(len(episodes)),campaign=423,frozen_commit=baseline['repository_commit'],origin_class='author-informed-current-producer-evaluation',case=kind,policy=policy,lineage=q['family'],initial_state=state(q),source_interface=q['receiver'],target_interface=q['target'],construction_ast=[dict(id=x['id'],op=x['op'],depends=x['depends'])for x in steps],steps=steps,terminal=terminal,authority_before='advisory',authority_after='advisory-routing-only',actual_checked_output=actual,additional_constructor_calls=0,checker_calls=len(checks),residual=card['missing']if card else'No bound contract in frozen registry and finite checker cap; reopen with an actual receiver-valid producer.',guard_retention=True,root_adjudicated=False,automatic_promotions=0))
for r in experiment['results']:
 q=r['question']
 for p,z in r['policies'].items():
  good=next((x for x in z['checks']if x['accepted']),None);append('local',q,p,z['checks'],cards[good['contract']]if good else None)
for c in cards.values():
 q=dict(receiver=c['receiver']+'-changed',target=c['outputs'][0],family=c['family']);append('hostile',q,'typed-current-diverse',[dict(accepted=False,reason='literal receiver mismatch',contract=c['id'])])
 q=dict(receiver=c['receiver'],target='larger-original-interface',family=c['family']);append('partial',q,'typed-current-diverse',[dict(accepted=False,reason='unprovided larger-target producer',contract=c['id']),dict(accepted=True,reason='requested retain-local-operand with explicit residual',contract=c['id'])],c)
put(T/'episodes-v2.json',dict(schema='Theory423TrajectoryEpisodes-v1',episodes=episodes,search=pin(D/'search-experiment-v2.json'),automatic_promotions=0))
canonical_rows=[];seen={}
for i,e in enumerate(episodes):
 key=(e['lineage'],e['case'],e['source_interface'],e['target_interface'])
 if key not in seen:seen[key]=len(canonical_rows);canonical_rows.append(dict(lineage=e['lineage'],case=e['case'],source=e['source_interface'],target=e['target_interface'],episode_indices=[],terminal_by_policy={}))
 x=canonical_rows[seen[key]];x['episode_indices'].append(i);x['terminal_by_policy'][e['policy']]=e['terminal']
put(T/'canonical-trajectories-v2.json',dict(records=canonical_rows,raw_records=len(episodes),canonical_records=len(canonical_rows),mathematical_families=7,unavailable_original_marking_control=1,training_rows=0,consumer_copies_quotiented=True,source_family_ESS_upper_bound=7,automatic_promotions=0))
eval=dict(schema='Theory423TrajectoryEvaluation-v1',search_metrics=experiment['metrics'],equal_cap=dict(checker_calls=3,constructors=1),actual_new_constructor_calls=5,shared_service_receipts_are_single_executions=True,hostile_receiver_abstentions=7,hostile_receiver_cases=7,useful_partials=7,full_original_target_completions=0,temporal_holdout=dict(producers_campaign=423,predecessor_campaign=422,training_rows=0,author_informed=True,generalization_claim=False),whole_lineage_holdouts=[dict(lineage=c['family'],local_cases=1,hostile_cases=1,partial_cases=1,trained_on_lineage=False,parameters_fitted=0)for c in cards.values()],leakage_audit=dict(ranking_features=['literal receiver','requested output sort','summary token overlap'],excluded_features=['filenames','work numbers','benchmark verdicts'],provenance_metadata_not_features=['record identifiers','campaign version'],explicit_current_producer_preference='campaign version is disclosed procedural preference, not a learned feature',manual_registry_annotation=True,unannotated_historical_candidates_are_unresolved=True,training_ESS=0),RL_gate='CLOSED: no fitted model, independent held-out relevance labels or demonstrated learned gain',automatic_promotions=0,default_changed=False)
put(T/'evaluation-v2.json',eval)
card=dict(schema='Theory423TrajectoryModelCard-v1',model='Transparent deterministic receiver and family routing; no fitted weights',training=False,RL=False,return_conditioning=False,evaluation=pin(T/'evaluation-v2.json'),canonical=pin(T/'canonical-trajectories-v2.json'),training_ESS=0,mathematical_family_ESS_upper_bound=7,manual_registry_annotation=True,default_change_recommended=False,limitation='This bounded current-contract diagnostic does not measure general semantic relevance. Aliases or service receipts are not independent examples.',automatic_promotions=0)
put(T/'model-card-v2.json',card);put(T/'manifest-v2.json',dict(schema='Theory423TrajectoryManifest-v1',protocol=pin(T/'prospective-protocol-v1.json'),episodes=pin(T/'episodes-v2.json'),canonical=pin(T/'canonical-trajectories-v2.json'),evaluation=pin(T/'evaluation-v2.json'),model_card=pin(T/'model-card-v2.json'),implementation=pin(T/'evaluate_v2.py'),authority='advisory, root review required',automatic_promotions=0));print('Exported',len(episodes),'raw',len(canonical_rows),'canonical')
