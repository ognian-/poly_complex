"""Append a fresh post-adjudication probe and exact root association handoff."""
from common_v1 import *
import copy,collections
B='campaign-code/theory389/'
sel=B+'root/selected-records-input-v1.json';S=read(sel)['records']
oldbp=B+'continuity-review/complete-binding-supplement-v1.json.gz'
pp=B+'continuity-review/producer-probe-results-v2.json.gz'
P2=read(pp)['rows'];old=read(oldbp);rows=copy.deepcopy(old['rows'])
root_by_id={r['id']:r for r in S}
allpairs={(r['commitment_id'],r['facet_id'])for r in rows}
root_bindings=collections.defaultdict(list)
for j,s in enumerate(S):
    assert s['root_adjudicated'] and not s['full_parent_closed']
    for k,b in enumerate(s['existing_bindings']):
        pair=(b['commitment_id'],b['facet_id']);assert pair in allpairs
        root_bindings[pair].append(dict(record_id=s['id'],selected_record=ptr(sel,'/records/'+str(j)),exact_existing_binding=ptr(sel,'/records/'+str(j)+'/existing_bindings/'+str(k)),actual_scoped_statement=s['statement'],scoped_guards=s['guards'],precise_scoped_residual=s['remaining_operand'],original_question_completed=False,counts_as_new_independent_experiment=False))
donorpath=B+'continuity-review/reviewed-donor-guard-decisions-v1.json'
donor=read(donorpath)
for r in donor['records']:
    s=root_by_id[r['id']];j=next(j for j,x in enumerate(S)if x['id']==r['id'])
    r.update(root_selected_record=ptr(sel,'/records/'+str(j)),root_selected_statement=s['statement'],root_selected_guards=s['guards'],root_selected_remaining_operand=s['remaining_operand'],root_scoped_mathematics_adopted=True,whole_binding_coverage_adoption_pending=True)
donor.update(schema='Theory389ReviewedDonorGuardDecisions-v2',previous_advisory=pin(donorpath),authority='Independent donor reviews plus exact root-selected scoped mathematics. This continuity application remains advisory; no public-atlas publication inferred.')
dp=save('reviewed-donor-guard-decisions-v2.json',donor)
for i,(r,p) in enumerate(zip(rows,P2)):
    assert p['binding_index']==r['binding_index']==i and p['question_sha256']==r['full_query_sha256']
    r['initial_advisory_probe']=r['prospective_bounded_probe']
    r['prospective_bounded_probe']=dict(manifest=pin(pp),json_pointer='/rows/'+str(i),query_sha256=p['question_sha256'],query_ran=True,display_limit=3,public_contract_bound=165,changed_scoped_record_bound=74,written_library_bound=74,bound_kind='root-selected qualified scoped records; proposed service registry',full_candidate_order_hashed=True,root_qualification_change_reprobe=True)
    r['root_declared_changed_binding_context']=root_bindings[(r['commitment_id'],r['facet_id'])]
    r['root_selected_binding_ids']=[z['record_id']for z in r['root_declared_changed_binding_context']]
    r['inherited_predecessor_only_leads']=[x for x in r['direct_successor_scoped_inputs']if x not in r['root_selected_binding_ids']]
    r['root_selection_is_not_publication']=True
    r['current_precise_scoped_residuals']=[dict(record_id=z['record_id'],remaining_operand=z['precise_scoped_residual'])for z in r['root_declared_changed_binding_context']]
    r['receiver_local_argument']['new_probe_actual_result']='After root qualification changed all74 statement/guard collections, the exact2290 literal questions were frozen again and rerun against the root-selected pool and165 proposed service contracts. Exact root existing-binding declarations are attached separately from all advisory parent/lexical leads.'
    for z in r['advisory_changed_binding_context']:
        z['reviewed_donor_guard_decision']['manifest']=dp
        z['donor_residual']=root_by_id[z['candidate_id']]['remaining_operand']
        z['root_declared_on_this_binding']=z['candidate_id']in r['root_selected_binding_ids']
        if z['association']=='direct-successor-of-prior-root-scoped-input' and not z['root_declared_on_this_binding']:
            z['decision']='Predecessor-consumption lead only; current root has not declared this candidate on the exact binding.'
    # The new top-three candidate set has changed under root qualifications.
    prior_decisions={z['candidate_id']for z in r['advisory_changed_binding_context']}
    for hit in p['candidate_probe']['displayed_candidates']:
        cid=hit['id']
        if cid in prior_decisions:continue
        j=next(j for j,x in enumerate(donor['records'])if x['id']==cid)
        r['advisory_changed_binding_context'].append(dict(candidate_id=cid,association='post-root-qualification-retrieval-proposal',reviewed_donor_guard_decision=dict(manifest=dp,json_pointer='/records/'+str(j)),receiver_completion_operand=r['exact_missing_input'],donor_residual=root_by_id[cid]['remaining_operand'],decision='Retain guarded proposal; root-scoped theorem is not an additional receiver transport',root_declared_on_this_binding=cid in r['root_selected_binding_ids'],original_receiver_guard_executed=False,original_binding_closed=False))
old.update(schema='Theory389CompleteBindingProspectiveSupplement-v2',rows=rows,previous_advisory_supplement=pin(oldbp),current_root_selection=pin(sel),current_postqualification_freeze=pin(P/'question-freeze-v2.json'),current_postqualification_probe=pin(pp),root_adjudicated=False,authority='Complete advisory literal receiver audit after root-selected scoped mathematics; root alone adopts coverage and any whole closure')
bp=save('complete-binding-supplement-v2.json.gz',old)

src=read(P/'source-action-supplement-v1.json')
integral_reviews=read(B+'review-integral/per-record-review-v1.json')['records']
integral_primary={z['ordinal']:z for z in read(B+'integral-history/literal-source-coverage-v1.json')['rows']}
sa=collections.defaultdict(list);supplemental=[]
for j,s in enumerate(S):
    for k,z in enumerate(s['source_action_results']):
        if 'source_action_ordinal' not in z:
            supplemental.append(dict(record_id=s['id'],association=z,source_result=ptr(sel,'/records/'+str(j)+'/source_action_results/'+str(k))))
            continue
        n=z['source_action_ordinal'];assert z['record_local_map_claimed']is False
        assert z['literal_source_action_closed']is False
        sa[n].append(dict(record_id=s['id'],full_root_association=z,source_result=ptr(sel,'/records/'+str(j)+'/source_action_results/'+str(k)),source_association_class=z['source_association_class'],source_context_only=z['source_association_class']=='campaign-context-only',receiver_local_source_mechanism_execution=z['receiver_local_source_mechanism_execution'],actual_changed_application=z['actual_changed_application'],record_local_map_claimed=False,literal_source_action_closed=False))
assert set(sa)==set(range(46))
for z in src['source_actions']:
    n=z['source_action_ordinal'];z['root_scoped_applications']=sa[n]
    z['root_source_classifications']=sorted({a['source_association_class']for a in sa[n]})
    z['root_admission_of_current_application']=True
    z['current_source_association_class_pre_root']=z['current_source_association_class']
    z['current_source_association_class']=z['root_source_classifications'][0] if len(z['root_source_classifications'])==1 else z['root_source_classifications']
    z['root_classification_scope']='Admitted at the pinned original source-action level only. Association to a selected record supplies no extra record-local map or effort credit.'
    z['reviewed_candidate_inputs']=list(dict.fromkeys(z['reviewed_candidate_inputs']+[a['record_id']for a in sa[n]]))
    if n in integral_primary:
        z['independent_integral_record_context']=[r['id']for r in integral_reviews if n in r['old_source_inventory_ordinals']]
        z['actual_current_source_pass']=integral_primary[n]['current_pass']
        z['actual_current_source_pass_ref']=ptr(B+'integral-history/literal-source-coverage-v1.json','/rows/'+str(next(i for i,r in enumerate(read(B+'integral-history/literal-source-coverage-v1.json')['rows'])if r['ordinal']==n)))
        z['source_ordinal23_caveat']='No trajectory implementation or learned-policy credit arises from a generic exact cycle checker.' if n==23 else None
src.update(schema='Theory389ContinuitySourceActionSupplement-v2',previous_advisory_supplement=pin(P/'source-action-supplement-v1.json'),root_admission_of_associations=True,root_coverage_adjudication_required=True,root_selected=pin(sel),record_local_map_claims=0,supplemental_source_associations=supplemental,supplemental_associations_do_not_replace_original46=True)
sp=save('source-action-supplement-v2.json',src)
pres=read(P/'successor-preservation-v1.json')
for p in pres['parent_assignments']:
    p['root_selected_changed_binding_count']=sum(bool(rows[i]['root_declared_changed_binding_context'])for i in p['binding_indices'])
    p['precise_residuals']['manifest']=bp
pres.update(schema='Theory389CompleteSuccessorPreservationRecommendation-v2',binding_supplement=bp,source_action_supplement=sp,current_root_selection=pin(sel),previous_preservation=pin(P/'successor-preservation-v1.json'))
ps=save('successor-preservation-v2.json',pres)
summary=read(P/'summary-v1.json')
summary['counts'].update(root_selected_binding_associations=sum(len(x)for x in root_bindings.values()),root_selected_binding_count=sum(bool(x)for x in root_bindings.values()),postqualification_literal_queries=2290,total_literal_queries_this_review=4580,source_associations=sum(len(x)for x in sa.values()),predecessor_only_bindings_without_current_root_declaration=sum(bool(r['direct_successor_scoped_inputs'])and not r['root_declared_changed_binding_context']for r in rows))
summary.update(schema='Theory389ContinuityReviewSummary-v2',previous_advisory_summary=pin(P/'summary-v1.json'),utc=utc(),root_scoped_mathematical_selection=pin(sel),root_coverage_adjudicated=False,result='Complete literal postqualification prospective audit and exact root-declared scoped associations; all2290 original bindings remain pending',source_association_class_counts=dict(collections.Counter(a['source_association_class']for x in sa.values()for a in x)))
summary['files'].update(binding_supplement=bp,source_actions=sp,successor_preservation=ps,reviewed_donor_guard_decisions=dp,probe_results=pin(pp),prospective_freeze=pin(P/'question-freeze-v2.json'))
save('summary-v2.json',summary)
save('operational-boundaries-v1.json',dict(schema='Theory389ContinuityOperationalBoundaries-v1',native_admission=pin(B+'root/native-composition-admission-v1.json'),public_native_validation=pin(B+'root/native-probes/public-validation-v1.json'),new_native_rules=3,new_native_interfaces=1,legacy_Source_native_rules=427,current_union_native_rules=430,legacy_Source_native_interfaces=439,current_union_native_interfaces=440,native_receiver='Raw EulerRequest388 to SharedEulerFactors388 to BetaInterval388 to DirichletInterval388 under fixed implementation pins, exact domain/schema/positivity and checker budget guards; no intermediate forgery or cross-component cast.',boundary='These exact runtime constructors are new scoped operands. They do not infer physical source-law/itinerary, global state/core/force maps, or completion of broad Gamma normalization clients.94 completed inputs remain inputs; registry metadata is not a mathematical no-path.',proposed_checked_service_contracts=165,new_checked_service_contracts=10,checked_service_registry=pin(B+'review-runtime/proposed-registry-v1.json'),public_atlas_publication_inferred=False,automatic_promotions=0))
print(json.dumps(summary['counts'],indent=2))
