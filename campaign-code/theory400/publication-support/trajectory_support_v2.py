"""Canonical current400 typed service states with honest availability holdouts.

Two deterministic proposal orders share the exact same checker budget. No fit,
learned confidence, automatic promotion, native composition or generalization
claim is made. Whole-lineage masks remove every visible current action of the
registered lineage; temporal masks expose only the actual399 action registry.
"""
from runtime_support_v2 import *

def H(x):return sha256(core.canonical(x)).hexdigest()

def freeze(contracts,descriptors):
 cp,rows,cap,cfg,old=load(contracts);description=json.loads((R/descriptors).read_bytes());by={x['service']:x for x in description['rows']}
 need(set(by)=={r['id']for r in rows}and len(by)==len(description['rows']),'Complete distinct trajectory descriptors required')
 for x in by.values():need(all(type(x.get(k))is str and x[k]for k in ['family','lineage','partial_target','partial_residual']),'Precise family/lineage/partial receiver required')
 cases=[]
 for r in rows:
  desc=by[r['id']]
  for kind in ('positive','changed','held-out-changed','hostile','partial','temporal-holdout','whole-lineage-holdout','zero-budget'):
   sourcekind=kind if kind in ('positive','changed','hostile')else'positive';ref=desc['holdout']if kind in ('held-out-changed','temporal-holdout','whole-lineage-holdout')else r[sourcekind+'_example'];data=json.loads(core.read_pin(ref))
   cases.append(dict(id=r['id']+'-'+kind,family=desc['family'],lineage=desc['lineage'],input=ref,source_sort=data['schema'],target=desc['partial_target']if kind=='partial'else'declared-local-checked-instance',visibility='predecessor-only'if kind=='temporal-holdout'else('mask-whole-lineage'if kind=='whole-lineage-holdout'else'all'),checker_budget=0 if kind=='zero-budget'else 1,retained_guards=r['guards'],partial_residual=desc['partial_residual']if kind=='partial'else None))
 for client in ('classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'):
  cases.append(dict(id='benchmark-'+client,family=client,lineage=client,input=None,source_sort='BenchmarkNativeReceiver',target='complete-standing-native-target',visibility='all',checker_budget=1,retained_guards=['Exact standing benchmark receiver; current service contracts do not supply this native API.'],partial_residual=None))
 refs=[cp,pin(descriptors),cap['current_search'],cap['current_manual'],cap['checked_service_prefix'],cfg['current_written_atlas'],cfg['current_written_grammar'],cfg['current_written_coordinates'],pin('benchmark-clients/manifest.json'),pin(__file__),pin(D/'runtime_support_v2.py'),pin('apoly/checked_source_service.py'),pin('apoly/checked_source_service_qualified.py'),pin('apoly/policy_bound_search_393.py')]
 for ref in refs:core.read_pin(ref)
 save('trajectory-v2/frozen-suite-v1.json',dict(schema='Theory400TypedTrajectorySuite-v1',cases=cases,environment=refs,contracts=cp,descriptors=pin(descriptors),policies=['typed-forward','typed-reverse'],selection='Exact source-schema compatibility, visibility mask and declared stable order only; no output labels, authority or path ranking.',prospective_before_trajectory_execution=True,blind=False,exposure='Current contracts, prior runtime/primary summaries and current receiver descriptors are known. Holdouts test action availability, not unseen mathematical generalization.',automatic_promotions=0))
 print('FROZEN',len(cases),'canonical typed states')

def run(contracts):
 cp,rows,cap,cfg,old=load(contracts);f=read('trajectory-v2/frozen-suite-v1.json');need(f['contracts']==cp,'Changed frozen candidate contracts');desc=json.loads(core.read_pin(f['descriptors']));lineages={r['service']:r['lineage']for r in desc['rows']};policies={};traces=[];executed=set()
 for ref in f['environment']:core.read_pin(ref)
 for policy in f['policies']:
  outcomes=[]
  for c in f['cases']:
   available=old['services']if c['visibility']=='predecessor-only'else rows
   if c['visibility']=='mask-whole-lineage':available=[r for r in rows if lineages[r['id']]!=c['lineage']]
   ordered=available if policy=='typed-forward'else list(reversed(available));eligible=[r for r in ordered if r['input_schema']==c['source_sort']]
   state=dict(source_sort=c['source_sort'],target=c['target'],input=c['input'],visible_action_contract_hashes=[H(r)for r in available],guard_obligations=c['retained_guards'],remaining_checker_budget=c['checker_budget'],residual=c['partial_residual'],atlas=cfg['current_written_atlas'],grammar=cfg['current_written_grammar'],coordinates=cfg['current_written_coordinates'])
   calls=0;result=None;selected=None
   if not eligible or not c['checker_budget']:terminal='bounded-no-path';reason='No exact-schema action within this frozen visible slice'if not eligible else'Zero allocated checker budget'
   else:
    row=eligible[0];selected=row['id'];calls=1;executed.add(c['family']);result,code=core.execute(row,qualified.strict_input(core.read_pin(c['input'])))
    if result['status']=='guard-rejected':terminal='invalid';reason='Exact receiver-local guard rejected the hostile request'
    elif result['status']in('checked','checked-partial'):
     terminal='useful-partial'if c['partial_residual']or result['status']=='checked-partial'else'validated';reason=c['partial_residual']or'Declared local checked-instance output only'
    else:raise ValueError(str(result))
   after=dict(state,remaining_checker_budget=c['checker_budget']-calls,result_sha256=H(result),terminal_class=terminal)
   trace=dict(schema='AtlasTrajectory-v1',trajectory_id=policy+':'+c['id'],campaign=400,frozen_commit=cap['repository_commit'],origin_class='conditioned-symbolic-runtime-evaluation',atlas=cfg['current_written_atlas'],grammar=cfg['current_written_grammar'],coordinates=cfg['current_written_coordinates'],benchmark=pin('benchmark-clients/manifest.json'),environment=pin(__file__),source_interface=c['source_sort'],target_interface=c['target'],initially_visible_action_contract_hashes=state['visible_action_contract_hashes'],construction_ast=dict(op='checked-service-call',service=selected,input=c['input'])if selected else dict(op='abstain'),dependency_partial_order=[],state_before=state,state_before_sha256=H(state),actions=[]if not selected else[dict(action=selected,guards=c['retained_guards'],checker_request=c['input'],checker_result=result)],state_after_sha256=H(after),checker_calls=calls,terminal_class=terminal,reason=reason,authority_before='candidate checked-instance proposal',authority_after='advisory exact runtime result; root-only promotion boundary',manual_mathematical_promotion=False,blind=False,model=None,automatic_promotions=0)
   trace.update(question=dict(source=c['source_sort'],target=c['target'],retained_guards=c['retained_guards']),proposal=trace['construction_ast'],probe=dict(request=c['input'],result=result,checker_calls=calls),feedback=dict(terminal_class=terminal,residual=c['partial_residual'],reason=reason,reopening='Supply missing receiver/map/action, restore visibility or budget; never infer mathematical nonexistence'),state_after=after)
   ref=save('trajectory-v2/traces/'+policy+'-'+c['id']+'.json',trace);traces.append(dict(family=c['family'],lineage=c['lineage'],case=c['id'],policy=policy,trace=ref));outcomes.append(dict(case=c['id'],family=c['family'],checker_budget=c['checker_budget'],checker_calls=calls,terminal_class=terminal,eligible_actions=len(eligible),selected_action=selected,first_useful_checker_call=1 if terminal in('validated','useful-partial')else None,trace=ref))
  counts=Counter(r['terminal_class']for r in outcomes);policies[policy]=dict(outcomes=outcomes,actual_checker_calls=sum(r['checker_calls']for r in outcomes),allocated_checker_budget=sum(r['checker_budget']for r in outcomes),terminal_classes={k:counts[k]for k in('validated','useful-partial','invalid','bounded-no-path')})
 a,b=policies.values();need([(x['case'],x['checker_budget'],x['checker_calls'])for x in a['outcomes']]==[(x['case'],x['checker_budget'],x['checker_calls'])for x in b['outcomes']],'Equal actual checker budget failed');need(a['terminal_classes']==b['terminal_classes'],'Deterministic policy outcome classes differ')
 canonical=dict(schema='Theory400CanonicalTrajectoryIndex-v1',states=len(f['cases']),raw_records=len(traces),independent_mathematical_families=len({c['family']for c in f['cases']}),grouping='Every changed input, hostile, companion receipt and policy trace of one mathematical carrier is one family.',records=traces,automatic_promotions=0)
 cpath=D/'trajectory-v2/canonical-trajectories-v1.json.gz';raw=gzip.compress(core.canonical(canonical),mtime=0);need(not cpath.exists()or cpath.read_bytes()==raw,'Immutable trace index differs');cpath.write_bytes(raw)
 n=cfg['native_composition_extension'];backend=read('backend/outputs/supporting-engine-counts.json')['output']
 evaluation=dict(schema='Theory400TrajectoryEvaluation-v1',status='PASS',automatic_promotions=0,training_effective_sample_size=0,training_performed=False,learned_model_used=False,readiness_gate=False,reinforcement_learning=False,return_conditioning=False,ranking_gain_claimed=False,canonical_case_kind='typed-construction-state',canonical_cases=len(f['cases']),raw_trajectory_records=len(traces),canonical_mathematical_families=len({c['family']for c in f['cases']}),executed_mathematical_families=len(executed),actual_checker_calls=sum(v['actual_checker_calls']for v in policies.values()),policy_results=policies,environment_implementation=pin(__file__),frozen_suite=pin(D/'trajectory-v2/frozen-suite-v1.json'),canonical_trajectories=pin(cpath),temporal_holdout=dict(kind='action-availability',predecessor=cap['checked_service_prefix'],cases=[c['id']for c in f['cases']if c['visibility']=='predecessor-only'],result='Actual predecessor205-row registry exposed; missing new exact source schemas produce bounded abstention.',unseen_research_claim=False),whole_lineage_holdout=dict(kind='whole-current-lineage action-availability mask',cases=[c['id']for c in f['cases']if c['visibility']=='mask-whole-lineage'],removed='Every current action of the target lineage; never split companion receipts across partitions.',generalization_claim=False),bounded_no_path=dict(frozen_atlas=cfg['current_written_atlas'],frozen_grammar=cfg['current_written_grammar'],visible_actions=pin(D/'trajectory-v2/frozen-suite-v1.json'),model='none',checker_budget='Zero or one per state, exactly as prospectively frozen',claim='Bounded absence in this finite exact-schema service slice, temporal availability mask, whole-lineage mask or zero budget; no mathematical nonexistence or full-atlas exhaustion.',reopening='New matching producer, supplied receiver or restored visibility/positive checker budget'),comparison_limit='Distinct current service source schemas provide at most one eligible action per executed state. Reversing order checks the deterministic environment and gives no ranking gain evidence.',leakage_audit=dict(companion_receipts_grouped=True,first_origin_claim=False,blind=False,query_design_knows_research=True,no_fitting=True,outcome_labels_excluded_from_selection=True,paths_ids_work_numbers_excluded_from_selection=True,feature_fields=['source schema','action availability','contract order','checker budget'],exposure=f['exposure']),local_Euler_supporting_engine_rules=backend['rules'],local_Euler_supporting_engine_interfaces=backend['interfaces'],inherited_Source_rules=n['inherited_native_rules'],inherited_Source_interfaces=n['inherited_native_interfaces'],current_entrypoint_rule_union=n['current_entrypoint_rule_union'],current_entrypoint_interface_union=n['current_entrypoint_interface_union'],new_native_rules=0,new_native_interfaces=0)
 evaluation['actual_changed_holdouts']=[dict(case=c['id'],input=c['input'],never_in_runtime_suite=True)for c in f['cases']if c['id'].endswith('-held-out-changed')]
 evaluation['temporal_holdout']['inputs']='Actual held-out changed inputs, with predecessor action availability only'
 evaluation['whole_lineage_holdout']['inputs']='Actual held-out changed inputs, all current family actions masked'
 evaluation['leakage_audit']['heldout_input_hashes_distinct_from_runtime_examples']=all(c['input']['sha256']not in {r[k+'_example']['sha256']for r in rows for k in ('positive','changed','hostile')}for c in f['cases']if c['id'].endswith('-held-out-changed'))
 need(evaluation['leakage_audit']['heldout_input_hashes_distinct_from_runtime_examples'],'Holdout bytes leaked into runtime examples')
 for ref in f['environment']:core.read_pin(ref)
 save('trajectory-v2/evaluation-v1.json',evaluation);print('PASS',len(f['cases']),'states',len(traces),'traces',evaluation['actual_checker_calls'],'actual checker calls')
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('stage',choices=['freeze','run']);p.add_argument('--contracts',required=True);p.add_argument('--descriptors');a=p.parse_args()
 if a.stage=='freeze':need(a.descriptors,'Prospective family/lineage/partial receiver descriptors required');freeze(a.contracts,a.descriptors)
 else:run(a.contracts)
if __name__=='__main__':main()
