"""Validate actual420 branching trajectories without rewriting their raw receipts."""
import json,posixpath,copy,re
from hashlib import sha256
from pathlib import PurePosixPath
from collections import Counter
D='campaign-code/theory420/'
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
 need(t['schema']=='Theory420TrajectoryEvaluation-v1'and t['status']=='PASS','Current trajectory schema/status');zero(t,'evaluation');pin_tree(t,pin)
 protocol=read(D+'trajectory/prospective-protocol-v1.json');idx=read(D+'trajectory/canonical-trajectories-v1.json');model=read(D+'trajectory/model-card-v1.json')
 for x,n in [(protocol,'protocol'),(idx,'canonical'),(model,'model')]:zero(x,n);pin_tree(x,pin)
 need(protocol['schema']=='Theory420TrajectoryProspective-v1'and idx['schema']=='AtlasTrajectoryDataset-Theory420-v1'and idx['campaign']==420,'Exact current experiment')
 need(protocol['learned_component_enabled']is False and model['learned_component_enabled']is False and model['training_examples']==t['training_effective_sample_size']==0 and model['weights']is None and idx['model']is None,'No training or learning authority')
 need(protocol['baselines']==['shortest-direct','checkpoint-first']and protocol['checker_budget_per_episode']==t['equal_budget_per_episode']==4,'Exact policies and equal budgets')
 need(protocol['temporal_partition']=='development<=419; evaluation420'and protocol['whole_lineage_holdouts']==t['whole_lineage_holdouts']and len(protocol['whole_lineage_holdouts'])==t['independent_lineages']==t['conservative_lineage_effective_sample_size']==3,'Actual temporal and whole-lineage partition')
 need(t['equal_primitive_budget_vector']==dict(checkpoint_validation_source_steps=protocol['checkpoint_validation_source_step_budget_per_episode'],recorder_microsteps=protocol['recorder_microstep_budget_per_episode'])==dict(checkpoint_validation_source_steps=12000,recorder_microsteps=1000000),'Exact equal primitive budget vector')
 need(t['readiness'].startswith('CLOSED:')and t['genuinely_branching_fair_execution']is True and t['direct_equals_resumed']is True,'Readiness/branch assertion')
 records=idx['canonical'];need(len(records)==t['canonical_records']==5,'Exact canonical count')
 metrics={m['policy']:m for m in t['metrics']};need(set(metrics)==set(protocol['baselines']),'Metric policy partition')
 totals={p:Counter()for p in protocol['baselines']};families=set();raw=0;branch={}
 for record in records:
  family=record['family'];families.add(family);trs=record['alternative_trajectories'];need(record['companions']==len(trs)==2 and {tr['policy']for tr in trs}==set(totals),'Two exact companion policies')
  for tr in trs:
   raw+=1;p=tr['policy'];c=totals[p];need(tr['family']==family and tr['terminal']==record['terminal'],'Family/terminal mismatch')
   steps=tr['steps'];calls=0
   for st in steps:
    if 'checker'in st:
     checker=st['checker'];response=read(checker['response']['path']);pin_tree(checker,pin);need(checker['returncode']in (0,2),'Unexpected checker return')
     need(response['status']==st['result'],'Recorded checker outcome differs');calls+=1
     if 'automatic_promotions'in response:zero(response,'checker response')
     if 'native_composable'in response:need(response['native_composable']is False,'Detached checker became native')
    else:need(st['result']=='TYPE_GUARD_REJECTED'and st['checker_calls']==0 and bool(st['missing_producer']),'Exact typed missing producer required')
    if 'authority_after'in st:need(st['authority_after']=='computational-candidate','Trajectory promoted authority')
   need(calls==tr['checker_calls']and calls<=protocol['checker_budget_per_episode'],'Exact call count/budget')
   c['episodes']+=1;c['total_checker_calls']+=calls;c['useful_partial']+=tr['terminal']=='useful-partial';c['hostile_abstentions']+=tr.get('hostile_abstention',False);c['complete_conditional_route']+=tr.get('complete_route',False)
   if tr['terminal']=='useful-partial':need(tr['retained_residual'],'Partial result must preserve actual residual')
   if family=='recorder-Gamma'and tr.get('complete_route'):
    branch[p]=tr;need(tr['retained_residual']==['external iid law','infinite tail/cost','physical clock'],'Conditional Gamma receiver guards');need(tr['recorder_microsteps']==425762 and tr['recorder_microsteps']<=protocol['recorder_microstep_budget_per_episode']and tr['checkpoint_validation_source_steps']<=protocol['checkpoint_validation_source_step_budget_per_episode'],'Actual21bit recorder and primitive budgets')
  if family!='recorder-Gamma':
   a,b=trs;need(a['checker_calls']==b['checker_calls']==1 and a['steps'][0]['checker']['response']['sha256']==b['steps'][0]['checker']['response']['sha256'],'Equal local receiver outcomes')
 need(raw==t['raw_episodes']==10 and len(families)==t['independent_families']==t['effective_sample_size_equal_family_weight']==model['effective_sample_size']==4,'Operational family quotient/count')
 need(families=={'recorder-Gamma','conditional-entropy','selected-laplace','adaptive-cech-fv'},'Exact operational families')
 need(set(branch)==set(totals)and branch['shortest-direct']['checker_calls']==2 and branch['checkpoint-first']['checker_calls']==3,'Actual branching path counts')
 need(t['recorder_work']==[dict(policy=p,recorder_microsteps=branch[p]['recorder_microsteps'],checkpoint_validation_source_steps=branch[p]['checkpoint_validation_source_steps'])for p in protocol['baselines']],'Reported recorder work differs from canonical branch execution')
 a,b=branch['shortest-direct'],branch['checkpoint-first'];need(a['final_payload']==b['final_payload']and a['steps'][-1]['checker']['response']['sha256']==b['steps'][-1]['checker']['response']['sha256'],'Direct/resume final Gamma agreement')
 need([s['action']['name']for s in a['steps']]==['record-to-halt','indexed-prefix-to-Gamma-GEM']and[s['action']['name']for s in b['steps']]==['record-bounded-prefix','resume','indexed-prefix-to-Gamma-GEM'],'Actual distinct action paths')
 need(b['steps'][0]['result']=='budget-stop-reachable-checkpoint'and a['steps'][0]['before']==b['steps'][0]['before']and all(x['after']==y['before']for x,y in zip(b['steps'],b['steps'][1:])),'Reachable checkpoint chain')
 for p,c in totals.items():
  m=metrics[p]
  for k,v in c.items():need(type(m[k])is int and m[k]==v,'Actual metric '+p+'/'+k)
  need(m['wrong_promotions']==0 and m['budget_each']==4 and m['first_useful_fair_calls']==1,'Metric authority/budget')
 return dict(canonical_trajectory_states=5,symbolic_trajectory_traces=10,actual_policy_checker_calls=sum(c['total_checker_calls']for c in totals.values()),executed_mathematical_families=4,training_ESS=0,operational_equal_family_ESS=4,readiness_gate=False,useful_partials_by_policy={p:c['useful_partial']for p,c in totals.items()})
