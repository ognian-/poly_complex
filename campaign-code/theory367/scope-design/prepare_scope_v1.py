#!/usr/bin/env python3
"""Freeze an advisory lossless assignment view; no Source, source read or math."""
import argparse
from collections import Counter
from pathlib import Path
from common_v1 import ROOT, OWN, read, pin, digest, pointer, reference, compact_inventory, check_references, write, now, assert_zero_tree

BUNDLES = {
    'cycles_targets_choices': dict(indices=[0,1,2,12,13,46,47,48,49,53,54,55],scope='Actual cycle/correspondence, nodal/nearby and retained-choice transport to declared geometric targets.'),
    'affine_periods_integral_weights': dict(indices=[40,57,62],scope='Physical integral periods, affine boundary corrections, same-open SNC/MHS maps and full marked comparisons.'),
    'clock_law_states_metric': dict(indices=[3,6,7,8,9,10,18,28,34,35,38,39,41,50,51,52,61],scope='Actual clock law/effective evaluation, metric and normal-state/channel/entropy/spectral receivers.'),
    'higher_work2_integral_fillers': dict(indices=[4,5,11,31,32,37,42,44,45],scope='Full Work2 constraints, integral/derived exterior-group comparisons and literal higher seam/filler maps.'),
    'initialized_native_history': dict(indices=[17,19,20,21,22,23,24,26,43,56,59,60],scope='Initialized full history, native whole-box/prism/chain adapters, floor seams, forcing and observers.'),
    'operation_laws_fibres': dict(indices=[30,33,36,58],scope='Original EML admissibility/classification, positive polynomial fibres, operation congruence and native regularity.'),
    'categorical_group_prismatic': dict(indices=[14,15,16,25,27],scope='Actual Floer product/response, building/group transport and positive-dimensional derived/prismatic/field receivers.'),
    'prospective_search_trajectory': dict(indices=[29],scope='Fresh proposal discovery, complete source-only provenance, historical grouping, exact guard rejection and trajectory-policy evaluation.'),
}

def auxiliary(scope, candidates):
    tests = {}
    cp = next(q for q in scope['questions'] if 'projector_successor_literal_tests' in q)
    qi = scope['questions'].index(cp)
    for i,t in enumerate(cp['projector_successor_literal_tests']):
        identity=t['id'].split('-',1)[0]
        tests['cp-test.'+identity]=dict(kind='cp-test',identity=identity,literal=reference('/questions/'+str(qi)+'/projector_successor_literal_tests/'+str(i),t),
            operand=reference('/current_cp_remaining_operands/'+identity,scope['current_cp_remaining_operands'][identity]),parents=candidates['t361-cm-rational-projector-successor']['parents'])
    prym_parents=sorted({p for fid,c in candidates.items()if fid!='t361-cm-rational-projector-successor'for p in c['parents']})
    # The entire literal text is pinned for every P row; an exact substring hash
    # and offsets recover each test without copying its surrounding packet.
    py=next(q for q in scope['questions']if 'prym_conic_literal_tests_full_text' in q)
    qpi=scope['questions'].index(py);block=py['prym_conic_literal_tests_full_text']
    import re
    matches=list(re.finditer(r'(?m)^\* (P[1-9])\. ',block));assert len(matches)==9
    for i,m in enumerate(matches):
        end=matches[i+1].start()if i+1<len(matches)else block.find('\n\nRelevant parent questions',m.start())
        if end<0:end=len(block)
        identity=m.group(1);segment=block[m.start():end].rstrip()
        tests['prym-test.'+identity]=dict(kind='prym-test',identity=identity,literal_text_carrier=reference('/questions/'+str(qpi)+'/prym_conic_literal_tests_full_text',block),
            literal_segment=dict(start=m.start(),end=m.start()+len(segment),canonical_sha256=digest(segment)),
            operand=reference('/current_prym_remaining_operands/'+identity,scope['current_prym_remaining_operands'][identity]),parents=prym_parents)
    for i,t in enumerate(cp['projector_successor_actions']):
        identity='action-'+str(i+1)
        tests['cp-action.'+identity]=dict(kind='cp-action',identity=identity,literal=reference('/questions/'+str(qi)+'/projector_successor_actions/'+str(i),t),
            operand=reference('/current_projector_action_remaining_operands/'+str(i),scope['current_projector_action_remaining_operands'][i]),parents=candidates['t361-cm-rational-projector-successor']['parents'])
    for i,r in enumerate(scope['retained_pending_cross_line_routes_from_theory366']['routes']):
        identity=r['id'];p='/retained_pending_cross_line_routes_from_theory366/routes/'+str(i)
        tests['old-route.'+identity]=dict(kind='old-route',identity=identity,full_route=reference(p,r),historical_route=reference('/retained_pending_cross_line_routes_from_theory365/routes/'+str(i),scope['retained_pending_cross_line_routes_from_theory365']['routes'][i]),
            operand=reference(p+'/next_action',r['next_action']),parents=r['parents'],completed_local_input_is_input=True)
    route_names=['Fermat-clock-quantile','square-angular-normal-state','history-family-ranking','directed-moment-poly-pinch']
    for i,r in enumerate(scope['new_cross_line_construction_routes_from_theory366']):
        p='/new_cross_line_construction_routes_from_theory366/'+str(i);identity=route_names[i]
        tests['new-route.'+identity]=dict(kind='new-route',identity=identity,full_route=reference(p,r),operand=reference(p+'/first_test',r['first_test']),parents=r['parents'])
    for i,t in enumerate(scope['late_reviewed_ordinary_topology_lead_from_theory366']['complete_tests']):
        p='/late_reviewed_ordinary_topology_lead_from_theory366/complete_tests/'+str(i)
        tests['topology-test.'+t['test_id']]=dict(kind='topology-test',identity=t['test_id'],literal=reference(p,t),operand=reference(p+'/test',t['test']),parents=scope['new_cross_line_construction_routes_from_theory366'][3]['parents'])
    for i,t in enumerate(scope['new_cross_line_construction_routes_from_theory366'][2]['complete_successor_tests']):
        p='/new_cross_line_construction_routes_from_theory366/2/complete_successor_tests/'+str(i)
        tests['ranking-test.'+t['test_id']]=dict(kind='ranking-test',identity=t['test_id'],literal=reference(p,t),operand=reference(p+'/required',t['required']),parents=['search-prospective-cross-lineage'])
    return tests

def build(scope_path, predecessor_path):
    scope,pre=read(scope_path),read(predecessor_path)
    assert_zero_tree(scope)
    assert scope['questions']==pre['questions'],'Opening changed complete parent bodies'
    assert scope['opening_event_count']==pre['opening_event_count']==771 and scope['opening_prefix']==pre['opening_prefix']
    parents,facets,operative,candidates=compact_inventory(scope)
    counts=dict(parents=len(parents),facet_ids=len(facets),full_variants=sum(len(f['variants'])for f in facets.values()),operative_facet_ids=len(operative),candidate_packets=len(candidates),
        facet_parent_attachments=sum(len(f['parents'])for f in facets.values()),operative_parent_facet_incidences=sum(len(f['parents'])for f in operative.values()),full_facet_occurrences=sum(len(f['occurrences'])for f in facets.values()))
    assert {k:counts[k]for k in ['parents','facet_ids','full_variants','operative_facet_ids','candidate_packets']}==dict(parents=63,facet_ids=179,full_variants=629,operative_facet_ids=137,candidate_packets=6)
    assert set(parents)==set(scope['carried_commitment_ids'])==set(scope['must_attempt_commitment_ids'])
    registry=dict(opening=pin(scope_path),predecessor=pin(predecessor_path))
    aux=auxiliary(scope,candidates)
    names=list(parents);owner={}
    bundles={}
    for name,b in BUNDLES.items():
        ps=[names[i]for i in b['indices']]
        for cid in ps:assert cid not in owner;owner[cid]=name
        bundles[name]=dict(bundle_id=name,mathematical_scope=b['scope'],primary_parents=ps,
            all_parent_question_guard_proof_attempt_producer_reopening_records=[cid for cid in ps],all_operative_facet_ids=sorted({fid for cid in ps for fid in parents[cid]['current_operative_facet_ids']}),
            all_facet_ids=sorted({fid for cid in ps for fid in parents[cid]['all_facet_ids']}),
            pending_candidate_ids=sorted({fid for cid in ps for fid in parents[cid]['pending_candidate_ids']}),
            auxiliary_requests=sorted(k for k,v in aux.items()if set(v['parents'])&set(ps)),
            bundle_attempt_rule='Every attached operative parent/facet incidence requires pertinent fresh source-mechanism investigation, construction or prospective receiver probe. One common proof may cover several incidences only with explicit receiver-local applicability and residuals for each.',
            full_historical_variant_rule='All listed facet IDs resolve to all full variants and all original broader completion tests. History remains input; a current operand does not erase an old guard.',
            constructor_selection_status='Unselected; freeze prospective proposals and complete blind gate before Source/source choice.')
    assert set(owner)==set(parents)
    for fid,f in operative.items():
        c=Counter(owner[p]for p in f['parents']);lead=sorted(c,key=lambda b:(-c[b],list(BUNDLES).index(b)))[0]
        f['coordination_lead_bundle']=lead;f['all_receiver_bundles']=sorted(c)
    for name,b in bundles.items():
        b['coordination_lead_operative_ids']=sorted(fid for fid,f in operative.items()if f['coordination_lead_bundle']==name)
        b['operative_parent_facet_incidences']=sum(len(parents[cid]['current_operative_facet_ids'])for cid in b['primary_parents'])
    manifest=dict(schema='Theory367LosslessCompactScopeAssignment-v1',created_utc=now(),status='PASS',authority='Advisory metadata conservation and mathematical scope assignment only; no substantive mathematical attempt.',automatic_promotions=0,
        scopes=registry,complete_scope_reference=reference('',scope),predecessor_complete_reference=reference('',pre,'predecessor'),
        counts=counts,parents=parents,facet_records=facets,operative_facets=operative,pending_candidates=candidates,auxiliary_requests=aux,bundles=bundles,
        campaign_metadata_refs={k:reference('/'+k,scope[k])for k in ('primary_frontier','campaign_success_criteria','campaign_hostile_controls','campaign_nonclaims','required_lanes','priority_order')},
        entire_nonparent_historical_scope_refs={k:reference('/'+k,v)for k,v in scope.items()if k!='questions'},
        entire_historical_scope_preserved=True,source_search_constructor_calls=0,mathematical_attempts=0,
        referenced_records_do_not_grant_mathematical_authority=True)
    manifest['unique_verified_references']=check_references(manifest,registry,dict(opening=scope,predecessor=pre))
    counts.update(CP_tests=9,P_tests=9,projector_actions=5,old_routes=2,new_routes=4,late_topology_tests=7,ranking_tests=3,bundles=len(bundles),prospective_requests=245)
    return manifest

def main():
    p=argparse.ArgumentParser();p.add_argument('--scope',default='campaign-code/theory367/execution-scope-v1.json');p.add_argument('--predecessor',default='planning/after-theory366/scope-v1.json');a=p.parse_args()
    m=build(a.scope,a.predecessor);ref=write('assignment-view-v1.json',m)
    write('conservation-receipt-v1.json',dict(schema='Theory367LosslessOpeningAssignmentConservation-v1',status='PASS',assignment_view=ref,counts=m['counts'],
        complete_questions_unchanged=True,complete_predecessor_scope_pinned=True,all_full_variants_guards_provenance_proofs_attempts_watches_resolvable=True,unique_verified_references=m['unique_verified_references'],
        scope_or_ledger_mutations=0,source_search_constructor_calls=0,mathematical_attempts=0,automatic_promotions=0))
    print(dict(status='PASS',counts=m['counts'],assignment=ref),flush=True)

if __name__=='__main__':main()
