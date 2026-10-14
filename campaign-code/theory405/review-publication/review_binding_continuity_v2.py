"""Independent comparison of literal predicates, contexts and exact successor joins."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict,Counter
import argparse,gzip,json

R=Path(__file__).resolve().parents[3];D='campaign-code/theory405/'
cache={};pincache={}
def pin(p):
    f=R/p;key=str(f)
    if key not in pincache:
        b=f.read_bytes();pincache[key]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
    return pincache[key]
def read(p):
    if isinstance(p,dict):
        q=pin(p['path']);assert q['bytes']==p['bytes']and q['sha256']==p['sha256'];p=p['path']
    if p not in cache:
        b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
    return cache[p]
def resolve(ref):
    x=read(ref['manifest'])
    for k in ref['json_pointer'].strip('/').split('/')if ref['json_pointer']else[]:
        x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
    return x
def pairs(rows):return {(r['commitment_id'],r['facet_id'])for r in rows}
def skeys(rows):return {(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in rows}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--continuity',required=True);ap.add_argument('--selection',required=True);a=ap.parse_args()
    P=read(a.continuity);I=read(D+'opening-continuity/inventory-v2.json');S=read(D+'root/execution-scope-v1.json')
    selected=read(a.selection);C=selected['records'];by={r['ordinal']:r for r in C}
    assert P['root_selected']==pin(a.selection) and len(C)==89
    assert P['new_whole_binding_closures']==P['broad_parent_closures']==P['new_exact_local_discharges']==0
    V=read(S['operative_binding_view']);pending={tuple(p)for p in V['operative_pairs']};done={tuple(p)for p in V['completed_local_pairs']}
    assert len(pending)==2302 and len(done)==128 and not pending&done
    B=read(P['complete_binding_supplement']);L=read(P['local_debt_lifecycle']);oldL=read(S['local_debt_lifecycle'])
    assert pairs(B['rows'])==pending and len(B['rows'])==2302
    assert L['completed_bindings']==oldL['completed_bindings'] and pairs(L['completed_bindings'])==done
    assert L['all_broad_original_parents_pending'] and not L['new_exact_local_discharges']
    CI=read(B['context_inventory']);oldCI=read(I['complete_inputs']['complete_context_inventory']);assert CI==oldCI
    positions=defaultdict(list)
    for i,r in enumerate(CI['contexts']):positions[r['commitment_id'],r['facet_id']].append(i)
    active={i for p in pending for i in positions[p]};completed={i for p in done for i in positions[p]}
    assert len(active)==5171 and len(completed)==182 and active|completed==set(range(5353)) and not active&completed
    oldB=read(I['complete_inputs']['complete_receiver_coverage']);oldby={(r['commitment_id'],r['facet_id']):r for r in oldB['rows']}
    producer_joins=0
    for r in B['rows']:
        p=r['commitment_id'],r['facet_id'];prior=oldby[p]
        assert r['all_context_indices']==positions[p]
        assert r['original_question']==prior['original_question'] and r['original_completion_test']==prior['original_completion_test']
        v=resolve(r['receiver_local_argument']['literal_variant_adjudication']);pv=resolve(prior['receiver_local_argument']['literal_variant_adjudication'])
        assert v['literal_question']==r['original_question']and v['literal_completion_test']==r['original_completion_test']
        assert v['exact_remaining_literal_clauses']==pv['exact_remaining_literal_clauses']
        assert not v['complete_literal_question_answered'] and not r['facet_closed'] and not r['broader_parent_closed']
        assert r['current_residual']['historical_residual_is_not_reasserted_as_current']
        probe=resolve(r['actual_primary_receiver_pass']);assert isinstance(probe,dict)
        assert r['current_scoped_candidate_inputs'] and r['receiver_local_argument']['current_changed_producers'],p
        for ref in r['current_scoped_candidate_inputs']:
            row=resolve(ref);assert row==by[row['ordinal']]
        for ref in r['receiver_local_argument']['current_changed_producers']:
            donor=resolve(ref);row=by[donor['ordinal']];assert resolve(donor['current_selected_record'])==row
            for key in ['actual_receiver','guards','remaining_operand','next_exact_test']:assert donor[key]==row[key]
            producer_joins+=1
    cross=read(B['crosslane_interfaces'])['rows'];counts=Counter(r['primary_lane']for r in cross)
    assert len(pairs(cross))==len(cross)
    for r in cross:assert not r['full_original_predicate_executed']
    F=read(P['source_followups']);oldF=read(I['complete_inputs']['complete_source_followups'])
    assert F['source_actions']==oldF['source_actions']and len(F['source_actions'])==46
    assert F['additional_source_followups'][:57]==oldF['additional_source_followups']and len(F['additional_source_followups'])==58
    SC=read(P['source_consumer_probes'])['rows'];oldSC=read(I['complete_inputs']['complete_source_consumer_probes'])['rows']
    assert len(skeys(SC))==len(SC)==332 and len(skeys(oldSC))==330
    assert skeys(SC)-skeys(oldSC)=={('supplemental','dlmf-23.6-elliptic-periods-1.2.8',83),('supplemental','dlmf-23.6-elliptic-periods-1.2.8',89)}
    for r in SC:
        assert not r['original_source_predicate_closed']
        assert resolve(r['current_root_record'])==by[r['consumer_test_ordinal']]
        if r['source_id']=='schur-2609.34751':
            q=read(r['source_authority_qualification']);assert 'does not support Schur' in q['withdrawn_association']
    DISC=read(P['new_discovery_handoff'])['questions'];oldDISC=read(I['complete_inputs']['complete_discovery_handoff'])['questions'];db={d['id']:d for d in DISC}
    assert len(db)==len(DISC)==420 and len(oldDISC)==382
    for r in oldDISC:assert db[r['id']]['tests']==r['tests']
    inherited={(d['id'],n)for d in oldDISC for n in d['tests']};assert len(inherited)==2054
    IC=read(P['inherited_discovery_complete_consumers'])['rows'];assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in IC}==inherited
    for r in IC:
        assert resolve(r['current_selected_record'])==by[r['consumer_test_ordinal']] and not r['whole_parent_closed']
        resolve(r['exact_inherited_consumer_question']);resolve(r['primary_substantive_consumer_pass'])
    T=read(P['successor_test_portfolio']);assert T['successor_campaign']==406 and not T['successor_opened']and len(T['tests'])==89
    bindings=set();discovery_pairs=set();source_pairs=set()
    for t in T['tests']:
        n=t['ordinal'];r=by[n];assert resolve(t['current_scoped_input_ref'])==r
        assert t['current_exact_residuals']==[r['remaining_operand']]and t['next_exact_test']==r['next_exact_test']and t['actual_receiver']==r['actual_receiver']
        assert t['completed_results_are_inputs']and not t['replay_completed_proofs_as_new_work']and not t['whole_binding_coverage_from_this_test_alone']
        for ref in t['complete_literal_binding_obligations']:
            b=resolve(ref);bindings.add((b['commitment_id'],b['facet_id']))
        discovery_pairs.update((d['id'],n)for d in t['additional_discovery_questions'])
        source_pairs.update((s['source_kind'],s['source_id'],n)for s in t['source_specific_consumer_followups'])
    assert bindings==pending and discovery_pairs=={(d['id'],n)for d in DISC for n in d['tests']}and len(discovery_pairs)==2195
    assert source_pairs==skeys(SC)
    out=dict(schema='Theory405IndependentExactBindingReview-v2',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,
      recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',bindings=[],record_ids=[],new_producers=[],new_whole_binding_closures=0,broad_parent_closures=0,
      old_completed_inputs=128,total_completed_inputs=128,pending_bindings=2302,broad_parents_pending=63,pending_facets=563,
      all_historical_contexts=5353,active_contexts=5171,completed_contexts=182,
      actual_context_count_derivation=dict(historical_bindings=2430,historical_contexts=5353,inherited_completed_bindings=128,inherited_completed_contexts=182,new_completed_bindings=0,new_completed_contexts=0,opening_investigated_bindings=2302,opening_investigated_contexts=5171,successor_active_contexts=5171,successor_completed_bindings=128,successor_completed_contexts=182,successor_pending_bindings=2302,successor_pending_facets=563),
      opening_operative_view=S['operative_binding_view'],selected_records=pin(a.selection),continuity_advisory=pin(a.continuity),full_coverage=P['complete_binding_supplement'],lifecycle=P['local_debt_lifecycle'],successor_portfolio=P['successor_test_portfolio'],
      all2302_literal_completion_variants_match_their_rows=True,all2302_global_context_index_sets_independently_reconstructed=True,completed_prefix_exactly_preserved=True,
      previous_review=pin(D+'review-publication/local-binding-review-v1.json'),previous_review_qualification='Draft continuity v1 preserved all predicates but had20 empty inherited runtime donor lists. The prior review did not assert nonempty donor lists and is not adoptable. This review requires and checks actual current producers on every row, using final continuityv2.',all_pending_rows_have_actual_current_producer=True,producer_joins_checked=producer_joins,crosslane_original_producer_rows_reviewed=len(cross),crosslane_primary_counts=dict(counts),
      source_actions_exact_prefix=46,supplemental_source_prefix=57,new_supplemental_sources=1,source_consumer_prefix=330,current_source_consumers=332,
      inherited_discovery_groups=382,inherited_discovery_consumer_pairs=2054,current_discovery_groups=420,current_discovery_consumer_pairs=2195,
      do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,
      scientific_adjudication='No complete original compound predicate is supplied by a local producer alone. Original C, kernel12, projector and restricted64 equation adapter are completed inputs; named divisor/fullcompact comparison, full physical domains, original characteristic maps, LHS differentials, refined octic classes and other explicitly attached interfaces remain. No broad binding can be closed merely by current producer coverage.',
      review_scope='Independently compared every original question/completion predicate, global context index set, completed prefix, current qualified producer join, inherited source and discovery pair, and all89 successor clauses. This checks conservation and authority, not independent2302 mathematical experiments.',
      public_activation_claimed=False,remote_state_claimed=False,review_evidence=[pin(D+'review-publication/evidence-review-v1.json'),pin(D+'review-publication/current-selection-review-v1.json')])
    f=R/D/'review-publication/local-binding-review-v2.json';b=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode();assert not f.exists()or f.read_bytes()==b;f.write_bytes(b)
    print(json.dumps(dict(status='PASS-ADVISORY',bindings=2302,contexts=5353,producer_joins=producer_joins,sources=332,discovery_pairs=2195)))
if __name__=='__main__':main()
