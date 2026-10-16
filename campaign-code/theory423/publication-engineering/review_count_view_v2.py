# Explicit Theory423 zero-discharge recommendation compatibility.
# The sealed review remains exact input; only the declared checker view changes.
"""Derive omitted display counts from the exact independently reviewed partition.

Read-only: no root count is consumed, no independent review or proof is changed.
The original exact_partition checker still verifies both derived counts against
its independently loaded lifecycle and explicit root local completion.
"""
D='campaign-code/theory423/'
import re
def need(ok,message):
    if not ok:raise ValueError(message)
def pairs(rows,label,records=False):
    need(type(rows)is list,label+' must be a list')
    values=[]
    for row in rows:
        if records:
            need(type(row)is dict,label+' record must be an object');value=(row['commitment_id'],row['facet_id'])
        else:
            need(type(row)in(list,tuple)and len(row)==2,label+' pair must have two entries');value=tuple(row)
        need(all(type(v)is str and v for v in value),label+' pair entries must be nonempty strings');values.append(value)
    need(len(values)==len(set(values)),label+' contains duplicate pairs');return set(values)
def review_count_view(review,review_ref,opening_ref,selected_ref,read,pin):
    for ref,label in [(review_ref,'review'),(opening_ref,'opening'),(selected_ref,'selected')]:
        need(type(ref)is dict and set(ref)=={'path','bytes','sha256'},'Exact '+label+' pin required')
        need(type(ref['bytes'])is int and ref['bytes']>=0 and type(ref['sha256'])is str,'Invalid '+label+' pin types')
        need(pin(ref['path'])==ref,'Changed '+label+' pin')
    need(re.fullmatch(re.escape(D)+r'review-(?:continuity|continuity-independent|publication)/[a-z0-9-]+-v[1-9][0-9]*\.json',review_ref['path'])is not None and review==read(review_ref['path']),'Exact independent review role/bytes required')
    need(review['schema']=='Theory423IndependentExactBindingReview-v1' and review['status']=='PASS-ADVISORY','Independent review schema/status differs')
    need(type(review['automatic_promotions'])is int and review['automatic_promotions']==0,'Independent review promotion boundary')
    need(review['opening_operative_view']==opening_ref and review['selected_records']==selected_ref,'Review opening/selected pins differ')
    retained_subclauses = review['recommendation']=='RETAIN-ALL-COMPOUND-BINDINGS-WITH-COMPLETED-SUBCLAUSE-INPUTS'
    if retained_subclauses:
        need(type(review.get('new_whole_binding_closures'))is int and review['new_whole_binding_closures']==0,'Subclause recommendation cannot admit a whole binding')
        need(review.get('accepted_bindings')==[] and review.get('bindings')==[] and review.get('record_ids')==[],'Subclause recommendation must have empty exact closure identities')
        need(review.get('new_producers',[])==[],'Subclause recommendation cannot hide whole-binding producers')
    need(review['recommendation']in ('ACCEPT-EXACT-LITERAL-BINDINGS','PRESERVE-EXACT-COMPLETED-PREFIX') or retained_subclauses,'Independent exact completion recommendation missing')
    need(review['independent_of_primary']is True,'Independent exact completion authority missing')
    need(type(review['broad_parent_closures'])is int and review['broad_parent_closures']==0,'Broad parent closure forbidden')
    for key in ('completed_prefix_exactly_preserved','do_not_rewrite_historical_record_or_contexts','preserve_completed_binding_as_input_and_reopen_after_dependency_change'):
        need(review[key]is True,'Independent preservation boundary missing: '+key)
    opening=read(opening_ref['path'])
    need(opening['schema']=='OperativeBindingView-v1' and type(opening['automatic_promotions'])is int and opening['automatic_promotions']==0,'Opening view schema/authority differs')
    need(opening['historical_contexts_preserved']is True and opening['scoped_results_are_inputs']is True,'Opening history/input boundary differs')
    old=pairs(opening['completed_local_pairs'],'Previously completed')
    pending=pairs(opening['operative_pairs'],'Opening pending')
    historical=pairs(opening['all_historical_pairs'],'Historical')
    need(not old&pending and old|pending==historical,'Opening completed/pending partition differs')
    accepted=pairs(review.get('accepted_bindings',review.get('bindings')),'Independently accepted',True)
    need(type(review['new_whole_binding_closures'])is int and review['new_whole_binding_closures']==len(accepted),'Independent accepted count differs')
    need(accepted<=pending and not old&accepted,'New review overlaps completed or leaves pending partition')
    need(all(row['full_literal_predicate_proved']is True and row['full_parent_closed']is False for row in review.get('accepted_bindings',review.get('bindings',[]))),'Literal/broad authority boundary differs')
    counts=dict(old_completed_inputs=len(old),total_completed_inputs=len(old|accepted))
    for key,value in counts.items():
        if key in review:need(type(review[key])is int and review[key]==value,'Existing review display disagrees: '+key)
    result=dict(review);result.update(counts)
    need(all(result[key]==value for key,value in review.items()),'Independent review field changed')
    projection=dict(schema='Theory423IndependentReviewDerivedCounts-v1',automatic_promotions=0,original_review=review_ref,opening_operative_view=opening_ref,selected_records=selected_ref,**counts,new_completed_bindings=len(accepted),derivation='Cardinality of the exact pinned independently reviewed opening completed set, then its disjoint union with the exact accepted set. No root count copied.',original_review_fields_unchanged=True,mathematical_authority_expansion=False)
    if retained_subclauses:
        need(not accepted and counts['old_completed_inputs']==counts['total_completed_inputs'],'Subclause projection changed the exact completed set')
        need(type(review.get('pending_bindings'))is int and review['pending_bindings']==len(pending),'Subclause review pending count differs from exact opening set')
        result.update(recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',new_producers=[])
        projection.update(schema='Theory423IndependentReviewDerivedCounts-v2',
            original_review_fields_unchanged=False,original_review_bytes_unchanged=True,
            metadata_projection={'recommendation':{'original':review['recommendation'],'projected':result['recommendation']},'new_producers':{'originally_present':'new_producers'in review,'projected':[]}},
            mathematical_claims_and_exact_binding_partition_unchanged=True,
            projection_reason='The zero-whole-binding review retains every compound predicate and completed prefix. new_producers in the inherited zero-discharge checker means producers for newly closed whole bindings; it does not count new scoped subclauses.')
    return result,projection
