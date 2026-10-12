"""Prospective addressing only; generated assignments are not mathematical attempts."""
from pathlib import Path
from collections import Counter,defaultdict
import json
from prepare_v1 import ROOT,OUT,pin,read,freeze,canonical,sha256,require

def ref(document,index,value):
 raw=canonical(value).rstrip(b'\n');return dict(document=document,json_pointer=index,canonical_bytes=len(raw),canonical_sha256=sha256(raw).hexdigest(),full_record_preserved=True)

def main():
 cap=read(pin(str((OUT/'predecessor-capture-v2.json').relative_to(ROOT))))
 bun=read(read(pin(str((OUT/'bundle-pin-v1.json').relative_to(ROOT)))))
 inv=read(bun['inventory']);docs=inv['documents'];portfolio=read(docs['latest_successor_test_portfolio']);coverage=read(docs['latest_complete_coverage']);tests=portfolio['tests']
 whole=read(portfolio['whole_view_assignments']);qual=read(portfolio['additive_analytic_source_qualifications'])
 actions=read(inv['literal_source_actions'])['source_actions'];ctx=read(inv['context_occurrences'])['contexts']
 cross=read(pin(str((OUT/'generated/assignment-crosswalk-v1.json').relative_to(ROOT))))['crosswalk'];owner={r['commitment_id']:r['primary_lane'] for r in cross}
 coverage_indices={(r['commitment_id'],r['facet_id']):i for i,r in enumerate(coverage['rows'])}
 first={0,4,5,6,8,9,10,11,13,15,17,18,19,22,23,24,25,26,27,29,34,35,40,42,46,47,48}
 stages=[dict(stage=0,name='Blind freeze and exact scope adoption',rule='Fresh four-client sentinel packet before source suggestions; all inventory pins are read-only evidence.',executed=False),dict(stage=1,name='Changed producers and original receiver attacks',test_ordinals=sorted(first),rule='Run prospective search and literal source checks before constructor choice; original receiver inputs are mandatory.',executed=False),dict(stage=2,name='Cross-line composition and watched reopening',test_ordinals=[i for i in range(50) if i not in first],rule='Consume new first-stage results where they actually type-check; blocked first-stage producers stay registered and receive an alternative source/receiver attempt.',executed=False),dict(stage=3,name='Complete receiver applications and independent adjudication',rule='Every2298 operative binding and46 literal source actions needs a substantive prospective pass. Shared families are not independent experiments. Apply new changes after the affected producer, retaining all165 additive qualifications.',executed=False),dict(stage=4,name='Runtime, search, trajectory, publication and387handoff',rule='Actual manual/runtime checks, trajectory evaluation and independent reconstruction precede root adjudication and complete successor closure.',executed=False)]
 testrows=[];bindingtests=defaultdict(list);actiontests=defaultdict(list);records=defaultdict(list)
 for i,t in enumerate(tests):
  for b in t['existing_bindings']:bindingtests[b['commitment_id'],b['facet_id']].append(i)
  for a in t['source_action_ordinals']:actiontests[a].append(i)
  for rid in t['consumes_record_ids']:records[rid].append(i)
  testrows.append(dict(ordinal=i,id=t['id'],stage=1 if i in first else 2,primary_research_role=t['primary_lane'],literal_test_ref=ref('latest_successor_test_portfolio',f'/tests/{i}',t),experiment=t['experiment'],bounded_success=t['bounded_success'],cheapest_falsifier=t['cheapest_falsifier'],exact_current_guard=t['exact_current_guard'],missing_producer_and_reopening_trigger=t['missing_producer_and_reopening_trigger'],source_action_ordinals=t['source_action_ordinals'],consumes_record_ids=t['consumes_record_ids'],provisional_sequence=True,research_executed=False))
 qmap=defaultdict(list)
 for i,q in enumerate(qual['qualifications']):qmap[q['commitment_id'],q['facet_id']].append(i)
 family_members=defaultdict(list);bindingrows=[];completed=[]
 for i,b in enumerate(inv['incidences']):
  pair=b['commitment_id'],b['facet_id']
  if b['completed_local_input_only']:
   completed.append(dict(inventory_index=i,commitment_id=pair[0],facet_id=pair[1],use_as_input=True,replay_only_for_changed_dependency_or_new_proof_need=True));continue
  ci=coverage_indices[pair];row=coverage['rows'][ci];family=row['shared_mathematical_family'];family_key=json.dumps(family,sort_keys=True);family_members[family_key].append(i)
  bindingrows.append(dict(inventory_index=i,commitment_id=pair[0],facet_id=pair[1],provisional_primary_lane=owner[pair[0]],current_coverage_index=ci,current_family=family,direct_test_ordinals=sorted(set(bindingtests[pair])),parent_tests_do_not_supply_binding_application=True,additive_source_qualification_indices=qmap.get(pair,[]),all_context_indices=b['context_indices'],substantive_original_receiver_pass_required=True,stage=3,research_executed=False))
 source_rows=[]
 for i,a in enumerate(actions):source_rows.append(dict(inventory_ordinal=i,commitment_id=a['commitment_id'],action_index=a['action_index'],provisional_primary_lane=owner[a['commitment_id']],direct_test_ordinals=sorted(set(actiontests[i])),original_literal_action_ref=a['full_action_ref'],latest_source_action_review_refs=coverage['source_action_reviews'],local_geometry_ordinals_are_not_global_ordinals=True,stage=3,substantive_literal_source_mechanism_pass_required=True,research_executed=False))
 recordids={r['id'] for r in read(docs['latest_selected_input'])['records']}
 require(recordids==set(records),'New completed clause missing a successor test')
 require(len(bindingrows)==2298 and len(completed)==86 and len(source_rows)==46 and len(ctx)==5307 and len(qmap)==165,'Conservation counts')
 histtests={x for t in tests for x in t.get('carries_inherited_test_ids',[])}
 family_report=[dict(family=json.loads(k),operative_binding_count=len(v),inventory_indices=v,independent_experiments_inferred=0) for k,v in family_members.items()]
 counts=dict(tests=50,stage1_tests=len(first),stage2_tests=50-len(first),bindings=2298,facets=557,parents=63,completed_inputs=86,literal_source_actions=46,contexts=5307,current_clauses=37,additive_analytic_qualifications=165,original_clock_qualifications=97,diffuse_entropy_qualifications=68,prior_shared_families=len(family_report),directly_test_addressed_bindings=sum(bool(r['direct_test_ordinals']) for r in bindingrows),bindings_requiring_separate_literal_pass=sum(not r['direct_test_ordinals'] for r in bindingrows),literal_actions_without_named_test=[r['inventory_ordinal'] for r in source_rows if not r['direct_test_ordinals']],inherited_test_ids=len(histtests))
 bundle_docs=dict(inventory=bun['inventory'],portfolio=docs['latest_successor_test_portfolio'],current_coverage=docs['latest_complete_coverage'],all_contexts=inv['context_occurrences'],literal_source_actions=inv['literal_source_actions'],source_qualifications=portfolio['additive_analytic_source_qualifications'],geometry_qualifications=portfolio['additive_geometry_review_qualifications'],special_stein_qualification=portfolio['special_stein_facet_qualification'],source_association_correction=docs['latest_source_association_correction'],whole_view_assignments=portfolio['whole_view_assignments'])
 freeze('stage-assignment-v1.json',dict(schema='Theory386ProspectiveStageAssignments-v1',documents=docs,stages=stages,tests=testrows,counts=counts,all_assignments_provisional_until_root_adoption=True,source_adjunct_rule=portfolio['independently_scoped_source_adjunct_rule'],automatic_promotions=0))
 freeze('complete-binding-stage-index-v1.json',dict(schema='Theory386CompleteBindingStageIndex-v1',documents=bundle_docs,rows=bindingrows,completed_inputs=completed,all_historical_contexts_preserved=True,automatic_promotions=0))
 freeze('literal-source-stage-index-v1.json',dict(schema='Theory386LiteralSourceStageIndex-v1',documents=bundle_docs,rows=source_rows,all_original_actions_literal=True,automatic_promotions=0))
 freeze('shared-family-boundaries-v1.json',dict(schema='Theory386SharedFamilyBoundaries-v1',documents=bundle_docs,families=family_report,counts=counts,rule='A shared family, source association, neighboring parent or generated assignment is not a substantive application to a distinct receiver. Preserve full original problem/guards and name the actual missing producer if a changed construction cannot type-check.',automatic_promotions=0))
 freeze('clause-consumption-index-v1.json',dict(schema='Theory386CompletedClauseInputIndex-v1',documents=bundle_docs,clauses=[dict(record_id=r,successor_test_ordinals=records[r],completed_clause_is_input=True,broader_parent_closed=False) for r in sorted(records)],automatic_promotions=0))
 print(json.dumps(counts,sort_keys=True))
if __name__=='__main__':main()
