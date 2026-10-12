"""Freeze literal question -> proposed comparison -> probe before new retrieval."""
from common_v1 import *
import copy,collections,subprocess
oldq='campaign-code/theory388/continuity-review/literal-producer-questions-v4.json.gz'
oldc='campaign-code/theory388/root/complete-receiver-coverage-v1.json'
assignment='campaign-code/theory389/continuity-prep/complete-assignment-v1.json'
pool='campaign-code/theory389/root/candidate-catalogue-v2.json'
registry='campaign-code/theory389/review-runtime/proposed-registry-v1.json'
reviews=[
'campaign-code/theory389/review-integral/manifest-v1.json',
'campaign-code/theory389/review-geometry/manifest-v2.json',
'campaign-code/theory389/review-analytic-scale/seal-v1.json',
'campaign-code/theory389/review-cm11/manifest-v1.json']
Q=read(oldq)['rows'];C=read(oldc)['rows'];A=read(assignment)
owners={i:lane for lane in ['integral-history','geometry','analytic'] for i in read(A['assignments'][lane]['path'])['binding_row_indices']}
rows=[]
for i,(q,c) in enumerate(zip(Q,C)):
    assert q['binding_index']==i and (q['commitment_id'],q['facet_id'])==(c['commitment_id'],c['facet_id'])
    assert q['all_historical_context_indices']==c['all_context_indices']
    n=copy.deepcopy(q)
    n['inherited_literal_question_record']=ptr(oldq,'/rows/'+str(i))
    n['inherited_complete_coverage_record']=ptr(oldc,'/rows/'+str(i))
    n['historical_question_query']=q['query']
    n['incoming_current_residual']=c['current_residual']
    n['incoming_current_residual_ref']=ptr(oldc,'/rows/'+str(i)+'/current_residual')
    n['current_campaign_owner']=owners[i]
    n['inherited_lane_preserved']=q['lane']
    n['prior_scoped_inputs']=c['current_completed_clause_inputs']
    n['prior_scoped_residuals']=c['current_precise_scoped_residuals']
    # No reference path or source title is treated as a mathematical query operand.
    guards=q['guards'].get('active',[]) if isinstance(q['guards'],dict) else q['guards']
    operands=dict(original_parent_question=q['original_parent_question'],literal_question=q['literal_facet_question'],literal_completion_test=q['literal_completion_test'],current_missing_input=c['current_residual'],active_guards=guards)
    n['new_prospective_query_operands']=operands
    n['query']=canonical(operands).decode()
    n['full_query_sha256']=hashlib.sha256(n['query'].encode()).hexdigest()
    n['proposal']='Investigate whether any newly reviewed scoped construction or changed service supplies this registered producer input under the literal receiver guards. Preserve partial sub-inputs and distinguish adjacent carriers from actual receiver maps.'
    n['probe_plan']=dict(candidate_pool=pin(pool),candidate_count=74,proposed_service_registry=pin(registry),service_count=165,ranking='whole-token weighted intersection only; no substring Tor/factor matching, no authority from score',budget='all74 candidate contracts and all165 service contracts per literal question; display at most3 per collection; retain complete order digest',typed_guard_review='Compare exact parent incidence and receiver/domain/coefficient/variance/state/core/geometric producer conditions; parent incidence is a watch trigger only. A new same-parent scoped construction remains partial unless it answers the original literal completion test.',source_context_is_not_execution=True,metadata_absence_is_not_mathematical_no_path=True,closure_policy='Root alone may adopt a literal whole-binding completion after comparing the original question and completion test; this pass proposes none automatically.')
    n['original_full_record_preserved']=True
    rows.append(n)
assert len(rows)==2290 and len(owners)==2290
assert collections.Counter(owners.values())=={'integral-history':750,'analytic':950,'geometry':590}
qpin=save('literal-producer-questions-v1.json.gz',dict(schema='Theory389ContinuityLiteralProducerQuestions-v1',utc=utc(),rows=rows,original_question_display_fallbacks=74,completion_operand_fallbacks=54,original_wording_claimed_recovered_for_fallbacks=False,root_adjudicated=False,automatic_promotions=0))
inputs=[pin(x)for x in [oldq,oldc,assignment,pool,registry,*reviews]]
save('question-freeze-v1.json',dict(schema='Theory389ContinuityProspectiveFreeze-v1',utc=utc(),baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),question_file=qpin,input_pins=inputs,query_count=2290,counts=A['counts'],proposed_not_published_candidate_pool=True,proposed_not_published_registry=True,completed_input_replay=False,automatic_promotions=0,search_has_run=False,script=pin(P/'freeze_questions_v1.py')))
print('FROZEN 2290 literal questions before new candidate/service retrieval')
