"""Freeze all original predicates by exact pair; historical indices retain their gaps."""
from common_v1 import *
import sys
sys.path.insert(0,str(ROOT/'campaign-code/theory399/publication-prep'))
from compact_questions_v1 import resolve_questions
sp='campaign-code/theory399/execution-scope-v1.json';s=read(sp)
old='campaign-code/theory398/continuity-review/literal-producer-questions-v1.json.gz';Q=read(old)
C=read(s['complete_inputs']['current_coverage']);parents=resolve_questions(s)
oldpairs={(r['commitment_id'],r['facet_id']):(i,r)for i,r in enumerate(Q['rows'])}
owners={tuple(p):lane for lane,a in s['assignments'].items()for p in read(a)['binding_pairs']}
keys=('all_historical_context_indices','binding_index','commitment_id','completion_display_kind','facet_id','guards','guards_authority','literal_completion_test','literal_context_ref','literal_facet_question','operative_incidence_index','original_binding_ref','original_parent_completion_test','original_parent_question','original_question_ref','original_registered_test_payload','question_display_kind','registered_producer_obligation')
rows=[]
for i,c in enumerate(C['rows']):
 pp=(c['commitment_id'],c['facet_id']);j,q=oldpairs[pp];assert q['binding_index']==c['binding_index'];assert q['all_historical_context_indices']==c['all_context_indices']
 n={k:q[k]for k in keys};n.update(current_array_index=i,inherited_literal_record=ptr(old,'/rows/'+str(j)),inherited_coverage_record=dict(manifest=s['complete_inputs']['current_coverage'],json_pointer='/rows/'+str(i),full_record_preserved=True),current_campaign_owner=owners[pp],incoming_current_residual=dict(manifest=s['complete_inputs']['current_coverage'],json_pointer='/rows/'+str(i)+'/current_residual',full_record_preserved=True),prior_scoped_inputs=c['current_completed_clause_inputs'],prior_scoped_residuals=c['current_precise_scoped_residuals'])
 n['new_prospective_query_operands']=dict(original_parent_question=n['original_parent_question'],literal_question=n['literal_facet_question'],literal_completion_test=n['literal_completion_test'],current_missing_input=n['incoming_current_residual'],active_guards=q['guards'].get('active',[])if isinstance(q['guards'],dict)else q['guards'])
 n['query_sha256']=digest(n['new_prospective_query_operands']);rows.append(n)
assert len(rows)==2288 and len({r['facet_id']for r in rows})==555 and len({r['commitment_id']for r in rows})==63
assert set(range(2290))-{r['binding_index']for r in rows}=={195,1209}
qp=save('literal-producer-questions-v1.json.gz',dict(schema='Theory399LiteralProducerQuestions-v1',rows=rows,original_question_display_fallbacks=Q['original_question_display_fallbacks'],completion_operand_fallbacks=Q['completion_operand_fallbacks'],original_wording_claimed_recovered_for_fallbacks=False,automatic_promotions=0))
pp=save('full-parent-resolution-audit-v1.json',dict(schema='Theory399FullParentSemanticResolution-v1',scope=pin(sp),parent_count=63,full_resolution_canonical_sha256=digest(parents),full_addenda_resolved=True,all_original_predicates_preserved=True,resolver=pin('campaign-code/theory399/publication-prep/compact_questions_v1.py'),automatic_promotions=0))
save('question-freeze-v1.json',dict(schema='Theory399PostDiscoveryContinuityQuestionFreeze-v1',scope=pin(sp),question_file=qp,full_parent_resolution=pp,counts=dict(parents=63,facets=555,bindings=2288,historical_contexts=5307,completed_inputs=96,literal_sources=46,supplemental_sources=27,tests=75),primary_candidate_visibility='All primary and skeptical review packets visible. This is an original-predicate conservation freeze, not blind or before primary constructor choice. The independent primary/review questions have their own prospective freezes; this audit claims no new constructor-choice chronology.',independent_binding_experiments_claimed=0,automatic_promotions=0))
print('Frozen all2288 exact original predicates and current qualified inputs; gaps195/1209 retained.')
