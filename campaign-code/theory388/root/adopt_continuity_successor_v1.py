"""Root's conservative prospective-attempt and complete successor decisions."""
from pathlib import Path
from hashlib import sha256
import copy,gzip,json
R=Path(__file__).resolve().parents[3];D='campaign-code/theory388/';B=D+'root/'
def read(p):
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def put(p,x):
 b=(json.dumps(x,indent=2,sort_keys=True,ensure_ascii=False)+'\n').encode();assert len(b)<100_000_000
 f=R/p;f.parent.mkdir(parents=True,exist_ok=True)
 if f.exists():assert f.read_bytes()==b,p
 else:f.write_bytes(b)
 return pin(p)
def ptr(p,s):return dict(manifest=pin(p),json_pointer=s,full_record_preserved=True)
assert (R/D/'continuity-review/seal-v1.json').exists()
assert (R/D/'successor-review/seal-v2.json').exists()
assert read(D+'review-publication/continuity-audit-v3.json')['status']=='PASS'
assert read(D+'review-publication/question-reference-audit-v1.json')['status']=='PASS'
bp=D+'continuity-review/complete-binding-supplement-v3.json.gz'
doc=read(bp);summary=read(D+'continuity-review/summary-v3.json')
scope=read(D+'execution-scope-v1.json');view=read(scope['operative_binding_view']['path'])
operative={tuple(v) for v in view['operative_pairs']}
rows=doc['rows'];assert len(rows)==len({(b['commitment_id'],b['facet_id']) for b in rows})==2290
assert {(b['commitment_id'],b['facet_id']) for b in rows}==operative
selected=read(B+'selected-records-input-v2.json')['records'];byid={r['id']:r for r in selected}
coverage=[]
for i,b in enumerate(rows):
 assert b['literal_original_question'] and b['literal_completion_test'] and b['exact_missing_input']
 assert b['original_question_ref'] and b['literal_question_and_guard_input']
 assert not b['original_guard_discharged'] and not b['original_facet_closed'] and not b['broader_parent_closed']
 probe=b['prospective_bounded_probe'];assert probe['query_ran'] and probe['public_contract_bound']==155 and probe['changed_scoped_record_bound']==62
 pair=(b['commitment_id'],b['facet_id'])
 rs=[r for r in selected if any((v['commitment_id'],v['facet_id'])==pair for v in r.get('existing_bindings',[]))]
 coverage.append(dict(commitment_id=b['commitment_id'],facet_id=b['facet_id'],lane=b['lane'],
  original_question=b['literal_original_question'],question_display_kind=b['question_display_kind'],
  original_completion_test=b['literal_completion_test'],completion_display_kind=b['completion_display_kind'],
  original_parent_question=b['original_parent_question'],original_parent_completion_test=b['original_parent_completion_test'],
  original_question_ref=b['original_question_ref'],literal_question_and_guard_input=b['literal_question_and_guard_input'],
  independent_reviewed_application=ptr(bp,'/rows/'+str(i)),
  all_context_indices=b['all_historical_context_indices'],literal_original_and_all_current_contexts_retained=True,
  receiver_local_argument='Bounded prospective investigation of this registered missing input under its literal receiver guards. The pinned query actually ran. Results are candidates and exact scoped sub-inputs; registry certificate-field absence is metadata only and establishes no mathematical no-path theorem.',
  registered_required_producer=b['registered_required_producer'],current_residual=b['exact_missing_input'],
  incoming_current_residual=b['incoming_current_residual'],incoming_current_residual_ref=b['incoming_current_residual_ref'],
  current_precise_scoped_residuals=[dict(record_id=r['id'],remaining_operand=r['remaining_operand']) for r in rs],
  current_completed_clause_inputs=[r['id'] for r in rs],
  all_parent_level_new_producers=[r['id'] for r in selected if b['commitment_id'] in r['parents']],
  prospective_bounded_probe=probe,reopening_conditions=b['reopening_conditions'],
  root_qualification='Accept as a substantive prospective missing-producer attempt, never as2290 independent mathematical experiments or execution of every original guard. Consume only explicitly admitted receiver-local inputs and preserve the entire original completion test. Contextual paper links are not applications.',
  prospective_attempt_accepted=True,original_literal_guard_executed=False,independent_experiment_per_binding=False,
  facet_closed=False,broader_parent_closed=False,adjudicated_by='root',automatic_promotions=0))
assert sum(len(r['all_context_indices']) for r in coverage)==5213
source_reviews=[pin(D+'review-'+x+'/'+('source-action-reviews-v1.json' if x=='analytic' else 'source-reviews-v1.json')) for x in ['integral','analytic','geometry']]
cp=put(B+'complete-receiver-coverage-v1.json',dict(schema='Theory388CompleteReceiverCoverage-v1',rows=coverage,
 bindings=2290,facets=556,parents=63,source_actions=46,source_action_reviews=source_reviews,
 original_registered_source_actions=pin(D+'continuity-review/source-action-supplement-v3.json'),
 current_selected=pin(B+'selected-records-input-v2.json'),source_roles=pin(B+'source-association-classification-v1.json'),
 prospective_summary=pin(D+'continuity-review/summary-v3.json'),independent_review=pin(D+'review-publication/continuity-audit-v3.json'),
 independent_question_reference_audit=pin(D+'review-publication/question-reference-audit-v1.json'),
 question_display_fallbacks=74,completion_operand_fallbacks=54,original_wording_claimed_recovered_for_fallbacks=False,
 active_contexts=5213,completed_input_contexts=94,historical_contexts=5307,
 new_whole_binding_closures=0,independent_binding_experiment_claims=0,all_literal_source_actions_partial=True,
 inherited_all165_analytic_qualifications=pin(D+'review-analytic/binding-source-qualifications-review-v1.json'),
 root_adjudicated=True,adjudicated_by='root',automatic_promotions=0))
put(B+'coverage-field-precedence-v1.json',dict(schema='Theory388CurrentCoveragePrecedence-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,
 current_selected=pin(B+'selected-records-input-v2.json'),current_source_roles=pin(B+'source-association-classification-v1.json'),current_binding_coverage=cp,
 policy='Original scope, lifecycle and residual manifests remain immutable. Current selectedv2 source-role classifications supersede v1 source labels without changing the62 mathematical statements. The current coverage is an exact bounded prospective attempt record; older generated binding applicability rows cannot be interpreted as executions.',
 hierarchy=['Original full questions, completion tests and guards remain the standing obligations.','Current reviewed62 mathematical clauses are completed inputs only on their stated receivers.','Current source-role classification controls every113 literal-action association plus3 new source-mechanism associations.','Current v3 continuity supplement/v4 probes controls prospective-attempt evidence and labels all74 question/54 completion fallbacks.','Whole94 completed input prefix remains closed; all2290 remaining bindings and63 broad parents remain pending.'],
 no_ontology_frozen=True,automatic_pending_companions=False))

sp=D+'successor-review/successor-test-portfolio-v2.json';portfolio=read(sp)
assert len(portfolio['tests'])==59 and [t['ordinal'] for t in portfolio['tests']]==list(range(1,60))
for t in portfolio['tests']:
 assert t['next_exact_test'] and t['cheapest_falsifier']
portfolio.update(root_adjudicated=True,adjudicated_by='root',root_adoption_required=False,
 independent_successor_proposal=pin(sp),independent_successor_seal=pin(D+'successor-review/seal-v2.json'),
 root_complete_receiver_coverage=cp,root_source_roles=pin(B+'source-association-classification-v1.json'),
 root_current_selection=pin(B+'selected-records-input-v2.json'),
 root_decision='Adopt all59 concrete tests after reading their changed operands and falsifiers: all57 inherited tests plus geometric orientation and normalized finite-cover heat/entropy. Consume all62 current results, preserve every original binding/source question, and do not executeTheory389 inTheory388.',
 execution_status='ROOT-ADOPTED-COMPLETE-THEORY389-PLAN;NOT-EXECUTED',automatic_promotions=0)
put(B+'successor-test-portfolio-v1.json',portfolio)
put(B+'continuity-successor-admission-v1.json',dict(schema='Theory388RootContinuitySuccessorAdmission-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,
 coverage=cp,successor=pin(B+'successor-test-portfolio-v1.json'),new_original_binding_constructions_asserted=0,
 substantive_attempts='2290 exact bounded prospective queries/probes with registered producer and missing-input guards; not mathematical no-path and not independent experiments.',
 original_display_debt='74 inherited original wordings could not be reconstructed; labeled registered completion requests and pinned full original contexts retain their obligations.54 completion displays select their exact registered missing operands.',
 original_broad_parents_pending=63,completed_whole_inputs_preserved=94,successor_tests=59,successor_opened=False))
print(json.dumps(dict(status='ROOT-CONTINUITY-AND-SUCCESSOR-ADOPTED',bindings=2290,prospective_attempts=2290,new_whole_completions=0,successor_tests=59)))
