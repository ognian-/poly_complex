"""Pure changed-size exact-set checks; never executes closure stages."""
from pathlib import Path
import runpy,json,copy
D=Path(__file__).resolve().parent;m=runpy.run_path(str(D/'finish_campaign_v2.py'));derive=m['derive_local_counts'];checks=[]

def fixture(close=False):
 old=[dict(commitment_id='p',facet_id='old')];new=[dict(commitment_id='q',facet_id='g')]if close else[]
 hist=[['p','old'],['p','f'],['q','g']];op=[['p','f'],['q','g']];successor=[['p','f']]if close else op
 count=dict(completed_inputs=1,bindings=2,facets=2,parents=2,contexts=5,source_actions=3)
 baseline=dict(counts=count)
 conservation=dict(inherited_parents=2,inherited_bindings=2,inherited_facets=2,inherited_contexts=5,successor_contexts=5,successor_bindings=len(successor),successor_facets=len(successor),completed_local_bindings=1+len(new),literal_actions_preserved=3,new_pending_records=0)
 previous=dict(automatic_promotions=0,adjudicated_by='root',completed_bindings=old)
 life=dict(previous,completed_bindings=old+new,all_broad_original_parents_pending=True,preserve_all_historical_contexts=True,operative_exclusions_are_exact_completed_bindings=True,new_exact_local_discharges=len(new))
 opening=dict(automatic_promotions=0,all_historical_pairs=hist,operative_pairs=op,completed_local_pairs=[['p','old']],historical_contexts_preserved=True,scoped_results_are_inputs=True,pending_record_ids=[])
 end=dict(opening,operative_pairs=successor,completed_local_pairs=[['p','old']]+[['q','g']]if close else[['p','old']])
 residual=dict(automatic_promotions=0,root_adjudicated=True,new_whole_binding_closures=len(new),residual_targets={'result':dict(full_parent_closed=False,new_pending_records=[],existing_bindings=[dict(commitment_id='p',facet_id='f')])})
 completion=dict(automatic_promotions=0,root_adjudicated=True,adjudicated_by='root',full_parent_closed=False,remaining_broader_questions_retained=True,record_ids=['producer']if close else[],completed_bindings=new,new_whole_binding_closures=len(new),old_completed_inputs=1,new_completed_inputs=1+len(new),executed_binding_passes=2,successor_operative_bindings=len(successor),successor_operative_facets=len(successor),broad_parents_pending=2,historical_contexts_preserved=5)
 review=dict(automatic_promotions=0,recommendation='ADMIT-EXACT-LOCAL-DISCHARGE'if close else'PRESERVE-EXACT-COMPLETED-PREFIX',broad_parent_closures=0,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,new_producers=completion['record_ids'],bindings=[dict(x,full_broader_parent_closed=False)for x in new],exact_local_bindings_completed=len(new),expected_lifecycle=dict(broad_parents=2,completed_local_bindings=1+len(new),full_historical_contexts=5,operative_bindings=len(successor),operative_facets=len(successor)))
 return [baseline,conservation,life,previous,opening,end,residual,completion,review]
for close in (False,True):
 result=derive(*fixture(close));assert result['new_whole_binding_closures']==int(close);checks.append(dict(name='exact changed-size partition with '+str(int(close))+' new closures',status='PASS'))
for name,close,mutate in [('old completed prefix deletion',False,lambda a:a[2].update(completed_bindings=[])),('duplicate operative pair',False,lambda a:a[5]['operative_pairs'].append(['p','f'])),('fabricated producer for zero closure',False,lambda a:(a[7].update(record_ids=['fake']),a[8].update(new_producers=['fake']))),('missing producer for nonempty closure',True,lambda a:(a[7].update(record_ids=[]),a[8].update(new_producers=[]))),('residual points at completed binding',True,lambda a:a[6]['residual_targets']['result']['existing_bindings'].append(dict(commitment_id='q',facet_id='g'))),('scoped clause relabeled as whole closure',False,lambda a:a[2].update(new_exact_local_discharges=1)),('changed historical context count',False,lambda a:a[1].update(successor_contexts=4))]:
 args=copy.deepcopy(fixture(close));mutate(args)
 try:derive(*args)
 except AssertionError:checks.append(dict(name=name+' rejected',status='PASS'))
 else:raise AssertionError(name)
out=dict(schema='Theory387ClosureExactSetEngineeringChecks-v1',status='PASS',checks=checks,actual_closure_execution=False,authoritative_writes=0,automatic_promotions=0)
(D/'selfcheck-result-v2.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
