"""Validate actual418 sealed trajectories; canonical paths never alter raw hashes."""
import json,posixpath
from hashlib import sha256
from pathlib import PurePosixPath

def need(ok,message):
 if not ok:raise ValueError(message)
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
def canonical_path(path):
 need(type(path)is str and path and not PurePosixPath(path).is_absolute(),'Repository-relative pin required')
 out=posixpath.normpath(path);need(not out.startswith('../')and out!='..','Escaped repository pin')
 if out!=path:need(path.startswith('campaign-code/theory418/runtime/../trajectory/'),'Unreviewed noncanonical path')
 return out
def canonical_pin(ref):return dict(path=canonical_path(ref['path']),bytes=ref['bytes'],sha256=ref['sha256'])
def pin_tree(x,pin):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():need(pin(canonical_path(x['path']))==canonical_pin(x),'Changed evidence '+x['path'])
  for v in x.values():pin_tree(v,pin)
 elif type(x)is list:
  for v in x:pin_tree(v,pin)
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def validate(t,read,pin):
 rawread=read;read=lambda p:rawread(canonical_path(p))
 need(t['schema']=='Theory418TrajectoryEvaluation-v1'and t['status']=='PASS','Actual418 evaluation schema/status');zero(t,'evaluation');pin_tree(t,pin)
 for k in('training_performed','learned_model_used','readiness_gate','reinforcement_learning','return_conditioning','ranking_gain_claimed','policy_outputs_mutate_atlas'):need(t[k]is False,'Evaluation authority '+k)
 need(type(t['training_effective_sample_size'])is int and t['training_effective_sample_size']==0,'Training ESS')
 idx=read(t['canonical_trajectories']['path']);zero(idx,'index');pin_tree(idx,pin)
 need(idx['schema']=='Theory418CanonicalTrajectories-v1'and idx['training_ESS']==0,'Canonical authority')
 rows=idx['rows'];need(len(rows)==idx['canonical_cases']==t['canonical_cases']and len(rows)>0,'Canonical case quotient')
 need(len({r['case']for r in rows})==len(rows),'Duplicate canonical case')
 suite=read(t['versions']['suite']['path']);need(suite['before_execution']is True,'Prospective suite required');frozen={c['id']:c for c in suite['cases']};ancestry=suite['ancestry']
 policies=t['policy_results'];need(set(policies)==set(suite['policies'])=={'typed-forward','typed-reverse'},'Exact two symbolic policies');need(set(frozen)=={r['case']for r in rows},'Frozen case coverage')
 consumed=set();by_policy={};partials={};executed=set();terminals=('validated','useful-partial','invalid','bounded-no-path');calls=0;pair_costs={}
 for name,policy in policies.items():
  outcomes=policy['outcomes'];need(len(outcomes)==len(rows)==policy['cases'],'Policy case coverage');table={o['case']:o for o in outcomes};need(len(table)==len(rows)and set(table)==set(frozen),'Policy identity coverage');by_policy[name]=table
  for o in outcomes:
   c=frozen[o['case']];need(o['family']==c['family']and o['case_class']==c['kind'],'Frozen typed case binding')
   need(type(o['checker_calls'])is int and type(o['checker_budget'])is int and 0<=o['checker_calls']<=o['checker_budget']==c['budget'],'Callback budget')
   row=next(r for r in rows if r['case']==o['case']);need(o['trace']in row['traces']and row['quotient_size']==2 and row['independent_training_episode']is False,'Canonical trace binding');need(row['coarse_ancestry']==ancestry[o['family']],'Ancestry quotient')
   key=canonical_path(o['trace']['path']);need(key not in consumed,'Trace reused');consumed.add(key);tr=read(key);zero(tr,'trace');pin_tree(tr,pin)
   need(tr['schema']=='AtlasTrajectory-v1'and tr['trajectory_id']==name+'-'+o['case'],'Trace identity')
   for left,right in [('checker_requests','checker_calls'),('checker_budget','checker_budget'),('terminal_class','terminal_class')]:need(tr[left]==o[right],'Trace/outcome differs '+left)
   need(tr['versions']==t['versions']and tr['source_interface']==c['source_schema']and tr['target_interface']==c['target_schema'],'Trace typed/version binding')
   need(tr['state_hashes']['before']==digest(c),'Original raw case digest changed')
   need(tr['provenance']==dict(blind=False,retrieval=False,model=None,manual_decision=False)and tr['authority_before']=='candidate','Trace authority')
   need(o['terminal_class']in terminals,'Unknown terminal');ex=read(tr['execution']['path'])if tr['execution']is not None else None
   need(o['output_digest']==tr['state_hashes']['after']==digest(ex),'Original raw execution digest changed')
   need(tr['primitive_costs']==dict(producer_service_calls=o['checker_calls']),'Declared primitive service call count');pair_costs[name,o['case']]=tr['primitive_costs']
   signatures=suite['signatures']if name=='typed-forward'else list(reversed(suite['signatures']))
   visible=[s for s in signatures if c['kind']!='temporal' and not(c['kind']=='whole-lineage'and s['ancestry']==ancestry[c['family']])]
   need(tr['initial_visible_atlas_slice']==[dict(source_schema=s['source_schema'],target_schema=s['target_schema'])for s in visible],'Exact visible typed slice')
   if c['kind']in('temporal','whole-lineage','zero-budget'):need(ex is None and o['checker_calls']==0 and o['terminal_class']=='bounded-no-path','Holdout/zero abstention')
   else:
    need(ex is not None and o['checker_calls']==1 and len(tr['actions'])==1,'Actual service action required')
    action=tr['actions'][0];request=read(c['request']['path']);need(action['input_digest']==digest(request)and action['output_digest']==digest(ex),'Action request/output digest')
    need(action['operation_signature']==[c['source_schema'],c.get('allowed_partial_target',c['target_schema'])],'Actual supplied action signature')
    need(action['guard_accepted']is(c['kind']!='hostile'),'Hostile exact guard response')
    if c['kind']=='hostile':need(o['terminal_class']=='invalid','Hostile route did not reject')
    elif c['kind']=='useful-partial':need(o['terminal_class']=='useful-partial'and tr['useful_partial_construction']==tr['execution']and tr['residual_AST'],'Actual partial and missing marked-cycle residual')
    else:need(o['terminal_class']=='validated'and tr['useful_partial_construction']is None,'Changed positive classification')
   if o['checker_calls']:executed.add(ancestry[o['family']])
  counts={k:sum(o['terminal_class']==k for o in outcomes)for k in terminals};need(counts==policy['terminal_classes'],'Policy terminal aggregate');partials[name]=counts['useful-partial'];need(policy['checker_calls']==sum(o['checker_calls']for o in outcomes),'Policy callback aggregate');need(policy['allocated_budget']==sum(o['checker_budget']for o in outcomes),'Allocated budget');calls+=policy['checker_calls']
 names=list(by_policy);a,b=by_policy.values()
 for case in frozen:
  for k in('checker_budget','checker_calls','terminal_class','output_digest'):need(a[case][k]==b[case][k],'Equal-budget comparison differs '+k)
  need(pair_costs[names[0],case]==pair_costs[names[1],case],'Paired declared primitive costs')
 need(len(consumed)==sum(len(r['traces'])for r in rows)==idx['raw_records']==t['raw_trajectory_records'],'Trace coverage')
 need(calls==t['actual_checker_calls'],'Actual callbacks');need(len(executed)==t['canonical_mathematical_families']==t['coarse_ancestry_groups']==idx['coarse_ancestries'],'Mathematical ancestry count');need(len(ancestry)==idx['operational_families'],'Operational families')
 leak=t['leakage_audit'];need(leak['no_fitting']is True and leak['companions_one_family']is True and leak['future_outputs_in_features']is False and leak['training_performed']is False,'Leakage authority')
 need(leak['feature_whitelist']==['declared source and target types','visible legal action','checker budget','fixed forward or reverse order'],'Feature whitelist')
 need(all(k in t['bounded_no_path']for k in('atlas','grammar','visible_slice','model','budget','reopening'))and t['bounded_no_path']['reopening'],'Bounded no-path reopening');need(t['comparison_limit']and t['readiness_failure']and t['equal_budget_comparison'],'Cost/readiness limitations')
 return dict(canonical_trajectory_states=len(rows),symbolic_trajectory_traces=len(consumed),actual_policy_checker_calls=calls,executed_mathematical_families=len(executed),training_ESS=0,readiness_gate=False,useful_partials_by_policy=partials)
