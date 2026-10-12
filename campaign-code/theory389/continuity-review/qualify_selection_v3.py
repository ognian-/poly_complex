"""Detached final wording qualification; the earlier query chronology stays literal."""
from common_v1 import *
import copy,collections
B='campaign-code/theory389/'
p1=B+'root/selected-records-input-v1.json';p2=B+'root/selected-records-input-v2.json'
A=read(p1)['records'];C=read(p2)['records'];byid={c['id']:(i,c)for i,c in enumerate(C)}
assert len(A)==len(C)==74
fixed=['id','parents','existing_bindings','consumes_record_ids','source_action_results','test_ordinals','full_parent_closed','original_completion_tests_pending']
for a,c in zip(A,C):
    for k in fixed:assert a[k]==c[k],(a['id'],k)
changes=[dict(record_id=a['id'],changed_fields=[k for k in set(a)|set(c)if a.get(k)!=c.get(k)],old_record=ptr(p1,'/records/'+str(i)),qualified_record=ptr(p2,'/records/'+str(i)))for i,(a,c)in enumerate(zip(A,C))if a!=c]
qual=save('postquery-root-qualification-v1.json',dict(schema='Theory389PostqueryRootQualification-v1',utc=utc(),queried_pool=pin(p1),qualified_current_pool=pin(p2),prospective_freeze=pin(P/'question-freeze-v2.json'),actual_query=pin(P/'producer-probe-results-v2.json.gz'),qualified_root_residuals=pin(B+'root/root-residual-decisions-v2.json'),qualified_root_handoff=pin(B+'root/residual-handoff-v2.json'),qualified_root_admission=pin(B+'root/scoped-math-admission-v2.json'),changed_records=changes,unchanged_fields=fixed,guard_comparison='Restored accepted formulas and flattened nonempty guards; explicit mathematical corrections preserve source11 retraction versus pi1, already supplied Heisenberg orientation and admitted partial Euler component. Remaining old receiver obligations are retained in full.',chronology='All2290 questions were queried against root selection-v1. Selection-v2 arrived afterward. No claim that the v1 query used v2 text is made; exact bindings, parents, source roles and completion boundaries are unchanged. This detached qualification updates the final receiver guard/handoff interpretation without replaying the same mathematical experiments.',new_queries_claimed=0,new_experiments_claimed=0,automatic_promotions=0))
d=read(P/'reviewed-donor-guard-decisions-v2.json')
for r in d['records']:
    j,c=byid[r['id']]
    r['root_selected_record']=ptr(p2,'/records/'+str(j));r['root_selected_statement']=c['statement'];r['root_selected_guards']=c['guards'];r['root_selected_remaining_operand']=c['remaining_operand']
d.update(schema='Theory389ReviewedDonorGuardDecisions-v3',previous_root_selection_review=pin(P/'reviewed-donor-guard-decisions-v2.json'),postquery_qualification=qual)
dp=save('reviewed-donor-guard-decisions-v3.json',d)
doc=read(P/'complete-binding-supplement-v2.json.gz')
for r in doc['rows']:
    r['postquery_root_qualification']=qual
    for z in r['root_declared_changed_binding_context']:
        j,c=byid[z['record_id']]
        z['selected_record']=ptr(p2,'/records/'+str(j));z['exact_existing_binding']['manifest']=pin(p2)
        z['actual_scoped_statement']=c['statement'];z['scoped_guards']=c['guards'];z['precise_scoped_residual']=c['remaining_operand']
    r['current_precise_scoped_residuals']=[dict(record_id=z['record_id'],remaining_operand=z['precise_scoped_residual'])for z in r['root_declared_changed_binding_context']]
    for z in r['advisory_changed_binding_context']:
        z['reviewed_donor_guard_decision']['manifest']=dp;z['donor_residual']=byid[z['candidate_id']][1]['remaining_operand']
doc.update(schema='Theory389CompleteBindingProspectiveSupplement-v3',previous_root_selection_supplement=pin(P/'complete-binding-supplement-v2.json.gz'),current_root_selection=pin(p2),postquery_root_qualification=qual)
bp=save('complete-binding-supplement-v3.json.gz',doc)
src=read(P/'source-action-supplement-v2.json')
for z in src['source_actions']:
    for a in z['root_scoped_applications']:a['source_result']['manifest']=pin(p2)
for z in src['supplemental_source_associations']:z['source_result']['manifest']=pin(p2)
src.update(schema='Theory389ContinuitySourceActionSupplement-v3',previous_root_selection_supplement=pin(P/'source-action-supplement-v2.json'),root_selected=pin(p2),postquery_root_qualification=qual)
sp=save('source-action-supplement-v3.json',src)
pres=read(P/'successor-preservation-v2.json')
for r in pres['parent_assignments']:r['precise_residuals']['manifest']=bp
pres.update(schema='Theory389CompleteSuccessorPreservationRecommendation-v3',binding_supplement=bp,source_action_supplement=sp,current_root_selection=pin(p2),postquery_root_qualification=qual,previous_root_selection_preservation=pin(P/'successor-preservation-v2.json'))
ps=save('successor-preservation-v3.json',pres)
summary=read(P/'summary-v2.json')
summary.update(schema='Theory389ContinuityReviewSummary-v3',previous_root_selection_summary=pin(P/'summary-v2.json'),root_scoped_mathematical_selection=pin(p2),postquery_root_qualification=qual)
summary['files'].update(binding_supplement=bp,source_actions=sp,successor_preservation=ps,reviewed_donor_guard_decisions=dp)
save('summary-v3.json',summary)
print('Qualified final74 selection-v2; retained original query chronology,348 root-scoped bindings, all2290 original pending')
