"""Freeze exact original continuity operands and new cross-line questions.
Primary packets are already visible: this is a post-discovery follow-up freeze,
not a blind benchmark or a claim that primary candidate choice followed it.
"""
from common_v1 import *
import sys,collections
sys.path.insert(0,str(ROOT/'campaign-code/theory397/publication-prep'))
from compact_questions_v1 import resolve_questions
sp='campaign-code/theory397/execution-scope-v1.json';s=read(sp)
old='campaign-code/theory396/continuity-review/literal-producer-questions-v1.json.gz'
Q=read(old);C=read(s['complete_inputs']['current_coverage']);parents=resolve_questions(s)
owners={i:lane for lane,p in s['assignments'].items() for i in read(p)['binding_row_indices']}
keys=('all_historical_context_indices','binding_index','commitment_id','completion_display_kind','facet_id','guards','guards_authority','literal_completion_test','literal_context_ref','literal_facet_question','operative_incidence_index','original_binding_ref','original_parent_completion_test','original_parent_question','original_question_ref','original_registered_test_payload','question_display_kind','registered_producer_obligation')
rows=[]
for i,(q,c) in enumerate(zip(Q['rows'],C['rows'])):
 assert q['binding_index']==i and (q['commitment_id'],q['facet_id'])==(c['commitment_id'],c['facet_id'])
 assert q['all_historical_context_indices']==c['all_context_indices']
 n={k:q[k] for k in keys};n.update(inherited_literal_record=ptr(old,'/rows/'+str(i)),inherited_coverage_record=dict(manifest=s['complete_inputs']['current_coverage'],json_pointer='/rows/'+str(i),full_record_preserved=True),current_campaign_owner=owners[i],incoming_current_residual=c['current_residual'],prior_scoped_inputs=c['current_completed_clause_inputs'],prior_scoped_residuals=c['current_precise_scoped_residuals'])
 n['new_prospective_query_operands']=dict(original_parent_question=n['original_parent_question'],literal_question=n['literal_facet_question'],literal_completion_test=n['literal_completion_test'],current_missing_input=n['incoming_current_residual'],active_guards=q['guards'].get('active',[]) if isinstance(q['guards'],dict) else q['guards'])
 n['query_sha256']=digest(n['new_prospective_query_operands']);rows.append(n)
assert len(rows)==2290 and len({r['facet_id']for r in rows})==556 and len({r['commitment_id']for r in rows})==63
qpin=save('literal-producer-questions-v1.json.gz',dict(schema='Theory397LiteralProducerQuestions-v1',rows=rows,original_question_display_fallbacks=Q['original_question_display_fallbacks'],completion_operand_fallbacks=Q['completion_operand_fallbacks'],original_wording_claimed_recovered_for_fallbacks=False,automatic_promotions=0))
pp=save('full-parent-resolution-audit-v1.json',dict(schema='Theory397FullParentSemanticResolution-v1',scope=pin(sp),parent_count=63,full_resolution_canonical_sha256=digest(parents),full_addenda_resolved=True,all_original_predicates_preserved=True,resolver=pin('campaign-code/theory397/publication-prep/compact_questions_v1.py'),automatic_promotions=0))
save('question-freeze-v1.json',dict(schema='Theory397PostDiscoveryContinuityQuestionFreeze-v1',scope=pin(sp),question_file=qpin,full_parent_resolution=pp,counts=dict(parents=63,facets=556,bindings=2290,literal_subclauses=3311,historical_contexts=5307,completed_inputs=94,literal_sources=46,supplemental_sources=23,tests=74),primary_candidate_visibility='All three primary packets and geometry review visible; analytic and root reviews and root selection are pending. This freeze is a retrospective continuity query, not a blind campaign pass or pre-constructor research.',independent_binding_experiments_claimed=0,automatic_promotions=0))
print('Frozen all original397 commitment predicates and current396 residual inputs.')
