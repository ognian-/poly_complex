"""Read-only validation of actual417 case-quotiented trajectory receipts."""
import json
from hashlib import sha256

def need(ok,message):
 if not ok:raise ValueError(message)
def zero(x,label):need(type(x.get('automatic_promotions'))is int and x['automatic_promotions']==0,label+' promotion boundary')
def pin_tree(x,pin):
 if type(x)is dict:
  if {'path','bytes','sha256'}<=x.keys():need(pin(x['path'])=={k:x[k]for k in('path','bytes','sha256')},'Changed evidence '+x['path'])
  for v in x.values():pin_tree(v,pin)
 elif type(x)is list:
  for v in x:pin_tree(v,pin)
def digest(x):return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode()).hexdigest()
def validate(t,read,pin):
 need(t['schema']=='Theory417TrajectoryEvaluation-v1'and t['status']=='PASS','Actual417 evaluation schema/status');zero(t,'evaluation');pin_tree(t,pin)
 for k in('training_performed','learned_model_used','readiness_gate','reinforcement_learning','return_conditioning','ranking_gain_claimed','policy_outputs_mutate_atlas'):need(t[k]is False,'Evaluation authority '+k)
 need(type(t['training_effective_sample_size'])is int and t['training_effective_sample_size']==0,'Training ESS')
 idx=read(t['canonical_trajectories']['path']);zero(idx,'index');pin_tree(idx,pin)
 need(idx['schema']=='Theory417CanonicalTrajectories-v1'and idx['training_ESS']==0 and idx['statistical_independence_claim']is False,'Canonical quotient authority')
 rows=idx['rows'];need(len(rows)==idx['canonical_cases']==t['canonical_cases']==39,'Canonical39case quotient')
 need(len({r['case']for r in rows})==len(rows),'Duplicate canonical case')
 policies=t['policy_results'];need(set(policies)=={'typed-forward-full-scan','typed-reverse-full-scan'},'Exact two symbolic policies')
 suite=read(t['versions']['suite']['path']);need(suite['before_execution']is True,'Prospective suite required');frozen={c['id']:c for c in suite['cases']};ancestry=suite['ancestry']
 need(set(frozen)=={r['case']for r in rows},'Frozen case coverage')
 consumed=set();by_policy={};partials={};executed=set();terminals=('validated','useful-partial','invalid','bounded-no-path');calls=0
 for name,policy in policies.items():
  outcomes=policy['outcomes'];need(len(outcomes)==len(rows)==policy['cases'],'Policy case coverage');table={o['case']:o for o in outcomes};need(len(table)==len(rows)and set(table)==set(frozen),'Policy identity coverage');by_policy[name]=table
  for o in outcomes:
   c=frozen[o['case']];need(o['family']==c['family']and o['case_class']==c['kind'],'Frozen typed case binding')
   need(type(o['checker_calls'])is int and type(o['checker_budget'])is int and 0<=o['checker_calls']<=o['checker_budget']==c['checker_budget'],'Callback budget')
   row=next(r for r in rows if r['case']==o['case']);need(o['trace']in row['traces']and row['quotient_size']==2 and row['independent_training_episode']is False,'Canonical trace binding')
   need(row['mathematical_family']==row['coarse_ancestry']==ancestry[o['family']],'Ancestry quotient')
   key=o['trace']['path'];need(key not in consumed,'Trace reused');consumed.add(key);tr=read(key);zero(tr,'trace')
   need(tr['schema']=='AtlasTrajectory-v1'and tr['trajectory_id']==name+'-'+o['case'],'Trace identity')
   for left,right in [('checker_requests','checker_calls'),('checker_budget','checker_budget'),('terminal_class','terminal_class'),('primitive_costs','primitive_costs'),('output_digest','output_digest'),('authority_after','authority_after')]:need(tr[left]==o[right],'Trace/outcome differs '+left)
   need(tr['versions']==t['versions']and tr['source_interface']==c['source_schema']and tr['target_interface']==c['target_schema'],'Trace typed/version binding')
   need(tr['state_hashes']['before']==digest(c),'Trace initial-state digest')
   need(tr['provenance']==dict(blind=False,retrieval=False,model=None,manual_decision=False)and tr['authority_before']=='candidate','Trace provenance/authority')
   need(o['terminal_class']in terminals and row['terminals']==[o['terminal_class']],'Canonical terminal')
   ex=read(tr['execution']['path'])if tr['execution']is not None else None
   need(tr['output_digest']==tr['state_hashes']['after']==digest(ex),'Execution output digest')
   if c['kind']in('temporal','whole-lineage','zero-budget','callback-zero'):
    need(ex is None and o['checker_calls']==0 and o['terminal_class']=='bounded-no-path','Holdout/zero action abstention')
   if c['kind']=='temporal':need(tr['initial_visible_atlas_slice']==[],'Temporal mask')
   if c['kind']=='whole-lineage':
    forbidden={(s['source_schema'],s['target_schema'])for s in suite['signatures']if s['ancestry']==ancestry[c['family']]}
    need(not forbidden&{(s['source_schema'],s['target_schema'])for s in tr['initial_visible_atlas_slice']},'Whole-current-ancestry mask')
   if c['kind']in('hostile','changed-K3','nonrelation','changed-factor-ideal','boolean-factor'):need(o['terminal_class']=='invalid','Hostile route did not reject')
   if ex is not None and c['family']=='native':
    result=ex['result'];need(result['checker_calls']==o['checker_calls']and ex['primitive_costs']==o['primitive_costs']and result['events']==tr['actions'],'Native callback/cost/actions projection')
    need(result['partial_constructions']==tr['useful_partial_constructions'],'Native retained partial differs')
    if o['terminal_class']=='useful-partial':need(bool(tr['useful_partial_constructions']),'Missing actual retained function')
   if o['checker_calls']:executed.add(ancestry[o['family']])
  counts={k:sum(o['terminal_class']==k for o in outcomes)for k in terminals};need(counts==policy['terminal_classes'],'Policy terminal aggregate');partials[name]=counts['useful-partial']
  need(policy['actual_checker_calls']==policy['checker_calls']==sum(o['checker_calls']for o in outcomes),'Policy callback aggregate');need(policy['allocated_checker_budget']==sum(o['checker_budget']for o in outcomes),'Allocated budget aggregate');calls+=policy['actual_checker_calls']
 a,b=by_policy.values()
 for case in frozen:
  for k in('checker_budget','checker_calls','primitive_costs','terminal_class','output_digest'):need(a[case][k]==b[case][k],'Equal-checker-budget comparison differs '+k)
 need(len(consumed)==sum(len(r['traces'])for r in rows)==idx['raw_records']==t['raw_trajectory_records']==78,'Trace coverage')
 need(calls==t['actual_checker_calls']==54,'Actual total callbacks')
 need(len(executed)==t['executed_mathematical_families']==t['canonical_mathematical_families']==idx['canonical_mathematical_families']==3,'Coarse mathematical ancestry count')
 need(len(set(ancestry))==t['operational_targets']==idx['operational_families']==6,'Operational targets')
 a=t['leakage_audit'];need(a['no_fitting']is True and a['companions_one_family']is True and a['future_outputs_in_features']is False and a['independent_generalization_claim']is False,'Leakage authority')
 need(a['feature_whitelist']==['declared typed source/target signature','visible action','remaining checker budget','fixed forward/reverse order'],'Feature whitelist')
 need(t['temporal_holdout']['unseen_research_claim']is False and t['whole_lineage_holdout']['hidden_ancestry_complete_claim']is False,'Holdout overclaim')
 need(all(k in t['bounded_no_path']for k in('atlas','grammar','visible_slice','model','budget','reopening'))and t['bounded_no_path']['reopening'],'Bounded no-path reopening')
 need(t['primitive_budget_limitation']and t['comparison_limit']and t['readiness_failure'],'Cost/readiness limitations')
 return dict(canonical_trajectory_states=len(rows),symbolic_trajectory_traces=len(consumed),actual_policy_checker_calls=calls,executed_mathematical_families=len(executed),training_ESS=0,readiness_gate=False,useful_partials_by_policy=partials)
