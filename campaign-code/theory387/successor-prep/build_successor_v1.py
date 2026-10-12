#!/usr/bin/env python3
"""Generate a complete advisory Theory388 plan. Never publishes or executes it."""
import argparse, copy, hashlib, json
from functools import cache
from pathlib import Path
from specs_v1 import SPECS, SOURCE_NEXT, PARENT_TESTS, PARENT_ADDITIONS
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
BASE=ROOT/'campaign-code/theory387'
def load(p): return json.loads((ROOT/p).read_text())
@cache
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p
 b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def ref(p,jp):return {'manifest':pin(p),'json_pointer':jp,'full_record_preserved':True}
def dump(n,x): (OUT/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--root-inputs');args=parser.parse_args()
 selection=load(args.root_inputs) if args.root_inputs else {}
 if selection:
  assert {'selected_records','complete_current_receiver_coverage','completed_whole_inputs','root_mathematical_adjudication','residual_decisions','residual_handoff','independent_analytic_review'}<=selection.keys(), 'Final role descriptor must be complete.'
 current_path=selection.get('selected_records','campaign-code/theory387/root/selected-records-draft-v1.json')
 selected=load(current_path)['records']
 assignment=load('campaign-code/theory387/continuity-prep/complete-assignment-v1.json')
 wholeoldpath=assignment['whole_view']['path'];oldwhole=load(wholeoldpath)
 inputs=[];byord={};recordmap={}
 for lane in ['integral-history','geometry','analytic']:
  p=f'campaign-code/theory387/continuity-prep/assignment-{lane}-v1.json';j=load(p);inputs.append(pin(p))
  for i,row in enumerate(j['tests']):byord[row['original_ordinal']]={'row':row,'ref':ref(p,f'/tests/{i}/original_test')}
 for r in selected:
  pr=r.get('prospective_test',{});path=pr.get('manifest',{}).get('path');pointer=pr.get('json_pointer','')
  if path and '/tests/' in pointer:
   index=int(pointer.split('/tests/')[1].split('/')[0]);ordinal=load(path)['tests'][index]['original_ordinal'];recordmap.setdefault(ordinal,[]).append(r['id'])
 geometry=load('campaign-code/theory387/geometry/candidate-records-v1.json')['records']
 for r in geometry:recordmap.setdefault(r['ordinal'],[]).append(r['id'])
 for ordinal in byord:
  recordmap.setdefault(ordinal,[])
  for r in selected:
   if r['id']==f't387-integral-test-{ordinal}' or r['id'].startswith(f't387-analytic-{ordinal}-'):recordmap[ordinal].append(r['id'])
 extra_inputs={1:['t387-work2-metric-profile','t387-work2-period-quotient','t387-work2-source-saddle-variance'],31:['t387-cm11-rosati-metric-galois-adapter'],43:['t387-integral-chain-metric-cancellation'],51:['t387-metric-contraction-formal-kernel'],52:['t387-period-cell-tangent-metric'],53:['t387-integral-chain-metric-cancellation'],55:['t387-work2-metric-profile','t387-work2-period-quotient','t387-work2-source-saddle-variance'],56:['t387-integral-chain-metric-cancellation','t387-metric-contraction-formal-kernel'],57:['t387-cm11-rosati-metric-galois-adapter']}
 metric_parent_sets={55:['work2-original-nonuniform-radius'],56:['metric-attachment-response','retained-splitting-parallel-transfer','compiler-global-retained-choice'],57:['compiler-cm-primitive-field-extension','hermitian-integral-saturation']}
 tests=[];oldid_to_new={}
 for ordinal in range(1,58):
  current,experiment,hostile=SPECS[ordinal]
  if ordinal<=54:
   old=byord[ordinal]['row']['original_test'];t=copy.deepcopy(old);oldid=old['id'];newid='t388-'+oldid;oldid_to_new[oldid]=newid
   t.update({'original_theory387_test':byord[ordinal]['ref'],'inherited_original_ordinal':ordinal,'predecessor_test_ids':[oldid],'carries_inherited_test_ids':sorted(set([oldid]+old.get('carries_inherited_test_ids',[]))), 'historical_theory387_proposed_experiment':old['experiment'], 'historical_input_record_ids':old.get('consumes_record_ids',[])})
  else:
   newid={55:'t388-work2-wall-marked-cayley-menger-profiles',56:'t388-minimum-energy-chain-section-and-composition',57:'t388-cm11-integral-pairing-metric-descent-composition'}[ordinal]
   t={'contextual_parent_ids':metric_parent_sets[ordinal], 'predecessor_test_ids':[], 'carries_inherited_test_ids':[], 'source_action_ordinals':{55:[19],56:[9,13,32],57:[37,42]}[ordinal], 'existing_bindings':[], 'primary_lane':{55:'integral-history',56:'integral-history',57:'geometry'}[ordinal], 'broader_nonclaim':'No general phase law, canonical geometric metric, integral Chow descent or benchmark completion follows from the finite construction.', 'accepted_discussion_or_new_discovery_input':ref('planning/after-theory386/discussion-cayley-menger-v1.json','/next_test')}
  newids=sorted(set(recordmap.get(ordinal,[])+extra_inputs.get(ordinal,[])))
  t.update({'id':newid,'ordinal':ordinal,'current_reviewed_or_pending_input':current,'exact_current_guard':current,'experiment':experiment,'next_exact_test':experiment,'cheapest_falsifier':hostile,'hostile_controls':hostile,'status':'advisory-next-attempt-not-executed','automatic_promotions':0,'root_adopted_experiment':False,'root_adoption_required':True,'consumes_record_ids':newids,'historical_clauses_retained_as_inputs':True,'completed_clauses_are_inputs':True,'consumed_completed_bindings_are_not_pending':True,'broader_parents_remain_open':True,'current_input_authority':'Use only final root-admitted statements and their independent-review qualifications; draft IDs below are dependencies, not admissions.','current_selected_input':pin(current_path),'bounded_success':'A checked construction or exact obstruction for the explicitly declared changed receiver in next_exact_test, with every original parent and source obligation conserved.','missing_producer_and_reopening_trigger':experiment,'watched_producer':experiment,'substantive_attempt_required':True,'paper_execution_credit_requires_actual_source_to_receiver_implementation':True})
  if ordinal in (41,50,56):t['new_cross_review_input']=pin('campaign-code/theory387/root/cross-review-derivations-v1.md')
  t['current_theory387_selected_record_refs']=[ref(current_path,f'/records/{i}') for i,r in enumerate(selected) if r['id'] in newids]
  tests.append(t)
 # All selected clauses must appear. Future additional root records need a precise map.
 extras=selection.get('extra_record_test_map',{})
 for rid,ords in extras.items():
  for o in ords:tests[o-1]['consumes_record_ids']=sorted(set(tests[o-1]['consumes_record_ids']+[rid]))
 for t in tests:
  t['current_theory387_selected_record_refs']=[ref(current_path,f'/records/{i}') for i,r in enumerate(selected) if r['id'] in t['consumes_record_ids']]
 source_review_map={}
 if selection:
  for p,key in [('campaign-code/theory387/review-integral/source-reviews-v1.json','actions'),('campaign-code/theory387/review-geometry/source-reviews-v1.json','source_actions'),('campaign-code/theory387/review-analytic/source-action-reviews-v1.json','rows')]:
   for i,r in enumerate(load(p)[key]):
    n=r.get('ordinal',r.get('inventory_ordinal'));assert n not in source_review_map
    source_review_map[n]=(p,key,i,r)
  assert set(source_review_map)==set(range(46))
 source=[]
 for row in assignment['source_action_dependent_test_owners']:
  n=row['ordinal'];s=copy.deepcopy(row['original_literal_action']);s['theory387_previous_source_followup']=s['concrete_changed_source_pass'];s['concrete_changed_source_pass']=SOURCE_NEXT[n];s['successor_exact_literal_source_pass']=SOURCE_NEXT[n];s['source_action_ordinal']=n;s['status']='pending-prospective-literal-source-pass';s['root_adopted']=False;s['current_primary_test_ordinals']=[t['ordinal'] for t in tests if n in t.get('source_action_ordinals',[])];s['proposed_test_context']=[tests[o-1]['id'] for o in s['current_primary_test_ordinals']];s['retains_full_previous_literal_assignment']=ref('campaign-code/theory387/continuity-prep/complete-assignment-v1.json',f'/source_action_dependent_test_owners/{n}/original_literal_action');s['historical_precise_missing_producer']=copy.deepcopy(s['precise_missing_producer']);s['precise_missing_producer']['exact_required_input']=SOURCE_NEXT[n]
  if n in source_review_map:
   p,key,i,r=source_review_map[n];assert r['commitment_id']==s['commitment_id'];s['current_theory387_source_review']=ref(p,f'/{key}/{i}');s['historical_theory386_source_specific_guard']=s['current_source_specific_guard'];s['current_source_specific_guard']=r.get('remaining_original_guard',r.get('independent_qualification',r.get('independent_review',{}).get('qualification','')));s['current_reviewed_application']=r.get('reviewed_mathematical_application',r.get('reviewed_actual_application',r.get('new_application','')))
  source.append(s)
 whole=copy.deepcopy(oldwhole)
 # Existing rows and their historical refs remain lossless; new keys are additive.
 whole.update({'schema':'Theory387AdvisorySuccessorWholeViewAssignment-v1','authority':'Advisory plan for unopened Theory388; root alone adopts after final publication audit.','root_adjudicated':False,'root_adoption_required':True,'adjudicated_by':None,'predecessor_whole_view_preserved':pin(wholeoldpath),'complete_assignment_bundle':pin('campaign-code/theory387/continuity-prep/complete-assignment-v1.json'),'assignment_rule':'All63 parents,556 facets,2290 bindings,46 literal actions and5307 contexts remain mandatory.57 experiments sequence the whole scope;94 completed whole inputs remain completed. No new broad closure is inferred.','root_authority_inputs_pending':['final selected mathematical records','current complete receiver coverage','current residual decisions and handoff','current completed-input lifecycle','final analytic independent review','root successor adoption'],'source_action_assignments':source})
 if selection:
  for key in ['complete_current_receiver_coverage','completed_whole_inputs','root_mathematical_adjudication','residual_decisions','residual_handoff','scoped_qualification_admission','coverage_field_precedence']:
   if key in selection:whole['current_theory387_'+key]=pin(selection[key])
 for p in whole['parent_assignments']:
  relevant=[t for t in tests if p['commitment_id'] in t['contextual_parent_ids']]
  sourceids=p.get('all_source_action_ordinals',[])
  p['theory387_prior_changed_input_pass']=p['concrete_changed_input_pass'];p['concrete_changed_input_pass']=' '.join(SOURCE_NEXT[x] for x in sourceids) if sourceids else ' '.join(tests[o-1]['experiment'] for o in PARENT_TESTS[p['commitment_id']]);p['concrete_changed_input_pass']+=' '+PARENT_ADDITIONS.get(p['commitment_id'],'');p['successor_test_context']=[t['id'] for t in relevant];p['direct_successor_test_ordinals']=sorted({o for x in sourceids for o in source[x]['current_primary_test_ordinals']} if sourceids else set(PARENT_TESTS[p['commitment_id']]));p['successor_context_is_not_binding_execution']=True
 for p in whole['parent_assignments']:
  p['historical_theory387_test_context']=copy.deepcopy(p['proposed_test_context']);p['proposed_test_context']=[tests[o-1]['id'] for o in p['direct_successor_test_ordinals']]
 for b in whole['operative_binding_assignments']:
  b['historical_theory387_parent_test_context']=copy.deepcopy(b.get('parent_new_test_context',[]));b['historical_theory387_direct_test_context']=copy.deepcopy(b.get('direct_new_test_context',[]));b['parent_new_test_context']=[oldid_to_new.get(x,x) for x in b.get('parent_new_test_context',[])];b['direct_new_test_context']=[oldid_to_new.get(x,x) for x in b.get('direct_new_test_context',[])]
  b['theory387_predecessor_receiver_review_ref']=copy.deepcopy(b['current_receiver_review_ref']);b['successor_test_context']=[t['id'] for t in tests if b['commitment_id'] in t['contextual_parent_ids']];b['current_theory387_root_review_binding_pending']=True;b['successor_receiver_pass_requirement']='Resolve this exact literal binding, its completion test and every historical qualification; specialize an actual changed producer from the listed successor experiments and compute its map/guard obstruction. A query, row assignment or parent analogy receives no completion credit.'
 if selection.get('complete_current_receiver_coverage'):
  cp=selection['complete_current_receiver_coverage'];cov=load(cp);cr={(r['commitment_id'],r['facet_id']):(i,r) for i,r in enumerate(cov['rows'])}
  for b in whole['operative_binding_assignments']:
   i,r=cr[(b['commitment_id'],b['facet_id'])];assert cov.get('root_adjudicated') is True and r.get('adjudicated_by')=='root'
   b['current_receiver_review_ref']=ref(cp,f'/rows/{i}');b['current_residual_ref']=ref(cp,f'/rows/{i}/current_residual');b['current_residual_campaign']=387;b['current_residual_authority']='root-adjudicated';b['current_theory387_root_review_binding_pending']=False
  whole['complete_current_receiver_coverage']=pin(cp)
  residuals=load(selection['residual_decisions'])['residual_targets']
  for b in whole['operative_binding_assignments']:
   pair=(b['commitment_id'],b['facet_id']);b['current_precise_scoped_residual_refs']=[ref(selection['residual_decisions'],'/residual_targets/'+rid.replace('~','~0').replace('/','~1')) for rid,r in residuals.items() if pair in {(x['commitment_id'],x['facet_id']) for x in r['existing_bindings']}]
   b['current_coverage_field_precedence']=pin(selection['coverage_field_precedence'])
  for t in tests:t['current_coverage_field_precedence']=pin(selection['coverage_field_precedence']);t['current_scoped_qualification_admission']=pin(selection['scoped_qualification_admission'])
 if selection.get('completed_whole_inputs'):
  lifecycle=load(selection['completed_whole_inputs']);assert {(r['commitment_id'],r['facet_id']) for r in lifecycle['completed_bindings']}=={(r['commitment_id'],r['facet_id']) for r in whole['completed_whole_inputs']['assignments']}
 if selection:
  whole['root_authority_inputs_pending']=[]
 for f in whole['facet_assignments']:f['all_current_guards_and_receiver_bindings_retained']=True
 consumed={x for t in tests for x in t['consumes_record_ids']};selectedids={r['id'] for r in selected}
 extension={
  'source':pin('planning/after-theory386/discussion-cayley-menger-v1.json'),
  'accepted_extensions':[{'supplement_test_ordinal':1,'actual_theory387_result_inputs':['t387-work2-metric-profile','t387-work2-period-quotient'],'successor_test_ordinals':[1,55]}, {'supplement_test_ordinal':2,'actual_theory387_result_inputs':['t387-integral-chain-metric-cancellation','t387-metric-contraction-formal-kernel'],'successor_test_ordinals':[51,53,56]}, {'supplement_test_ordinal':3,'actual_theory387_result_inputs':['t387-period-cell-tangent-metric'],'successor_test_ordinals':[52,55]}],
  'additional_discovered_metric_compiler_test':57,
  'rank_guard':'The full3x3 positive tangent Gram has rank3; its correction H-I=uu^T+vv^T has rank2. Tangent distances are not curved finite distances.'}
 budget={'substantive_units':84,'protected_paper_to_execution_units':30,'protected_fraction':30/84,'minimum_fraction':0.25,'counted_only_if':'Actual changed literal source-to-receiver implementation, exact reconstruction or new source-driven construction; reading, routing, administration and historical replay receive zero paper-execution credit.','source_action_count':46,'shared_families_count_once':True,'planned_lane_units':{'primary_geometry_metric_integral_frontier':34,'literal_paper_to_execution':30,'receiver_local_continuity_and_postchange_revisit':12,'benchmark_halo_and_trajectory_policy':8},'mandatory_recurring_lanes':['fresh blind sentinels for Hodge, categorical-Kahler, discrete-Lie and condensed-perfectoid before suggestions','fresh exact-source, atlas-adapter and orthogonal-surprise readers after blind seal','independent receiver-local reconstruction and source verification','canonical verifier-constrained trajectories, temporal/whole-lineage holdouts, equal-checker-budget symbolic baselines and hostile abstention'],'training_readiness':'Training remains disabled unless a new explicit readiness gate passes; automatic_promotions=0.'}
 packet={'schema':'Theory387AdvisorySuccessorTestPortfolio-v1','campaign':'Theory388-unopened','authority':'advisory-plan-not-execution','root_adopted':False,'automatic_promotions':0,'inputs':inputs+[pin(current_path)],'reference_documents':copy.deepcopy(oldwhole['reference_documents']),'tests':tests,'counts':{'tests':57,'inherited_test_lineages':54,'accepted_metric_discussion_extensions':3,'parents':63,'facets':556,'bindings':2290,'literal_source_actions':46,'historical_contexts':5307,'completed_whole_inputs':94,'selected_current_records':len(selected)},'accepted_extension_coverage':extension,'protected_paper_implementation_budget':budget,'selected_record_coverage':{'consumed_ids':sorted(consumed),'unconsumed_current_ids':sorted(selectedids-consumed),'unknown_draft_ids':sorted(consumed-selectedids)},'current_record_authority_pending':not bool(selection),'review_qualification_precedence':'Current independent-review corrections and final root adjudication override unqualified primary or draft wording; no original guard is removed.'}
 dump('advisory-successor-test-portfolio-v1.json',packet);dump('next-tests-v1.json',packet);dump('whole-view-assignment-v1.json',whole);dump('literal-source-actions-v1.json',{'schema':'Theory387SuccessorLiteralSources-v1','source_actions':source,'automatic_promotions':0});dump('extension-coverage-v1.json',extension);dump('protected-effort-plan-v1.json',budget)
 # This validates conservation, not mathematical completion or root publication.
 bindings={(b['commitment_id'],b['facet_id']) for b in whole['operative_binding_assignments']};oldbindings={(b['commitment_id'],b['facet_id']) for b in oldwhole['operative_binding_assignments']}
 checks={'all54_original_tests_exactly_once':sorted(t['inherited_original_ordinal'] for t in tests if 'inherited_original_ordinal'in t)==list(range(1,55)), 'all57_experiments_distinct':len({t['experiment'] for t in tests})==57,'all_original_test_refs_preserved':all(t['original_theory387_test']==byord[t['ordinal']]['ref'] for t in tests[:54]),'all46_literal_sources_exactly_once':sorted(s['source_action_ordinal'] for s in source)==list(range(46)), 'all46_changed_source_passes':all(s['concrete_changed_source_pass']!=s['theory387_previous_source_followup'] for s in source),'all2290_binding_pairs_conserved':bindings==oldbindings and len(bindings)==2290,'all63_parents_conserved':{x['commitment_id'] for x in whole['parent_assignments']}=={x['commitment_id'] for x in oldwhole['parent_assignments']} and len(whole['parent_assignments'])==63,'all556_facets_conserved':{x['facet_id'] for x in whole['facet_assignments']}=={x['facet_id'] for x in oldwhole['facet_assignments']} and len(whole['facet_assignments'])==556,'historical_context_pin_unchanged':whole['all5307_historical_contexts']==oldwhole['all5307_historical_contexts'],'completed94_input_descriptor_unchanged':whole['completed_whole_inputs']==oldwhole['completed_whole_inputs'],'all165_analytic_qualification_pin_retained':whole['additive_analytic_source_qualifications']==oldwhole['additive_analytic_source_qualifications'],'every_binding_has_proposed_context':all(b['successor_test_context'] for b in whole['operative_binding_assignments']),'every_parent_has_changed_pass':all(p['concrete_changed_input_pass'] for p in whole['parent_assignments']),'all_selected_records_consumed':not(selectedids-consumed),'all3_accepted_extensions_mapped':sorted(x['supplement_test_ordinal'] for x in extension['accepted_extensions'])==[1,2,3],'protected_effort_at_least25percent':budget['protected_fraction']>=.25,'no_successor_executed_or_admitted':all(t['status']=='advisory-next-attempt-not-executed' and not t['root_adopted_experiment'] for t in tests)}
 dump('validation-v1.json',{'schema':'Theory387SuccessorPlanValidation-v1','status':'PASS' if all(checks.values()) else 'FAIL','checks':checks,'automatic_promotions':0,'scope':'Conservation and planned experiments only; root current publication/lifecycle and final analytic review remain pending.','inputs':[pin('campaign-code/theory387/successor-prep/specs_v1.py'),pin('campaign-code/theory387/successor-prep/build_successor_v1.py')]});print(json.dumps(checks,indent=2));assert all(checks.values())
if __name__=='__main__':main()
