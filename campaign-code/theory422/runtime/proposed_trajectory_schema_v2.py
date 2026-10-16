"""Suggested publication adapter; root must review and install separately."""
import json,copy,re,posixpath
from hashlib import sha256
from pathlib import PurePosixPath
D='campaign-code/theory422/'
def need(ok,m):
 if not ok:raise ValueError(m)
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
def canonical_path(p):
 need(type(p)is str and p and not PurePosixPath(p).is_absolute()and posixpath.normpath(p)==p and '..'not in PurePosixPath(p).parts,'Contained literal pin required');return p
def canonical_pin(r):return dict(path=canonical_path(r['path']),bytes=r['bytes'],sha256=r['sha256'])
def pin_tree(x,pin):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():need(pin(canonical_path(x['path']))==canonical_pin(x),'Changed evidence '+x['path'])
  for v in x.values():pin_tree(v,pin)
 elif type(x)is list:
  for v in x:pin_tree(v,pin)
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def compared_output(x,pin):return copy.deepcopy(x.get('output',x))
def validate_historical(t,read,pin):
 zero(t,'trajectory');need(t['schema']=='Theory422TrajectoryEvaluation-v1'and t['equal_caps']==dict(checker_calls_per_episode=2,constructor_calls_per_episode=1),'Actual422 typed schema/budget')
 need(t['learned_policy']is False and t['RL_enabled']is False and t['return_conditioning_enabled']is False,'No trained/return/RL model')
 ed=read(D+'trajectory/episodes-v1.json');cd=read(D+'trajectory/canonical-trajectories-v1.json');sd=read(D+'trajectory/state-reconstruction-v1.json');pin_tree(ed,pin);pin_tree(sd,pin)
 es=ed['episodes'];need(len(es)==30 and len(cd['records'])==15 and len(sd['states'])==30,'Actual canonical grouping')
 for i,e in enumerate(es):
  zero(e,'episode');need(e['checker_calls']==len(e['steps'])<=2 and 0<=e['constructor_calls']<=1,'Actual episode caps')
  states=sd['states'][i];need(states['episode_index']==i and len(states['states'])==len(e['steps']),'State reconstruction indices')
  calls=0
  for step,st in zip(e['steps'],states['states']):
   need(digest(st['before'])==step['state_before']and digest(st['after'])==step['state_after'],'Exact full state hashes')
   if step['guard_passed']:
    calls+=1;out=read(step['response']['path']);req=read(step['request']['path']);zero(out,'actual response')
    need(out['status']=='CHECKED-INSTANCE'and out['native_composable']is False and out['request_sha256']==digest(req)and step['exit_code']==0,'Actual supplied constructor result')
  need(calls==e['constructor_calls'],'Actual constructor call count')
  if e['case']=='hostile':need(calls==0 and e['terminal']=='bounded-no-path','Hostile abstention')
  else:need(calls==1 and e['terminal']==('validated-local-instance'if e['case']=='valid'else'useful-partial'),'Local/partial boundary')
 for r in cd['records']:
  ee=[es[i]for i in r['episode_indices']];need(len(ee)==2 and all((e['family'],e['case'],e['terminal'])==(r['family'],r['case'],r['terminal'])for e in ee),'Canonical family/case grouping')
 metrics={}
 for policy in t['metrics']:
  ee=[e for e in es if e['policy']==policy];metrics[policy]=dict(episodes=len(ee),local_success=sum(e['terminal']=='validated-local-instance'for e in ee),useful_partial=sum(e['terminal']=='useful-partial'for e in ee),hostile_abstention=sum(e['case']=='hostile'and e['constructor_calls']==0 for e in ee),checker_calls=sum(e['checker_calls']for e in ee),constructor_calls=sum(e['constructor_calls']for e in ee))
 need(metrics==t['metrics'],'Metrics recompute exactly');need(len({e['family']for e in es})==5 and len({e['lineage']for e in es})==4,'Actual family and lineage counts')
 return dict(status='PASS',executed_mathematical_families=5,canonical_records=15,independent_lineages=4,useful_partials_by_policy={p:m['useful_partial']for p,m in metrics.items()},state_reconstruction=pin(D+'trajectory/state-reconstruction-v1.json'),automatic_promotions=0)


def validate(t,read,pin):
 zero(t,'current trajectory view');need(t['schema']=='Theory422TrajectoryEvaluation-v2','Current explicitly qualified trajectory view')
 old_ref=t['historical_evaluation'];need(old_ref==pin(D+'trajectory/evaluation-v1.json'),'Exact original execution evaluation')
 old=read(old_ref['path']);expected=copy.deepcopy(old);expected.update(schema='Theory422TrajectoryEvaluation-v2',historical_evaluation=old_ref,runtime_version_qualification=pin(D+'trajectory/runtime-version-qualification-v1.json'),actual_runtime_version=1,current_candidate_runtime_version=2,current_version_trajectory_execution=False)
 need(t==expected,'No historical outcomes or versions silently rewritten')
 qualification=read(t['runtime_version_qualification']['path']);pin_tree(qualification,pin);zero(qualification,'version qualification')
 need(qualification['actual_old_episodes_reexecuted']is False and qualification['current_service_execution_claimed_for_old_episodes']is False,'Historical execution boundary')
 need(qualification['historical_wrapper']==pin(D+'runtime/checked_candidates_v1.py')and qualification['current_wrapper']==pin(D+'runtime/checked_candidates_v2.py'),'Exact old/current implementation identities')
 result=validate_historical(old,read,pin);result['historical_runtime_version']=1;result['current_runtime_version']=2;result['current_version_trajectory_execution']=False;result['version_qualification']=t['runtime_version_qualification'];return result
