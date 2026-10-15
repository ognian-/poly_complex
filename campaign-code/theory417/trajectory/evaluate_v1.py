"""Evaluation only: frozen typed forward/reverse ranks, same exact checker budgets."""
from pathlib import Path
import sys,copy,json,datetime,subprocess
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'campaign-code/theory417/runtime'));sys.path.insert(0,str(ROOT/'apoly'))
from common417_v1 import *
import native_suite_v2 as native
import checked_source_service as core
import checked_source_service_qualified as qualified
from theory261_search import digest
T=ROOT/'campaign-code/theory417/trajectory'
def write(name,x):return put('../trajectory/'+name,x)

def main():
 services=read(D/'candidate-service-contract-proposals-v1.json')['services'];by={s['family']:s for s in services}
 ancestry={'principal174':'catalog-geometry','product312':'catalog-geometry','native':'catalog-geometry','selected-offset-mellin':'selected-gamma-law','gamma-gem-prefix':'selected-gamma-law','normal-ancillary-entropy':'quantum-entropy'}
 signatures=[dict(family=s['family'],source_schema=s['input_schema'],target_schema=s['output_schema'],ancestry=ancestry[s['family']])for s in services]+[dict(family='native',source_schema='explicit-relation-and-fixed-factor',target_schema=native.C.OUTPUT,ancestry=ancestry['native'])]
 cases=[]
 for s in services:
  for kind,budget in [('changed',1),('hostile',1),('zero-budget',0),('temporal',1),('whole-lineage',1)]:
   r=s['hostile' if kind=='hostile' else 'changed'];cases.append(dict(id=s['family']+'-'+kind,family=s['family'],kind=kind,checker_budget=budget,request=r,source_schema=s['input_schema'],target_schema=s['output_schema']))
 for c in read(D/'native/frozen-cases-v2.json')['cases']:
  cases.append(dict(id='native-'+c['name'],family='native',kind=c['name'],checker_budget=c['checker_budget'],given=c['given'],max_steps=c['max_steps'],source_schema=signatures[-1]['source_schema'],target_schema=signatures[-1]['target_schema']))
 for kind in ['temporal','whole-lineage']:
  cases.append(dict(id='native-'+kind,family='native',kind=kind,checker_budget=2,given=native.given(),max_steps=2,source_schema=signatures[-1]['source_schema'],target_schema=signatures[-1]['target_schema']))
 frozen=write('frozen-suite-v1.json',dict(schema='Theory417FrozenTrajectorySuite-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_execution=True,cases=cases,signatures=signatures,ancestry=ancestry,policies=['typed-forward-full-scan','typed-reverse-full-scan'],dependency_manifests=[s['dependency_manifest']for s in services],native_component=pin(D/'native_component_v1.py'),automatic_promotions=0))
 versions=dict(commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),atlas=pin('atlas-deltas/theory416/atlas/manifest.json'),grammar=pin('atlas-deltas/theory416/grammar-manifest.json'),configuration=pin(D/'search-current-snapshot-v1.json'),environment=pin(Path(__file__)),native=pin(D/'native_component_v1.py'),suite=frozen)
 policies={};alltraces=[];canonical=[]
 authority={'validated':'Exact checked instance on the stated receiver; candidate root admission remains separate.','invalid':'Guard-rejection receipt only; no claim of a constructed target.','useful-partial':'Only the explicitly retained constructed full174 function is checked; original product support or budget obligation remains.','bounded-no-path':'No construction within the exact visible slice and budget; no mathematical impossibility inference.'}
 for policy in ['typed-forward-full-scan','typed-reverse-full-scan']:
  outcomes=[];results={};order=signatures if policy.startswith('typed-forward') else list(reversed(signatures))
  for case in cases:
   visible=[s for s in order if not(case['kind']=='temporal') and not(case['kind']=='whole-lineage' and s['ancestry']==ancestry[case['family']])]
   # Hard source/target typing is performed before ranking. Campaign IDs and output evidence are not ranking features.
   eligible=[s for s in visible if s['source_schema']==case['source_schema'] and s['target_schema']==case['target_schema']]
   costs={};calls=0;execution=None;actions=[];partial={};residual=None
   if not eligible or case['checker_budget']==0:
    terminal='bounded-no-path';residual='No visible legal typed action or zero frozen checker budget.'
   elif case['family']=='native':
    out=native.execute(case['given'],case['checker_budget'],case['max_steps']);execution=out;result=out['result'];costs=out['primitive_costs'];calls=result['checker_calls'];actions=result['events'];partial=result['partial_constructions']
    if result['status']=='constructed':terminal='validated'
    elif result['status']=='obstructed' or(result['status']=='budget-stop' and partial):terminal='useful-partial'
    elif result['status']=='budget-stop':terminal='bounded-no-path'
    else:terminal='invalid'
    residual=result.get('result',{}).get('residual') if result.get('result')else result.get('planning_residuals')
   else:
    s=by[case['family']];request=qualified.strict_input(checked(case['request']));out,code=core.execute(s,request);execution=out;calls=1;costs={'producer_service_calls':1}
    terminal='validated' if code==0 else 'invalid';actions=[dict(operation=s['id'],input_digest=digest(request),output_digest=digest(out),guard_accepted=code==0)]
   exref=write('traces/'+policy+'-'+case['id']+'-execution-v1.json.gz',execution)if execution is not None else None
   trace=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+'-'+case['id'],campaign='Theory417',origin_class='source-conditioned-runtime-evaluation',versions=versions,source_interface=case['source_schema'],target_interface=case['target_schema'],initial_visible_atlas_slice=[dict(source_schema=s['source_schema'],target_schema=s['target_schema'])for s in visible],construction_AST=native.goal()if case['family']=='native'else dict(operation=case['family']),dependency_partial_order=[['construct-function','geometric-pullback']]if case['family']=='native'else [],state_hashes=dict(before=digest(case),after=digest(execution)),actions=actions,substitutions='Only explicitly named frozen input bindings.',guards=by[case['family']]['guards']if case['family']!='native'else ['No raw constructed function input','Fixed original K3 and F ideal','Last18 divisor coefficients zero for original352'],residual_AST=residual,native_realization_debt='Source-scoped service only'if case['family']!='native'else 'Candidate isolated two-rule interface; root admission pending',checker_requests=calls,checker_budget=case['checker_budget'],primitive_costs=costs,terminal_class=terminal,authority_before='candidate',authority_after=authority[terminal],execution=exref,output_digest=digest(execution),useful_partial_constructions=partial,provenance=dict(blind=False,retrieval=False,model=None,manual_decision=False),automatic_promotions=0)
   tr=write('traces/'+policy+'-'+case['id']+'-v1.json.gz',trace);alltraces.append(tr)
   row=dict(case=case['id'],case_class=case['kind'],family=case['family'],terminal_class=terminal,checker_calls=calls,checker_budget=case['checker_budget'],primitive_costs=costs,trace=tr,authority_after=authority[terminal],output_digest=digest(execution));outcomes.append(row);results[case['id']]=row
   print(policy,case['id'],terminal,calls,flush=True)
  counts={k:sum(r['terminal_class']==k for r in outcomes)for k in authority}
  policies[policy]=dict(cases=len(cases),outcomes=outcomes,checker_calls=sum(r['checker_calls']for r in outcomes),actual_checker_calls=sum(r['checker_calls']for r in outcomes),allocated_checker_budget=sum(r['checker_budget']for r in outcomes),terminal_classes=counts,useful_partials=counts['useful-partial'],selected_hostiles_rejected=counts['invalid'],complete_route_recovery='All visible supplied positive routes; no unknown-route or learned generalization inference.',results=results)
 a,b=policies.values()
 for case in cases:
  x=a['results'][case['id']];y=b['results'][case['id']]
  for field in ['terminal_class','checker_calls','checker_budget','primitive_costs','output_digest']:assert x[field]==y[field],(case['id'],field)
  canonical.append(dict(case=case['id'],family=case['family'],coarse_ancestry=ancestry[case['family']],quotient_size=2,terminals=[x['terminal_class']],traces=[x['trace'],y['trace']],independent_training_episode=False))
 for p in policies.values():p.pop('results')
 canon=write('canonical-trajectories-v1.json.gz',dict(schema='Theory417CanonicalTrajectories-v1',rows=canonical,raw_records=len(alltraces),canonical_cases=len(canonical),operational_families=6,coarse_ancestries=3,training_ESS=0,quotient='Policy-order duplicate outputs grouped; companion receipts and shared geometric/gamma ancestry are not independent samples.',automatic_promotions=0))
 leakage=dict(training_performed=False,no_fitting=True,future_outputs_in_features=False,feature_whitelist=['declared typed source/target signature','visible action','remaining checker budget','fixed forward/reverse order'],excluded=['campaign/work IDs','case IDs','file paths','source identities','response bytes','verdicts','family labels'],companions_one_family=True,independent_generalization_claim=False)
 ev=dict(schema='Theory417TrajectoryEvaluation-v1',status='PASS',versions=versions,policy_results=policies,canonical_trajectories=canon,raw_trajectory_records=len(alltraces),canonical_cases=len(canonical),canonical_mathematical_families=6,executed_mathematical_families=6,coarse_ancestry_groups=3,training_effective_sample_size=0,training_performed=False,learned_model_used=False,ranking_gain_claimed=False,policy_outputs_mutate_atlas=False,actual_checker_calls=sum(p['checker_calls']for p in policies.values()),equal_budget_comparison='Every case has identical callback budgets, callback counts, measured native matrix/constructor/pullback counts and exact output digests across both rankings. Service calls are separately counted; no universal primitive unit is invented.',primitive_budget_limitation='Analytic services retain exact producer-internal integration/tail/quantile budgets. Fine numerical primitive counts are not exposed, so equal analytic operation counts beyond identical request/program/output are not claimed.',temporal_holdout=dict(description='All new417 routes absent from frozen416 visible slice; both policies actually abstain.',unseen_research_claim=False),whole_lineage_holdout=dict(description='Mask complete current catalog geometry (including native and both detached constructors), selected Gamma-law siblings, or quantum entropy ancestry. Historical hidden dependence not certified.',hidden_ancestry_complete_claim=False),hostile_abstention='Receiver-invalid routes reject after an exact guard; missing temporal/ancestry actions abstain before execution.',leakage_audit=leakage,useful_partial_constructions='One-callback function retained; extended192 function retained with last18 support obstruction.',bounded_no_path=dict(atlas=versions['atlas'],grammar=versions['grammar'],visible_slice=frozen,environment=versions['environment'],model=None,budget='Exact per-case0,1,2 checker budget and native max_steps1or2; fixed analytic finite producer bounds.',reopening='Restore a justified typed producer or visible action; enlarge reviewed support or budget and rerun the affected receiver.'),comparison_limit='Each eligible target has one supplied route; order cannot reveal independent ranking skill. This is deterministic environment/guard evaluation only.',readiness_gate=False,readiness_failure='No learned policy, no measured holdout gain, zero training ESS and no learned calibration.',return_conditioning=False,reinforcement_learning=False,automatic_promotions=0)
 write('evaluation-v1.json',ev);write('model-card-v1.json',dict(schema='Theory417EvaluationOnlyModelCard-v1',model=None,training=False,raw_records=len(alltraces),canonical_records=len(canonical),operational_families=6,coarse_ancestry_groups=3,statistical_independence_claim=False,action_steps=ev['actual_checker_calls'],training_effective_sample_size=0,readiness_gate=False,return_conditioning=False,reinforcement_learning=False,leakage_audit=leakage,evaluation=pin(T/'evaluation-v1.json'),automatic_promotions=0));print('PASS',len(alltraces),'raw',len(canonical),'canonical',ev['actual_checker_calls'],'callbacks')
if __name__=='__main__':main()
