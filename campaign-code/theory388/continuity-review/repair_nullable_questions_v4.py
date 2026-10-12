"""Repair nullable inherited displays without inventing an original question.
When original wording is unavailable, expose its registered receiver completion
request and pin the complete original question/guard context explicitly.
"""
from pathlib import Path
import sys,json,hashlib,collections,datetime
P=Path(__file__).resolve().parent;ROOT=P.parents[2];sys.path.insert(0,str(P))
from prepare_questions_v3 import pin,canonical,read,save,ptr,decode,need
oldp='campaign-code/theory388/continuity-review/literal-producer-questions-v3.json.gz';Q=read(oldp)['rows'];I=read('campaign-code/theory386/continuity-prep/generated/operative-inventory-v1.json');sp=I['documents']['opening_scope']['path'];S=read(sp);spref=pin(sp);assert spref==I['documents']['opening_scope'];repairs=[]
for r in Q:
 v=ptr(S,r['literal_context_ref']['json_pointer']);before=r['query'];changes=[]
 if r['literal_facet_question']is None:
  field=next((k for k in ['explicit_prospective_request','literal_registered_completion_test','current_remaining_operand']if v.get(k)is not None),None)
  assert field
  candidate=need(v[field]);assert candidate
  r['literal_facet_question']=candidate
  r['question_display_kind']='registered-receiver-completion-request; original-parent-question-and-full-facet-context-retained'
  r['original_question_ref']=dict(manifest=spref,json_pointer=r['literal_context_ref']['json_pointer']+'/'+field,full_record_preserved=True,selection='Original registered value; if JSON encoded, decode and select exact_primary_remaining_operand as specified in repair script.',selected_value_sha256=hashlib.sha256(canonical(candidate)).hexdigest())
  changes.append('null question replaced with explicitly labeled registered completion request')
 else:r['question_display_kind']='original-question-or-registered-request-with-pinned-context'
 if r['literal_completion_test']is None:
  r['literal_completion_test']=r['exact_missing_input'];r['literal_completion_test_ref']=r['current_residual_ref'];r['completion_display_kind']='current-root-adjudicated-receiver-completion-operand; full-original-completion-context-retained';changes.append('null completion display replaced with exact current registered receiver operand')
 else:r['completion_display_kind']='registered completion test or original question with full context'
 if r['original_question_ref']is None:
  field=next((k for k,z in v.items()if isinstance(z,str) and z==r['literal_facet_question']),None)
  r['original_question_ref']=dict(manifest=spref,json_pointer=r['literal_context_ref']['json_pointer']+('/'+field if field else''),full_record_preserved=True,reference_kind='exact registered displayed question/request'if field else'full original registered facet interpretation and receiver guards; inherited displayed wording retained separately')
  changes.append('missing direct question pointer supplied by exact registered field or full original question/guard context')
 assert r['literal_facet_question'] is not None and r['literal_facet_question']!=r['facet_id'] and r['literal_completion_test']is not None and r['original_question_ref']
 if any('null question'in z for z in changes):
  q=r['literal_facet_question'];n=r['exact_missing_input'];qt=q if isinstance(q,str) else canonical(q).decode();nt=n if isinstance(n,str)else canonical(n).decode();query=r['facet_id']+' '+r['commitment_id']+' '+qt+(' '+nt if canonical(q)!=canonical(n) else'');assert len(query)<=4096
  r['query']=query;r['full_query_sha256']=hashlib.sha256(query.encode()).hexdigest();r['query_was_truncated']=False
 if changes:repairs.append(dict(binding_index=r['binding_index'],changes=changes,query_changed=before!=r['query']))
save('literal-producer-questions-v4.json.gz',dict(schema='Theory388ContinuityLiteralProducerQuestions-v4',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),rows=Q,automatic_promotions=0,root_adjudicated=False),True)
save('nullable-question-repair-v4.json',dict(schema='Theory388NullableQuestionRepair-v4',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),prior_input=pin(oldp),source_scope=spref,repairs=repairs,counts=dict(rows_with_reference_or_nullable_repairs=len(repairs),registered_completion_request_fallbacks=sum(r['question_display_kind'].startswith('registered-receiver')for r in Q),current_completion_operand_fallbacks=sum(r['completion_display_kind'].startswith('current-root')for r in Q),changed_queries=sum(r['query_changed']for r in repairs),nonnull_question_displays=sum(r['literal_facet_question']is not None for r in Q),nonnull_question_or_full_context_refs=sum(r['original_question_ref']is not None for r in Q)),historical_v1_v2_summaries_unresolved_zero_superseded=True,automatic_promotions=0))
print('REPAIRED',len(repairs),'rows;',sum(r['query_changed']for r in repairs),'queries changed')
