"""Pure current-state trajectory view and exact staged inventory optimization."""
import subprocess

def need(ok,message):
 if not ok:raise ValueError(message)

def current_trajectory_check(t):
 need(type(t['automatic_promotions'])is int and t['automatic_promotions']==0,'Trajectory promotion boundary')
 need(t['schema']=='Theory413TrajectoryEvaluation-v1' and t['status']=='PASS','Wrong trajectory schema/status')
 for key in ('training_performed','learned_model_used','readiness_gate','reinforcement_learning','return_conditioning','ranking_gain_claimed'):
  need(t[key]is False,'Trajectory readiness/authority changed: '+key)
 need(type(t['training_effective_sample_size'])is int and t['training_effective_sample_size']==0,'Trajectory training authority changed')
 need(t['canonical_case_kind']=='typed-construction-state','Canonical state semantics must be explicit')
 for key in ('canonical_cases','raw_trajectory_records','canonical_mathematical_families','executed_mathematical_families'):
  need(type(t[key])is int and t[key]>=0,'Invalid trajectory count: '+key)
 need(t['executed_mathematical_families']<=t['canonical_mathematical_families']<=t['canonical_cases'],'Family/state count disagreement')
 policies=t['policy_results'];need(len(policies)>=2,'Two symbolic baselines required')
 budgets=[];traces=0;calls=0;terminals=('validated','useful-partial','invalid','bounded-no-path')
 for name,row in policies.items():
  outcomes=row['outcomes'];ids=[o['case']for o in outcomes]
  need(len(ids)==len(set(ids))==t['canonical_cases'],'Canonical case identities/count differ')
  for o in outcomes:
   need(type(o['checker_budget'])is int and type(o['checker_calls'])is int and 0<=o['checker_calls']<=o['checker_budget'],'Invalid checker budget/calls')
   need(o['terminal_class']in terminals,'Unknown terminal class')
  used=sum(o['checker_calls']for o in outcomes);allocated=sum(o['checker_budget']for o in outcomes)
  need(type(row['actual_checker_calls'])is int and row['actual_checker_calls']==used and type(row['allocated_checker_budget'])is int and row['allocated_checker_budget']==allocated,'Policy budget arithmetic differs')
  counts={key:sum(o['terminal_class']==key for o in outcomes)for key in terminals}
  need(row['terminal_classes']==counts,'Policy terminal display differs')
  budgets.append([(o['case'],o['checker_budget'],o['checker_calls'])for o in outcomes]);calls+=used;traces+=len(outcomes)
 need(all(b==budgets[0]for b in budgets),'Equal per-case allocated/actual budgets differ')
 need(traces==t['raw_trajectory_records'],'Raw trajectory count differs')
 audit=t['leakage_audit']
 need(audit['companion_receipts_grouped']is True and audit['first_origin_claim']is False,'Family/leakage boundary changed')
 need(all(key in t for key in ('temporal_holdout','whole_lineage_holdout','bounded_no_path','comparison_limit')),'Missing holdout/no-path qualifications')
 return dict(canonical_trajectory_states=t['canonical_cases'],symbolic_trajectory_traces=traces,actual_policy_checker_calls=calls,executed_mathematical_families=t['executed_mathematical_families'],training_ESS=0,readiness_gate=False)

def changed_paths(root,base,run=subprocess.run,check_output=subprocess.check_output):
 """Index-vs-base equals worktree-vs-base only with a fresh clean worktree proof."""
 def unchanged():
  result=run(['git','diff','--quiet'],cwd=root)
  need(result.returncode in (0,1),'Unable to inspect unstaged differences')
  return result.returncode==0
 if unchanged():
  paths=check_output(['git','diff','--cached','--no-renames','--name-only','-z',base],cwd=root)
  if unchanged():return paths
 return check_output(['git','diff','--no-renames','--name-only','-z',base],cwd=root)
