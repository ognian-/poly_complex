"""Fresh evaluation-only typed proposals; source-conditioned, not training."""
from pathlib import Path
import sys,json,datetime,subprocess
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'campaign-code/theory418/runtime'));sys.path.insert(0,str(ROOT/'apoly'))
from common418_v1 import *
import checked_source_service as core
from theory261_search import digest

def write(n,x):return put('../trajectory/'+n,x)
def main():
 ss=read(D/'candidate-service-contract-proposals-v1.json')['services'];by={s['family']:s for s in ss};ancestry={'corrected-noninteger-mellin':'selected-gamma-law','moving-octic-isogeny':'algebraic-correspondence'}
 signatures=[dict(family=s['family'],source_schema=s['input_schema'],target_schema=s['output_schema'],ancestry=ancestry[s['family']])for s in ss]
 cases=[]
 for s in ss:
  for kind,budget in [('changed',1),('hostile',1),('zero-budget',0),('temporal',1),('whole-lineage',1)]:
   cases.append(dict(id=s['family']+'-'+kind,family=s['family'],kind=kind,budget=budget,request=s['hostile'if kind=='hostile'else'changed'],source_schema=s['input_schema'],target_schema=s['output_schema']))
 s=by['moving-octic-isogeny'];cases.append(dict(id='moving-octic-marked-cycle-partial',family=s['family'],kind='useful-partial',budget=1,request=s['changed'],source_schema=s['input_schema'],target_schema='OriginalRank24MarkedOcticCycle',allowed_partial_target=s['output_schema']))
 frozen=write('frozen-suite-v1.json',dict(schema='Theory418FrozenTrajectorySuite-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_execution=True,cases=cases,signatures=signatures,ancestry=ancestry,policies=['typed-forward','typed-reverse'],automatic_promotions=0))
 cfg=read(D/'search-current-snapshot-v1.json');versions=dict(commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),atlas=cfg['current_written_atlas'],grammar=cfg['current_written_grammar'],coordinates=cfg['current_written_coordinates'],configuration=pin(D/'search-current-snapshot-v1.json'),environment=pin(__file__),suite=frozen)
 policies={};traces=[]
 for policy in ['typed-forward','typed-reverse']:
  order=signatures if policy=='typed-forward'else list(reversed(signatures));outcomes=[]
  for c in cases:
   visible=[s for s in order if c['kind']!='temporal' and not(c['kind']=='whole-lineage'and s['ancestry']==ancestry[c['family']])]
   eligible=[s for s in visible if s['source_schema']==c['source_schema']and s['target_schema']==c.get('allowed_partial_target',c['target_schema'])]
   calls=0;execution=None;actions=[];residual=None
   if not eligible or c['budget']==0:terminal='bounded-no-path';residual='No supplied legal visible action or zero checker budget; restore reviewed action or increase budget.'
   else:
    s=by[c['family']];request=read(c['request']['path']);execution,code=core.execute(s,request);calls=1
    terminal='invalid'if code else('useful-partial'if c['kind']=='useful-partial'else'validated')
    if terminal=='useful-partial':residual='Actual degree-six rational map retained; native cover, target surface pushforward, exceptional inverse correction and original rank24 cohomology comparison are not typed outputs of this action.'
    actions=[dict(operation_signature=[s['input_schema'],s['output_schema']],input_digest=digest(request),output_digest=digest(execution),guard_accepted=not code)]
   ref=write('traces/'+policy+'-'+c['id']+'-execution-v1.json.gz',execution)if execution is not None else None
   trace=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+'-'+c['id'],campaign='Theory418',origin_class='source-conditioned-runtime-evaluation',versions=versions,source_interface=c['source_schema'],target_interface=c['target_schema'],initial_visible_atlas_slice=[dict(source_schema=s['source_schema'],target_schema=s['target_schema'])for s in visible],construction_AST=dict(operation_signature=[c['source_schema'],c.get('allowed_partial_target',c['target_schema'])]),dependency_partial_order=[],state_hashes=dict(before=digest(c),after=digest(execution)),actions=actions,substitutions='Supplied frozen literal request only',guards=by[c['family']]['guards'],residual_AST=residual,native_realization_debt='Separately callable candidate; no native rule inferred.',checker_requests=calls,checker_budget=c['budget'],primitive_costs=dict(producer_service_calls=calls),terminal_class=terminal,authority_before='candidate',authority_after='Exact scoped instance or refusal only; independent root admission remains separate.',execution=ref,useful_partial_construction=(ref if terminal=='useful-partial'else None),provenance=dict(blind=False,retrieval=False,model=None,manual_decision=False),automatic_promotions=0)
   tr=write('traces/'+policy+'-'+c['id']+'-v1.json.gz',trace);traces.append(tr);outcomes.append(dict(case=c['id'],family=c['family'],case_class=c['kind'],terminal_class=terminal,checker_calls=calls,checker_budget=c['budget'],output_digest=digest(execution),trace=tr))
   print(policy,c['id'],terminal,flush=True)
  policies[policy]=dict(outcomes=outcomes,cases=len(cases),checker_calls=sum(z['checker_calls']for z in outcomes),allocated_budget=sum(z['checker_budget']for z in outcomes),terminal_classes={k:sum(z['terminal_class']==k for z in outcomes)for k in ['validated','invalid','useful-partial','bounded-no-path']})
 a,b=policies.values();canonical=[]
 for x,y in zip(a['outcomes'],b['outcomes']):
  for k in ['case','terminal_class','checker_calls','checker_budget','output_digest']:assert x[k]==y[k],(k,x,y)
  canonical.append(dict(case=x['case'],family=x['family'],coarse_ancestry=ancestry[x['family']],quotient_size=2,traces=[x['trace'],y['trace']],independent_training_episode=False))
 canon=write('canonical-trajectories-v1.json.gz',dict(schema='Theory418CanonicalTrajectories-v1',rows=canonical,raw_records=len(traces),canonical_cases=len(canonical),operational_families=2,coarse_ancestries=2,training_ESS=0,quotient='Forward/reverse and companion receipts grouped; supplied episodes are authored, not independent training examples.',automatic_promotions=0))
 leakage=dict(training_performed=False,no_fitting=True,future_outputs_in_features=False,feature_whitelist=['declared source and target types','visible legal action','checker budget','fixed forward or reverse order'],excluded=['campaign/work IDs','case IDs','file paths','source identities','response bytes','verdicts','family labels'],companions_one_family=True)
 ev=dict(schema='Theory418TrajectoryEvaluation-v1',status='PASS',versions=versions,policy_results=policies,canonical_trajectories=canon,raw_trajectory_records=len(traces),canonical_cases=len(canonical),canonical_mathematical_families=2,coarse_ancestry_groups=2,training_effective_sample_size=0,training_performed=False,learned_model_used=False,ranking_gain_claimed=False,policy_outputs_mutate_atlas=False,actual_checker_calls=sum(p['checker_calls']for p in policies.values()),equal_budget_comparison='Each paired case uses identical supplied request, implementation, callback budget and callback count, with identical output digest. Fine Sage/Arb primitive operation counts are not exposed or claimed equal.',temporal_holdout='Both new routes removed from frozen417 visible action set; all temporal cases abstain.',whole_lineage_holdout='Hide complete current selected-Gamma or algebraic-correspondence family in this bounded action set; historical hidden ancestry independence is not claimed.',hostile_abstention='Wrong receiver guards reject; missing actions and zero budget abstain.',useful_partial='The exact rational map remains available when target marked cycle is still missing; no conversion to a marked cycle is inferred.',leakage_audit=leakage,bounded_no_path=dict(atlas=versions['atlas'],grammar=versions['grammar'],visible_slice=frozen,model=None,budget='0or1 exact service calls; each service retains its declared finite internal numerical/input budgets',reopening='Supply a reviewed missing action or restore permitted visibility/budget.'),comparison_limit='A single legal supplied route per target cannot demonstrate ranking skill or independent generalization.',readiness_gate=False,readiness_failure='No fitted model, zero independent training ESS, no learned holdout gain or calibration.',return_conditioning=False,reinforcement_learning=False,automatic_promotions=0)
 write('evaluation-v1.json',ev);write('model-card-v1.json',dict(schema='Theory418EvaluationOnlyModelCard-v1',model=None,training=False,raw_records=len(traces),canonical_records=len(canonical),operational_families=2,coarse_ancestry_groups=2,action_steps=ev['actual_checker_calls'],training_effective_sample_size=0,readiness_gate=False,return_conditioning=False,reinforcement_learning=False,leakage_audit=leakage,evaluation=pin(D/'../trajectory/evaluation-v1.json'),automatic_promotions=0));print('PASS',len(traces),'raw',len(canonical),'canonical')
if __name__=='__main__':main()
