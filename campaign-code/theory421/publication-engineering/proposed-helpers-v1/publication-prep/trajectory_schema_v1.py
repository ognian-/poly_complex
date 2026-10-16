"""Validate actual420 branching trajectories without rewriting their raw receipts."""
import json,posixpath,copy,re
from hashlib import sha256
from pathlib import PurePosixPath
from collections import Counter
D='campaign-code/theory421/'
def need(ok,message):
 if not ok:raise ValueError(message)
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
def canonical_path(path):
 need(type(path)is str and path,'Literal evidence path required')
 if PurePosixPath(path).is_absolute():
  need(path=='/home/ogi-agent/github/poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex','Unreviewed absolute source pin');return path
 need(posixpath.normpath(path)==path and '..'not in PurePosixPath(path).parts,'Noncanonical/escaped repository pin');return path
def canonical_pin(ref):return dict(path=canonical_path(ref['path']),bytes=ref['bytes'],sha256=ref['sha256'])
def pin_tree(x,pin):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():need(pin(canonical_path(x['path']))==canonical_pin(x),'Changed evidence '+x['path'])
  for v in x.values():pin_tree(v,pin)
 elif type(x)is list:
  for v in x:pin_tree(v,pin)
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def compared_output(response,pin):return copy.deepcopy(response.get('output',response))
def validate(t,read,pin):
 """Reconstruct the actual421 finite typed experiment, without executing services."""
 need(t['schema']=='Theory421TrajectoryEvaluation-v1'and t['status']=='PASS','Current trajectory schema/status');zero(t,'evaluation');pin_tree(t,pin)
 protocol=read(D+'trajectory/prospective-protocol-v1.json');idx=read(D+'trajectory/canonical-trajectories-v1.json');model=read(D+'trajectory/model-card-v1.json');raw=read(idx['episodes']['path']);frozen=read(D+'trajectory/frozen-cases-v1.json')
 for x,n in [(protocol,'protocol'),(idx,'canonical'),(model,'model'),(raw,'episodes'),(frozen,'frozen cases')]:zero(x,n);pin_tree(x,pin)
 need(protocol['schema']=='Theory421TrajectoryProspectiveProtocol-v1'and idx['schema']=='Theory421CanonicalTrajectories-v1'and raw['schema']=='Theory421TypedEpisodes-v1','Exact current experiment')
 need(protocol['training']is False and protocol['reinforcement_readiness']is False and model['training']is False and model['reinforcement']is False and t['training_effective_sample_size']==0,'No training or learning authority')
 need(t['readiness']['RL']is False and t['readiness']['supervised_update']is False,'Readiness remains closed')
 need(protocol['candidate_producers_already_known']is True and protocol['design_is_not_a_blind_discovery_experiment']is True and t['temporal_holdout']['blind']is False and t['temporal_holdout']['trained_on_current']is False and(t['temporal_holdout']['prior_producer_campaign'],t['temporal_holdout']['producer_campaign'])==(420,421),'Actual nonblind temporal partition')
 policies=protocol['baselines'];need(policies==['typed-receiver-first','shortest-route-first']and protocol['checker_budget_per_episode']==t['equal_budget_per_episode']==2,'Exact symbolic policies and equal checker budget')
 records=idx['records'];episodes=raw['episodes'];cases=frozen['cases'];need(len(records)==len(cases)==t['canonical_records']==12 and len(episodes)==t['raw_episodes']==24,'Exact current episode/case count')
 need(sorted(i for r in records for i in r['episode_indices'])==list(range(len(episodes))),'Canonical companion partition')
 families=set(protocol['families']);need(families=={'fractional-selected-laplace','GEM-tail','a5-cyclotomic','moment-ternary','octic-marked-recipe'},'Exact current families')
 contracts=read(D+'runtime/candidate-service-contract-proposals-v2.json')['services'];byfamily={s['family']:s for s in contracts};need(set(byfamily)==families,'Exact current family/contract map')
 types={'fractional-selected-laplace':('selected-Gamma-Laplace','complex-interval'),'GEM-tail':('external-iid-Gamma-GEM','unconditional-tail-certificate'),'a5-cyclotomic':('original-A5-crystal','finite-precision-cyclotomic-action'),'moment-ternary':('original-cellular-moment','arity-three-homotopy'),'octic-marked-recipe':('named-Fermat-V1','rational-equation-recipe')}
 partial={'GEM-tail':{'bounded-error-stopping-wrapper':'Certified finite-prefix arithmetic, fixed probing rule or summable error allocation, and actual iid tape producer remain.'},'octic-marked-recipe':{'integral-marked-cycle':'Original 24-dimensional integral comparison and saturation remain; rational V1 output is retained.'}}
 # Match the writer's literal default ASCII canonical serialization for hashes.
 hd=lambda x:sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
 totals={p:Counter()for p in policies}
 for rec,case in zip(records,cases):
  zero(rec,'canonical record');q=rec['case_request'];need(q==case['request']and rec['terminal']==case['expected']and rec['trajectory_id']=='t421-route-'+case['id'],'Canonical frozen request differs')
  family=rec['family'];need(family in families and q['family']==family and q['max_checks']==2 and rec['manual_adjudication_pending']is True,'Canonical family/budget/authority')
  need(rec['environment']==pin(D+'trajectory/typed_actions_v1.py')and rec['protocol']==pin(D+'trajectory/prospective-protocol-v1.json'),'Actual typed environment/protocol')
  companions=[episodes[i]for i in rec['episode_indices']];need(len(companions)==2 and {e['policy']for e in companions}==set(policies),'Exact two companion policies')
  for e in companions:
   zero(e,'episode');p=e['policy'];need(read(e['request']['path'])==q and e['family']==family and e['case_id']==case['id'],'Episode request identity')
   src,out=types[family];need(q['source_type']==src,'Frozen source type');target=q['target_type'];terminal='validated-scoped'if target==out else('useful-partial'if target in partial.get(family,{})else'invalid');missing=None if terminal=='validated-scoped'else(partial[family][target]if terminal=='useful-partial'else'Actual typed producer for requested target')
   calls=int(terminal!='invalid');need(e['terminal']==terminal==rec['terminal']and e['remaining']==missing and e['actual_checker_calls']==calls and e['checker_cap']==2,'Typed guard/partial/checker count differs')
   need(e['authority_before']=='candidate'and e['authority_after']=='candidate; manual root admission required','No trajectory promotion')
   need(e['construction_ast']==dict(action='checked-instance',service_contract=byfamily[family]['id'],request_digest=hd(q['request']))and e['state_before']==hd(q),'Exact typed AST and state')
   actions=[dict(action='exact-receiver-constructor',target=out,cost=1),dict(action='unprovided-generalized-cast',target=target,cost=0)]
   ranked=sorted(actions,key=(lambda x:(x['target']!=target,x['cost']))if p=='typed-receiver-first'else(lambda x:(x['cost'],x['target'])))
   events=[];initial=dict(source_type=src,target_type=target,request=q['request'],remaining_checks=2)
   def add(action,result,detail):events.append(dict(action=action,result=result,detail=detail,state_hash=hd(dict(initial,events=events)),automatic_promotions=0))
   add('rank','candidate-only',ranked);add('authority-guard','rejected','The generalized cast has no supplied exact map and is rejected before execution; rank does not certify it.')
   if terminal=='invalid':add('target-guard','rejected','The exact constructor does not have the requested output authority or target type.')
   need(e['guard_events']==events,'Reconstructed exact deterministic guard events differ')
   plan=dict(terminal=terminal,execute=bool(calls),events=events,checker_calls=calls,missing=missing,automatic_promotions=0)
   need(e['state_after']==hd(dict(q,plan=plan,response=e['response'])),'Exact final typed state differs')
   if calls:
    response=read(e['response']['path']);zero(response,'checker response');need(response['status']=='PASS'and response['native_composable']is False,'Checked response status/authority')
   else:need(e['response']is None,'Guard rejection fabricated a checker result')
   c=totals[p];c['episodes']+=1;c['checker_calls']+=calls;c['scoped_routes']+=terminal=='validated-scoped';c['useful_partial']+=terminal=='useful-partial';c['hostile_abstentions']+=terminal=='invalid'
  need(companions[0]['terminal']==companions[1]['terminal'],'Companion outcomes differ')
 need(set(t['metrics'])==set(policies),'Exact metrics policies')
 for p,c in totals.items():
  m=t['metrics'][p]
  for k,v in c.items():need(type(m[k])is int and m[k]==v,'Actual metric '+p+'/'+k)
  need(m['guard_retention']==1 and m['first_useful_checker_calls']==1 and m['learned']is False,'Metric authority')
 groups=protocol['lineage_groups'];need(set(f for fs in groups.values()for f in fs)==families and sum(map(len,groups.values()))==len(families),'Lineage family quotient')
 need(set(t['whole_lineage_holdouts'])==set(groups),'Lineage partition differs')
 for g,fs in groups.items():need(t['whole_lineage_holdouts'][g]==dict(families=fs,episodes=sum(e['family']in fs for e in episodes),trained_on_group=False),'Actual whole-lineage holdout')
 need(len(groups)==t['independent_lineages']==t['conservative_lineage_effective_sample_size']==4 and len(families)==t['independent_families']==t['effective_sample_size_equal_family_weight']==5,'Actual family/lineage ESS')
 need(t['leakage_audit']['no_training']is True and t['leakage_audit']['companion_receipts_quotiented']is True,'Leakage boundary')
 return dict(canonical_trajectory_states=len(records),symbolic_trajectory_traces=len(episodes),actual_policy_checker_calls=sum(c['checker_calls']for c in totals.values()),executed_mathematical_families=len(families),training_ESS=0,operational_equal_family_ESS=len(families),readiness_gate=False,useful_partials_by_policy={p:c['useful_partial']for p,c in totals.items()})
