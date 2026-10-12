"""Freeze literal operands before new scoped candidate matching."""
from common_v1 import *
import importlib.util,subprocess,collections
s='campaign-code/theory390/execution-scope-v1.json';scope=read(s)
spec=importlib.util.spec_from_file_location('opening',ROOT/'campaign-code/theory390/prep/opening_helper_v2.py');opening=importlib.util.module_from_spec(spec);spec.loader.exec_module(opening)
parents=opening.resolve_questions(scope)
assert len(parents)==63
old='campaign-code/theory389/continuity-review/literal-producer-questions-v1.json.gz'
coverage=scope['complete_inputs']['current_coverage'];Q=read(old);C=read(coverage)
owners={i:lane for lane,p in scope['assignments'].items() for i in read(p)['binding_row_indices']}
rows=[]
keys=('all_historical_context_indices','binding_index','commitment_id','completion_display_kind','facet_id','guards','guards_authority','literal_completion_test','literal_context_ref','literal_facet_question','operative_incidence_index','original_binding_ref','original_parent_completion_test','original_parent_question','original_question_ref','original_registered_test_payload','question_display_kind','registered_producer_obligation')
for i,(q,c) in enumerate(zip(Q['rows'],C['rows'])):
 assert q['binding_index']==i and (q['commitment_id'],q['facet_id'])==(c['commitment_id'],c['facet_id'])
 assert q['all_historical_context_indices']==c['all_context_indices']
 n={k:q[k] for k in keys};n.update(inherited_literal_record=ptr(old,'/rows/'+str(i)),inherited_coverage_record=dict(manifest=coverage,json_pointer='/rows/'+str(i),full_record_preserved=True),current_campaign_owner=owners[i],incoming_current_residual=c['current_residual'],prior_scoped_inputs=c['current_completed_clause_inputs'],prior_scoped_residuals=c['current_precise_scoped_residuals'])
 n['new_prospective_query_operands']=dict(original_parent_question=n['original_parent_question'],literal_question=n['literal_facet_question'],literal_completion_test=n['literal_completion_test'],current_missing_input=n['incoming_current_residual'],active_guards=q['guards'].get('active',[]) if isinstance(q['guards'],dict) else q['guards'])
 n['query_sha256']=digest(n['new_prospective_query_operands']);rows.append(n)
assert len(rows)==2290 and len({r['facet_id'] for r in rows})==556 and len({r['commitment_id'] for r in rows})==63
assert collections.Counter(owners.values())=={'integral-history':750,'geometry':590,'analytic':950}
f=save('literal-producer-questions-v1.json.gz',dict(schema='Theory390LiteralProducerQuestions-v1',rows=rows,original_question_display_fallbacks=Q['original_question_display_fallbacks'],completion_operand_fallbacks=Q['completion_operand_fallbacks'],original_wording_claimed_recovered_for_fallbacks=False,automatic_promotions=0))
save('question-freeze-v1.json',dict(schema='Theory390ProspectiveQuestionFreeze-v1',utc=utc(),baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),scope=pin(s),question_file=f,inputs=[pin(old),coverage,scope['complete_inputs']['historical_contexts'],scope['complete_inputs']['literal_and_supplemental_sources'],scope['operative_binding_view'],scope['local_debt_lifecycle']],resolved_parent_semantics_sha256=digest(parents),full_parent_resolution=True,counts=scope['counts'],search_has_run=False,budget=dict(new_scoped_candidates=68,current_services=165,new_contracts='all exact lane proposals, expected12; record actual count before probing',display_per_collection=3),proposal='Compare new donor proofs and proposed contracts with every literal receiver predicate. Guard differences create producer questions, never silent changes to the receiver.',probe_rule='Freeze question then pin candidate catalogue and run all bounded whole-token comparisons. Per-parent incidence is a watch trigger. A supplied incompatible producer, no visible exact producer, source uncertainty and proved bounded obstruction remain distinct.',closure_rule='No whole-binding completion is recommended without proof of the full original predicate; all inherited completed inputs remain pinned, without replay.',source_actions_and_contexts_are_not_receiver_executions=True,automatic_promotions=0,script=pin(OUT/'freeze_questions_v1.py')))
print('Frozen2290 literal questions; complete63-parent scope resolved before candidate matching.')
