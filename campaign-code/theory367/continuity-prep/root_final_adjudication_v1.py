"""Final root integration requires actual completed watches and closed owners."""
import copy
import json
import sys
from pathlib import Path
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'recurrent'))
from common_v1 import ROOT,canonical,digest,pin,read,pointer,walk

WATCH='campaign-code/theory367/postchange/continuation-v1/receipt.json'
POLICY='campaign-code/theory367/recurrent/actual-current-pool-comparison-v1.json'
OPERATOR='campaign-code/theory367/runtime-prep/operator-v1/execution-refinement-receipt-v1.json'
OWNER='campaign-code/theory367/review/runtime-fresh/owner-seal-v1/receipt.json'
MANUAL='campaign-code/theory367/postchange/manual-recipes-v1/receipt.json'
MANUAL_NATIVE='campaign-code/theory367/runtime-prep/operator-v1/native-manual-recipe-equivalence-v1.json'
FINAL='theory367-commitment-adjudication-v2.json'
REFINEMENT='theory367-cross-author-pin-and-reference-refinement-v1.json'
DISCOVERIES='theory367-discovery-candidates-v1.json'
ROOT_PACKET='campaign-code/theory367/continuity-prep/root-receiver-applications-v2.json'
ADDITIONS='campaign-code/theory367/continuity-prep/root-successor-additions-v1.json'

def save(path,data):
    with (ROOT/path).open('xb')as f:f.write(canonical(data)+b'\n')
    return pin(path)

def resolve(ref):
    p=ref['manifest']['path']if'manifest'in ref else read('campaign-code/theory367/scope-design/assignment-view-v1.json')['scopes'][ref['scope_key']]['path']
    result=pointer(read(p),ref['json_pointer']);assert digest(result)==ref['canonical_sha256']
    return result

def current_application(application):
    result=copy.deepcopy(application)
    if result.get('parent')=='search-prospective-cross-lineage' and result.get('facet_id')=='t362-prospective-query-operand-intent-feedback':
        result['guard_rejection_or_residual']='Actual current ranking completed. Display diversity is measured only; four literal queries still crowd residual history. Six manually reviewed historical actions remain guarded and held-out usefulness/training ESS is0.'
        result['evidence']=result.get('evidence',[])+[pin(POLICY),pin('campaign-code/theory367/continuity-prep/root-current-ranking-reading-v1.json')]
    return result

def labelled_source_action_rows():
    return read('campaign-code/theory367/continuity-prep/root-current-ranking-reading-v1.json')['manual_rows']

def execute():
    watch=read(WATCH);policy=read(POLICY);operator=read(OPERATOR);owner=read(OWNER);manual=read(MANUAL)
    assert all(x['status']=='PASS'for x in [watch,owner,manual])
    assert watch['actual_instance_closed']is True and watch['captured_branches']==277 and watch['uncaptured_branches']==0
    assert not watch['pending_request_ids']and not watch['unexpected_error_branches']
    assert operator['all42original_control_behaviors_actually_ran']is True
    assert operator['actual_CLI_distinct_new_interfaces_demonstrated']==4
    assert operator['actual_native_positive_cases']==14 and operator['actual_native_hostile_cases']==24
    direct=read(operator['sealed_native_engine_receipt']['path'])
    cli=read(operator['actual_CLI_receipt']['path'])
    assert direct['all_expected_controls_passed']is True and len(direct['cases'])==38 and direct['owner_failed']is False
    assert cli['all_expected_controls_passed']is True
    assert policy['metrics']['queries']==277
    assert manual['all_cli_processes_closed']is True
    watches={r['identity']:r for r in watch['requests']if r['kind']=='parent'};assert len(watches)==63
    for w in watches.values():
        assert w['native_checker_calls']==0
        actual=read(w['raw']['path'])['actual_query']
        assert actual['current_root_adjudication']=='theory367-commitment-adjudication-v1.json'
    proofs=read('theory367-commitment-adjudication-v1.json')
    facets=read('campaign-code/theory367/continuity-prep/root-selected-successor-facets-v6.json')['facets']
    for f in facets:
        f.update(adjudicated_by='root',status=f.get('status','partial'),root_adjudication=FINAL,
            remaining_operands=[f['remaining_operand']],tests=[f['question']],native_producer_inferred=False,
            semantic_executable=False,watch_inputs=['theory367-publication.json','theory367-source-context-manifest-v1.json'],
            watch_lines=['atlas','compiler','poly','object-per-dimension','Gamma','RDIC','Work2','fold','EML'])
        if f['facet_id'].startswith('t367-native-'):
            f['operational_evidence']=pin(OPERATOR)
            f['local_result']='Actual CLI/live execution demonstrated the supplied finite interface; complete direct cases and hostile controls are separately pinned.'
    save(DISCOVERIES,dict(schema='Theory367RootDiscoveryFrontier-v1',adjudicated_by='root',automatic_promotions=0,
        facets=facets,full_parent_closures=0,native_interface_count=4,
        authority_boundary='Written mathematical admissions, exact computational reconstruction, supplied finite execution and pending successor questions remain distinct.',
        original_pending_parents=63,manual_current_actions=labelled_source_action_rows(),
        atlas_binding=dict(published=pin('theory367-publication.json'),
            search_question_node='t367-question-search-prospective-cross-lineage',
            diagnosis='The new residual-display diagnosis is a pending typed frontier attachment to the existing search parent. It is not an activated new display policy or a native construction.')))
    overlay=read('campaign-code/theory367/continuity-prep/reference-refinement-with-root-shadow-prep-v2.json')
    overlay.update(adjudicated_by='root',authority='Root exact canonical correction and fresh final-proof receiver reconstruction with actual later CURRENT367 watches. Old draft citations remain unverified.',
        original_failure_retained=pin('campaign-code/theory367/continuity-prep/coverage-root-preliminary-v1.json'),
        current_watch_receipt=pin(WATCH),unavailable_draft_citations_verified=False)
    for e in overlay['entries']:
        e['root_current_watch_ref']=watches[e['bound_parent']]['raw']
        e['status']='root-qualified-current-application; old-reference-not-retroactively-verified'
    save(REFINEMENT,overlay)
    final=copy.deepcopy(proofs)
    final.update(schema='Theory367FinalCommitmentAdjudication-v2',append_only_predecessor=pin('theory367-commitment-adjudication-v1.json'),
        actual_current_watch_receipt=pin(WATCH),postchange_queries_pending=False,full_parent_closures=0,
        reference_qualification=pin(REFINEMENT),current_ranking_evaluation=pin(POLICY),
        actual_operator_receipts=[pin(OPERATOR),pin(OWNER),pin(MANUAL),pin(MANUAL_NATIVE),
            pin('campaign-code/theory367/runtime-prep/operator-v1/final-evidence-bundle-v1.json'),
            pin('campaign-code/theory367/continuity-prep/manual-semantics-audit-v1.json'),
            pin('campaign-code/theory367/continuity-prep/final-independent-review-v1/operator-output-review-v1.json')],
        accepted_discovery_frontier=pin(DISCOVERIES),unavailable_draft_citations_verified=False,
        broader_parent_scope='All63 original questions/tests/actions remain pending beyond their proved scoped results. Completed local debt is input; remaining operational/geometric questions are explicit.')
    parents=[]
    for index,row in enumerate(final['rows']):
        cid=row['commitment_id'];past=resolve(row['actual_new_parent_pass'])
        applications=[current_application(resolve(x['root_reviewed_application']))for x in row['receiver_facet_applications']]
        result=next((past[k]for k in ['substantive_new_pass','new_parent_result','new_substantive_application']if past.get(k)),None)
        if not result:result=' '.join(dict.fromkeys(a['receiver_specific_application']for a in applications))
        assert result
        local=[f for f in facets if cid in f['parents']]
        missing=next((past[k]for k in ['registered_missing_producer','precise_operand']if past.get(k)),row['remaining_full_question'])
        next_action=' '.join(f['remaining_operand']for f in local)if local else str(missing)
        source_actions=[x for x in labelled_source_action_rows()if x['parent']==cid]
        next_action+=' '+' '.join('Use '+x['source_record']['id']+': '+x['next_action']for x in source_actions) if source_actions else ''
        row.update(receiver_local_adjudication=result,next_action=next_action,full_parent_closed=False,
            actual_current_parent_watch=watches[cid]['raw'],current_watch_record=WATCH,
            current_watch_requirement='Completed actual CURRENT367 full portfolio, zero native calls; later feedback is not first-origin evidence.',
            current_remaining_operand_from_theory367=[a.get('guard_rejection_or_residual',a.get('new_remaining_operand_delta',a.get('exact_missing_producers')))for a in applications],
            attached_new_facet_refs=[dict(manifest=pin(DISCOVERIES),json_pointer='/facets/'+str(facets.index(f)),canonical_sha256=digest(f),full_record_preserved=True)for f in local],
            accepted_current_search_actions=[x for x in labelled_source_action_rows()if x['parent']==cid])
        parents.append(dict(commitment_id=cid,row=row))
    save(FINAL,final)
    packet=read('campaign-code/theory367/orthogonal/root-receiver-applications-v1.json')
    packet.update(schema='Theory367FinalRootReceiverApplications-v2',append_only_predecessor=pin('campaign-code/theory367/orthogonal/root-receiver-applications-v1.json'),
        current_watch_pending=False,actual_current_receipt=pin(WATCH),current_ranking_evaluation=pin(POLICY),final_root_adjudication=pin(FINAL))
    for a in packet['receiver_facet_applications']:
        a['actual_current_watch']=watches[a['parent']]['raw']
        if a['parent']=='search-prospective-cross-lineage' and a.get('facet_id')=='t362-prospective-query-operand-intent-feedback':
            a['guard_rejection_or_residual']='Actual current ranking completed. Display diversity is measured only; four literal queries still crowd residual history. Six manually reviewed historical actions remain guarded and held-out usefulness/training ESS is0.'
            a['evidence'] += [pin(POLICY),pin('campaign-code/theory367/continuity-prep/root-current-ranking-reading-v1.json')]
    for a in packet['auxiliary_requests']:
        if a.get('current_measurement_pending'):
            a.update(current_measurement_pending=False,actual_current_receipt=pin(WATCH),current_ranking_evaluation=pin(POLICY),
                guard_rejection_or_residual='Actual frozen full-pool comparison complete; candidate diversity is not native action success or held-out generalization. Residual-history crowding remains a watched successor question.')
    save(ROOT_PACKET,packet)
    scope=read('campaign-code/theory367/execution-scope-v1.json');adju={r['commitment_id']:(i,r)for i,r in enumerate(final['rows'])}
    additions=[]
    for q in scope['questions']:
        cid=q['commitment_id'];index,row=adju[cid];rr=dict(manifest=pin(FINAL),json_pointer='/rows/'+str(index),canonical_sha256=digest(row),full_record_preserved=True)
        fields=dict(current_parent_remaining_operand_from_theory367=row['current_remaining_operand_from_theory367'],
            final_root_adjudication_from_theory367=rr,accepted_current_search_actions_from_theory367=row['accepted_current_search_actions'],
            last_actual_current_watch_from_theory367=watches[cid]['raw'],current_next_action_from_theory367=row['next_action'])
        interpretations=[]
        for x in row['receiver_facet_applications']:
            a=current_application(resolve(x['root_reviewed_application']));debt=a.get('guard_rejection_or_residual',a.get('new_remaining_operand_delta',a.get('exact_missing_producers')))
            assert debt
            interpretations.append(dict(facet_id=x['facet_id'],current_remaining_operand=debt,
                current_interpretation_notes=a.get('receiver_specific_application',a.get('new_receiver_local_application',a.get('receiver_local_application'))),
                current_application_qualification='Completed current ranking overrides the old pending text only for the root search ranking facet; all other mathematical residuals and original full interpretations remain pinned.',
                actual_current_receipt=pin(WATCH),actual_current_parent_watch=watches[cid]['raw'],current_root_adjudication=rr,
                original_full_interpretation_preserved=x['root_reviewed_application'],full_raw_facet_preserved=True,
                current_reference_qualification=pin(REFINEMENT),automatic_promotions=0))
        for f in facets:
            if cid in f['parents']:
                interpretations.append(dict(facet_id=f['facet_id'],current_remaining_operand=f['remaining_operand'],
                    current_interpretation_notes=f.get('local_result',f['question']),
                    accepted_new_facet_ref=dict(manifest=pin(DISCOVERIES),json_pointer='/facets/'+str(facets.index(f)),canonical_sha256=digest(f),full_record_preserved=True),
                    actual_current_receipt=pin(WATCH),actual_current_parent_watch=watches[cid]['raw'],full_raw_facet_preserved=True,automatic_promotions=0))
        fields['current_facet_receiver_interpretations']=interpretations
        additions.append(dict(commitment_id=cid,append_fields=fields))
    save(ADDITIONS,dict(schema='Theory367SuccessorAdditions-v1',adjudicated_by='root',automatic_promotions=0,
        parents=additions,new_discovered_facets=facets,
        scope_metadata_overrides=dict(scope_id='after-theory367-complete-scope-v1',execution_status='complete successor ready; all63 broader parents remain pending',
            current_search_configuration=pin('theory367-search-current-v2.json'),current_manual=pin('theory367-search-manual-v2.md'),
            frozen_completed_watch_configuration=pin('theory367-search-current-v2.json'),prospective_complete_predecessor_scope=pin('campaign-code/theory367/execution-scope-v1.json'),
            prospective_complete_successor='planning/after-theory367/scope-v1.json')))
    print({'final_rows':len(final['rows']),'new_facets':len(facets),'old_receiver_incidences':sum(len(r['receiver_facet_applications'])for r in final['rows']),
        'new_facet_attachments':sum(len(f['parents'])for f in facets),'original_parent_closures':0})

if __name__=='__main__':execute()
