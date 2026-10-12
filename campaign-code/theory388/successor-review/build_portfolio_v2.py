#!/usr/bin/env python3
"""Serialize reviewed-input successor proposals; writes only this advisory lane."""
import hashlib,json
from collections import Counter
from pathlib import Path
from plan_rows_v1 import PLANS,SOURCE_NEXT
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):
 b=(ROOT/p).read_bytes();return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def ref(p,pointer):return {'manifest':pin(p),'json_pointer':pointer,'full_record_preserved':True}
def write(name,obj):
 p=OUT/name;p.write_text(json.dumps(obj,ensure_ascii=False,indent=2,sort_keys=True)+'\n');return p
PREV='campaign-code/theory387/root/successor-test-portfolio-v2.json'
SELECTED='campaign-code/theory388/root/selected-records-input-v2.json'
WHOLE='campaign-code/theory387/successor-prep/whole-view-assignment-v2.json'
ASSIGN='campaign-code/theory388/continuity-prep/complete-assignment-v1.json'
SOURCES='campaign-code/theory386/continuity-prep/generated/all-literal-source-actions-v1.json'
REVIEWS=[f'campaign-code/theory388/review-{lane}/review-v1.json' for lane in ['integral','analytic','geometry']]
CROSS='campaign-code/theory388/root/cross-review-v1.json'
old=read(PREV)['tests'];selected=read(SELECTED)['records'];whole=read(WHOLE)
sources=read(SOURCES)['source_actions']
assert sorted(t['ordinal'] for t in old)==list(range(1,58))
assert set(PLANS)==set(range(1,60));assert set(SOURCE_NEXT)==set(range(46))
assert len(selected)==62 and read(SELECTED)['root_adjudicated']
bytest={n:[] for n in range(1,60)}
for i,r in enumerate(selected):
 for n in r['test_ordinals']:bytest[n].append((i,r))
for n in [58,59]:
 bytest[n]=[(i,r) for i,r in enumerate(selected) if r['id'] in ['t388-history-monodromy-explicit-cycle-and-observer-square','t388-heisenberg-varying-metric-ricci-flow']]
assert all(bytest.values())
# Preserve the original ordered double-cover centre sequence as well as the executed local model.
a,b,c=PLANS[22]
PLANS[22]=(a+' For the original ordered double-cover sequence, enumerate every centre and its multiplicity before applying the local model.',b+' The original global ordered double-cover centre sequence is also required.',c)
rows=[]
for n in range(1,60):
 previous=old[n-1] if n<=57 else None
 next_test,missing,hostile=PLANS[n]
 parents=sorted({p for _,r in bytest[n] for p in r['parents']})
 source_ords=previous.get('source_action_ordinals',[]) if previous else ([25,26] if n==58 else [38])
 d={
  'ordinal':n,'id':previous['id'].replace('t388-','t389-',1) if previous else ('t389-heisenberg-bar-geometric-orientation' if n==58 else 't389-heisenberg-finite-cover-normalized-heat-entropy'),
  'status':'advisory-successor-proposal-not-executed','automatic_promotions':0,
  'root_adopted':False,'root_adoption_required':True,
  'inherited_original_ordinals':[n] if previous else [],
  'predecessor_test_ids':[previous['id']] if previous else [],
  'full_inherited_question_and_guards_ref':ref(PREV,f'/tests/{n-1}') if previous else None,
  'next_exact_test':next_test,'cheapest_falsifier':hostile,
  'inherited_hostile_controls':previous.get('hostile_controls',previous.get('cheapest_falsifier')) if previous else 'All action, orientation, state and generator markings must be retained.',
  'missing_registered_producer':{
   'registered_commitment_ids':parents,'exact_required_input':missing,
   'registration_scope':'Existing parent/receiver obligations; this proposal neither registers a callable producer nor creates a new facet.',
   'registered_question_refs':ref(WHOLE,'/parent_assignments'),
   'current_root_residual_refs':[ref(SELECTED,f'/records/{i}/remaining_operand') for i,_ in bytest[n]],
   'producer_status':'required-interface-or-construction-not-yet-supplied'
  },
  'consumes_record_ids':[r['id'] for _,r in bytest[n]],
  'current_root_admitted_input_refs':[ref(SELECTED,f'/records/{i}') for i,_ in bytest[n]],
  'current_exact_residuals':[r['remaining_operand'] for _,r in bytest[n]],
  'source_action_ordinals':source_ords,
  'source_action_relationship':'Same numbered literal source actions remain required. New source applications below supplement rather than replace them.',
  'broader_nonclaims':[previous.get('broader_nonclaim','No broad parent closure from a finite local result.') if previous else 'No original Work2/Psi, physical-law, property-T or Hodge adapter follows from the compact Heisenberg model.',
   'No unexecuted proposal, source association, matching family or bounded no-path search promotes a mathematical claim.'],
  'bounded_success':'Construct the stated typed map or derive an exact obstruction on that declared receiver, publish its full guards and residual, and preserve the broader parent question.',
  'reopening_conditions':[
   'A supplied producer satisfying the exact_required_input above, or a new result changing its coefficient/domain/action/realization guard, requires a fresh receiver-local attempt.',
   'Different source mechanisms and broader original receivers remain live after a bounded ansatz failure; do not close their parent using this local test.'
  ],
  'completed_results_are_inputs':True,'replay_completed_proofs_as_new_work':False,
  'broader_parents_remain_open':True,'whole_binding_coverage_from_this_test_alone':False,
 }
 if n in [28,51,58,59]:
  d['completed_crossline_identity_ref']=pin(CROSS)
  d['completed_crossline_input']='The varying compact metric, Ricci flow and finite-cover evolving-heat identity are already proved. Only the stated orientation/normalized transfer/original-receiver maps remain pending.'
 if n in [24,32,33]:
  d['corrected_source_premise']='The eighteen prescribed source Clifford components are algebraic primitive Mukai p, not eighteen transcendental test inputs. The g=512 Ext bound passes:176897<=523779.'
 rows.append(d)
# Keep every source action address, original words and each reviewed current application by immutable references.
source_rows=[]
for n,src in enumerate(sources):
 associations=[]
 for i,r in enumerate(selected):
  for j,a in enumerate(r.get('source_action_results',[])):
   if a.get('source_action_ordinal')==n:associations.append(ref(SELECTED,f'/records/{i}/source_action_results/{j}'))
 assert associations,('missing reviewed source association',n)
 root_action=src['literal_action']['full_root_retained_source_action']['action']
 testnums=[r['ordinal'] for r in rows if n in r['source_action_ordinals']]
 assert testnums,('unassigned source',n)
 source_rows.append({
  'source_action_ordinal':n,'registered_commitment_id':src['commitment_id'],
  'original_literal_source_action_ref':ref(SOURCES,f'/source_actions/{n}'),
  'original_literal_next_action':root_action.get('next_action',root_action.get('action')),
  'original_literal_falsifier':root_action.get('falsifier_next_actual_test',root_action.get('falsifier')),
  'next_source_application':SOURCE_NEXT[n],
  'candidate_successor_test_ordinals':testnums,
  'current_root_reviewed_source_association_refs':associations,
  'association_role_policy':'Only receiver-local-mechanism-execution denotes mechanism execution. Guard investigations, independently derived adjacent mathematics and campaign-context-only links retain distinct authority and earn no automatic paper implementation credit.',
  'association_roles':[{'record_id':r['id'],'source_association_class':a['source_association_class'],'source_context_only':a['source_context_only'],'root_classification_ref':a.get('source_classification_review'),'association_ref':ref(SELECTED,f'/records/{i}/source_action_results/{j}')} for i,r in enumerate(selected) for j,a in enumerate(r.get('source_action_results',[])) if a.get('source_action_ordinal')==n],
  'all_source_hypotheses_and_remaining_inputs_preserved':True,
  'current_review_qualifications_override_frozen_draft':True,
  'literal_source_action_closed':False,'source_reading_alone_spends_paper_execution_budget':False,
  'guarded_reopening':'Reopen on an actual operand satisfying this literal source action and its current reviewed receiver/domain/coefficient guards; a related family or a retrieval hit is insufficient.',
  'automatic_promotions':0,
 })
sourcefile=write('source-followups-v2.json',{'schema':'Theory388AdvisoryTheory389LiteralSourceFollowups-v2','count':46,'source_action_ordinals_zero_based':True,'source_actions':source_rows,'root_adoption_required':True,'automatic_promotions':0})
# Coherent work bundles are scheduling only. Every inherited test and every whole-view row is retained.
bundles=[
 ('retained-metrics-and-integral-composition',[1,43,51,54,55,56,57],16,6,'Actual optimal sections, integral connecting cocycles and marked metric invariants across composition.'),
 ('original-cells-history-and-native-operations',[2,3,4,5,6,7,36,37,38,39,40,44,46,48,53],22,6,'Actual attaching maps, whole-cylinder laws, higher relations and branch-correct native realization.'),
 ('group-orientation-and-evolving-heat',[25,28,58,59],12,4,'Marked group/cell orientation and finite-cover state/heat transfer with original-loop obstructions.'),
 ('object-gamma-rdic-domains',[8,9,10,11,12,30,34,35,45,49,52],20,6,'Physical law/core maps, native certified intervals and complementary entropy production control.'),
 ('foxh-stein-and-identifiable-laws',[13,14,41],10,4,'Exact original-law transforms, damped source ports and controlled finite-family approximation.'),
 ('algebraic-compiler-producers',[15,16,17,18,19,23,24,29,31,32,33,42,47,50],24,6,'New actual cycle/H1/Mukai producers and independent integral markings before target transport.'),
 ('floer-degeneration-and-jacobian-descent',[20,21,22],10,3,'Counts, orientations and same-model cycle specialization on actual geometric carriers.'),
 ('condensed-perfectoid-base-change',[26,27],6,1,'Actual ring specialization and tensor-limit comparison beyond the perfect scalar control.'),
]
assert sorted(n for _,ns,_,_,_ in bundles for n in ns)==list(range(1,60))
assert sum(b[2] for b in bundles)==120 and sum(b[3] for b in bundles)==36
bundle_rows=[{'id':name,'test_ordinals':ns,'estimated_substantive_work_units':total,'protected_source_implementation_work_units':paper,'mathematical_scope':desc,'sequence_not_scope_narrowing':True} for name,ns,total,paper,desc in bundles]
coverage={
 'schema':'Theory388AdvisoryTheory389CompleteConsumptionMap-v2','automatic_promotions':0,
 'previous57_test_consumption':[{'original_ordinal':t['ordinal'],'historical_test_id':t['id'],'successor_ordinal':t['ordinal'],'successor_id':rows[t['ordinal']-1]['id'],'literal_full_reference':ref(PREV,f"/tests/{t['ordinal']-1}"),'source_action_ordinals_unchanged':t.get('source_action_ordinals',[]),'new_result_ids_consumed':rows[t['ordinal']-1]['consumes_record_ids']} for t in old],
 'all62_root_admitted_record_consumption':[{'record_id':r['id'],'root_record_ref':ref(SELECTED,f'/records/{i}'),'successor_test_ordinals':[t['ordinal'] for t in rows if r['id'] in t['consumes_record_ids']],'new_parent_or_binding_completion':False} for i,r in enumerate(selected)],
 'whole_view_retention':{
   'manifest':pin(WHOLE),'63_parents':ref(WHOLE,'/parent_assignments'),'556_facets':ref(WHOLE,'/facet_assignments'),
   '2290_live_bindings':ref(WHOLE,'/operative_binding_assignments'),'46_source_actions':ref(WHOLE,'/source_action_assignments'),
   '5307_historical_contexts':whole['all5307_historical_contexts'],'94_completed_whole_inputs':ref(WHOLE,'/completed_whole_inputs'),
   'completed_input_prefix_unchanged':True,'every_literal_question_completion_test_guard_and_current_residual_retained':True,
   'generated_contextual_rows_are_not_independent_math_or_completion':True,
 },
 'current_continuity_repair':{
  'seal':pin('campaign-code/theory388/continuity-review/seal-v1.json'),
  'question_text_limitations':'The current repair discloses74 explicit question-wording fallbacks and54 completion-operand fallbacks where inherited display text was null. Pinned original guard/completion contexts remain available; these fallbacks do not invent recovered source wording or prove a receiver construction.',
  'binding_supplement':pin('campaign-code/theory388/continuity-review/complete-binding-supplement-v3.json.gz'),
  'source_action_supplement':pin('campaign-code/theory388/continuity-review/source-action-supplement-v3.json'),
  'summary':pin('campaign-code/theory388/continuity-review/summary-v3.json'),
  'successor_preservation':pin('campaign-code/theory388/continuity-review/successor-preservation-v3.json'),
  'status':'Fresh advisory literal-question producer probes are frozen by exact pins; root remains sole substantive-attempt/admission authority.',
  'precedence':'Current root-admitted reviewed residual and repaired literal producer search qualify older triage; they do not delete original questions or add closures.'
 },
 'source_followups':pin(str(sourcefile.relative_to(ROOT))),
 'all_consumed_records_have_successor':True,'all_original_tests_covered':True,
}
assert all(r['successor_test_ordinals'] for r in coverage['all62_root_admitted_record_consumption'])
covfile=write('complete-consumption-map-v2.json',coverage)
portfolio={
 'schema':'Theory388AdvisoryTheory389SuccessorTestPortfolio-v2',
 'campaign':'theory389','authority':'Advisory successor plan, not execution or admission. Theory388 root alone may adopt it.',
 'root_adjudicated':False,'root_adoption_required':True,'automatic_promotions':0,
 'mathematical_scope':'Construct structure-preserving maps that survive integral coefficients, retained choices, geometry, probability and composition. Consume the current exact local results; pursue the explicitly missing original-receiver producers instead of replacing them by new analogies.',
 'counts':{'inherited_tests':57,'inherited_tests_covered':57,'new_discovery_tests':2,'total_tests':59,'root_admitted_inputs_consumed':62,'parents':63,'facets':556,'live_bindings':2290,'literal_source_actions':46,'historical_contexts':5307,'completed_whole_inputs':94},
 'supersedes_current_pointer_only':pin('campaign-code/theory388/successor-review/successor-test-portfolio-v1.json'),
 'mathematical_plan_unchanged_from_v1':True,
 'source_association_role_counts':dict(Counter(a['source_association_class'] for r in selected for a in r.get('source_action_results',[]))),
 'additional_current_source_associations':[{'record_id':r['id'],'association_ref':ref(SELECTED,f'/records/{i}/source_action_results/{j}'),'source_association_class':a['source_association_class'],'source_context_only':a['source_context_only']} for i,r in enumerate(selected) for j,a in enumerate(r.get('source_action_results',[])) if a.get('source_action_ordinal') not in range(46)],
 'source_role_authority_rule':'Keep all116 classified associations distinct. Only31 are mechanism-execution associations; association counts never measure actual work units. The37 context-only links do not create receiver applications.',
 'baseline_inputs':{'original57_portfolio':pin(PREV),'theory388_complete_assignment':pin(ASSIGN),'current_root_selected':pin(SELECTED),'current_source_classifications':pin('campaign-code/theory388/root/source-association-classification-v1.json'),'current_reviewed_mathematics_freeze':pin('campaign-code/theory388/root/reviewed-mathematics-freeze-v3.json'),'current_receiver_qualifications':pin('campaign-code/theory388/root/reviewed-record-receiver-qualifications-v3.json'),'independent_reviews':[pin(p) for p in REVIEWS],'root_cross_review':pin(CROSS),'whole_view':pin(WHOLE)},
 'source_followups':pin(str(sourcefile.relative_to(ROOT))),
 'complete_consumption_mapping':pin(str(covfile.relative_to(ROOT))),
 'tests':rows,'coherent_execution_bundles':bundle_rows,
 'protected_paper_implementation_budget':{
   'unit':'Predeclared estimated bounded substantive research/implementation work unit; not measured wall time.',
   'total_units':120,'protected_units':36,'fraction':0.30,'required_minimum_fraction':0.25,
   'reconcile_actual_effort_at_closure':True,
   'credit_requires':'Actual source-to-receiver constructor/checker implementation attempt, changed valid input, hostile guard and receiver-local adjudication. Reading, retrieval, contracts, administration and unchanged replay do not count.',
   'fallback_if_blocked':'Pursue the exact missing producer or another unconverted mechanism in the same full portfolio; retain the original blocker. No promotion quota.'
 },
 'additional_mechanism_leads':[
  {'source':'2609.34751','pinned_source_read':pin('campaign-code/theory388/root/source-mechanism-read-v1.json'),'successor_test_ordinals':[56],'next_application':'Implement the constrained composition correction using the reviewed Schur mechanism on the actual graded chain receiver, with dependence and rank guards.'},
  {'source':'2609.40042v1','pinned_source_read':pin('campaign-code/theory388/root/nilmanifold-source-read-v1.json'),'successor_test_ordinals':[58,59],'next_application':'Use the already reconstructed Nomizu/Ricci metric as input to the genuine orientation and normalized cover-transfer maps; do not re-count the curvature proof.'},
  {'source':'2609.17183v1','pinned_source_read':pin('campaign-code/theory388/root/nilmanifold-source-read-v1.json'),'successor_test_ordinals':[59],'next_application':'Retain the signature-aware curvature guard while building evolving positive-metric heat/core transport; timelike-centre formulas are hostile controls.'}
 ],
 'mandatory_recurrent_lanes':{
  'blind_benchmark_halo':'Fresh blind sentinel for all four clients before conditioned/source suggestions; frozen packet, then typed triggers for deeper attacks and compact no-change receipts where unaffected.',
  'corpus_observatory':'Fresh exact-source and atlas-adapter readers on pinned read-only poly-assist material after the blind freeze; keep a cross-paper/historical-reopening role and reserve the source implementation units above.',
  'trajectory_policy':'Fresh version-pinned trajectories with family deduplication, temporal and whole-lineage holdouts, equal actual checker budgets, hostile abstention and useful partials. No return-conditioned/RL training absent an explicit readiness gate; no automatic atlas mutation.',
  'search_and_publication':'Freeze a question before each constructor choice; preserve proposal/probe/feedback; publish native composition, separately callable checkers and written results separately and test current manual recipes.',
  'continuity':'Every2290 literal binding receives substantive construction, source investigation or a prospective probe of its registered producer/exact missing input; no contextual association or generated receipt supplies mathematical coverage.'
 },
 'whole_scope_rule':'All59 tests sequence, and do not replace, the complete63-parent556-facet2290-binding46-action5307-context view. All94 completed whole inputs stay completed. New discoveries become explicit same-parent commitments before scope freeze; no broad closure follows from a local example.',
 'shared_family_accounting':'Tests28 and58 share the orientation construction; test28 additionally retains original Work2/Psi obligations. Tests51 and59 may consume the same Heisenberg carrier but have different integral-diagram and normalized-state targets. Shared evidence is one mathematical family, never independent sample or effort credit.',
 'execution_status':'No Theory389 test was executed by this planning lane.',
}
write('successor-test-portfolio-v2.json',portfolio)
summary={'schema':'Theory388SuccessorPlanningSummary-v2','counts':portfolio['counts'],'estimated_source_implementation_fraction':0.30,'all_original_questions_retained':True,'all_current_inputs_consumed':True,'new_tests':[58,59],'important_qualifications':['The finite-cover metric/heat identity is a completed input, not an open test.','K3 Ext bound passes atg512; prescribed algebraic Mukai p remains absent.','All whole-orderCM11 norms are already covered; seek outside-W geometry and independentNS marking.','The third optimal-section composition has a strict exact defect; derive a correction, not another unqualified optimum claim.','Source22 still lacks the original cube/prior map; localFermat/Gamma and mass20/81 do not discharge it.','The correctedB(F3)=C6 source interpretation is preserved.'],'source_association_role_counts':portfolio['source_association_role_counts'],'current_selected_version':2,'current_continuity_version':3,'execution_performed':False,'automatic_promotions':0,'root_adoption_required':True}
write('summary-v2.json',summary)
print(json.dumps({'portfolio':str((OUT/'successor-test-portfolio-v2.json').relative_to(ROOT)),'tests':59,'source_followups':46,'consumed_root_records':62,'paper_fraction':0.3},sort_keys=True))
