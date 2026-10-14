"""Independent exact literal, context, producer and successor conservation audit."""
from audit_support_v1 import *
from collections import defaultdict,Counter
import argparse
p=argparse.ArgumentParser();p.add_argument('--continuity-sha256',required=True);a=p.parse_args()
PREF=D+'review-continuity/advisory-packet-v1.json'
assert pin(PREF)['sha256']==a.continuity_sha256
P=read(PREF);I=read(D+'opening-inventory/inventory-v1.json');S=read(H+'execution-scope-v1.json')
for r in refs(P):check(r)
SEL=H+'selected-records-input-v1.json';C=read(SEL)['records'];by={r['ordinal']:r for r in C}
assert P['root_selected']==pin(SEL) and len(C)==89
assert P['new_whole_binding_closures']==P['new_exact_local_discharges']==P['broad_parent_closures']==0
assert P['binding_completion_admission'] is None
def pairs(rows):return {(r['commitment_id'],r['facet_id'])for r in rows}
def skeys(rows):return {(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in rows}
V=read(S['operative_binding_view']);pending={tuple(r)for r in V['operative_pairs']};done={tuple(r)for r in V['completed_local_pairs']}
assert len(pending)==2299 and len(done)==131 and not pending&done
B=read(P['complete_binding_supplement']);L=read(P['local_debt_lifecycle']);oldL=read(S['local_debt_lifecycle'])
assert len(B['rows'])==2299 and pairs(B['rows'])==pending
assert L['completed_bindings']==oldL['completed_bindings'] and pairs(L['completed_bindings'])==done
assert L['new_exact_local_discharges']==[] and L['all_broad_original_parents_pending']
CI=read(B['context_inventory']);oldCI=read(I['complete_inputs']['complete_context_inventory']);assert CI==oldCI
positions=defaultdict(list)
for i,r in enumerate(CI['contexts']):positions[r['commitment_id'],r['facet_id']].append(i)
active={i for p in pending for i in positions[p]};completed={i for p in done for i in positions[p]}
assert len(active)==5168 and len(completed)==185 and active|completed==set(range(5353)) and not active&completed
oldB=read(I['complete_inputs']['complete_receiver_coverage']);oldby={(r['commitment_id'],r['facet_id']):r for r in oldB['rows']}
joins=0;variants=set();owned=Counter();watched=0
for r in B['rows']:
    pair=r['commitment_id'],r['facet_id'];prior=oldby[pair]
    assert r['all_context_indices']==positions[pair]
    assert r['original_question']==prior['original_question'] and r['original_completion_test']==prior['original_completion_test']
    vr=r['receiver_local_argument']['literal_variant_adjudication'];v=resolve(vr);pv=resolve(prior['receiver_local_argument']['literal_variant_adjudication']);variants.add(vr['json_pointer'])
    assert v['literal_question']==r['original_question'] and v['literal_completion_test']==r['original_completion_test']
    assert v['exact_remaining_literal_clauses']==pv['exact_remaining_literal_clauses']
    assert v['remaining_literal_field_is_historical_full_predicate'] is True
    assert v['current_completed_components_are_inputs']
    assert not v['complete_literal_question_answered'] and not r['facet_closed'] and not r['broader_parent_closed']
    assert not r['receiver_local_argument']['full_original_predicate_supplied']
    assert r['current_residual']['historical_residual_is_not_reasserted_as_current']
    primary=resolve(r['actual_primary_receiver_pass']);assert isinstance(primary,dict);owned[r['lane']]+=1
    assert r['current_scoped_candidate_inputs'] and r['receiver_local_argument']['current_changed_producers']
    for ref in r['current_scoped_candidate_inputs']:
        row=resolve(ref);assert row==by[row['ordinal']]
    for ref in r['receiver_local_argument']['current_changed_producers']:
        donor=resolve(ref);row=by[donor['ordinal']];assert resolve(donor['current_selected_record'])==row
        for key in ['actual_receiver','guards','remaining_operand','next_exact_test']:assert donor[key]==row[key]
        joins+=1
    for ref in r['current_watched_producer_passes']:
        assert isinstance(resolve(ref['full_current_watched_pass']),dict) and not ref['whole_binding_closed'];watched+=1
assert len(variants)==601
cross=read(B['crosslane_interfaces'])['rows'];assert len(cross)==len(pairs(cross))==35
for r in cross:assert not r['full_original_predicate_executed']
F=read(P['source_followups']);oldF=read(I['complete_inputs']['complete_source_followups'])
assert F['source_actions']==oldF['source_actions'] and len(F['source_actions'])==46
assert F['additional_source_followups'][:60]==oldF['additional_source_followups'] and len(F['additional_source_followups'])==71
SC=read(P['source_consumer_probes'])['rows'];oldSC=read(I['complete_inputs']['complete_source_consumer_probes'])['rows']
assert len(skeys(SC))==len(SC)==387 and len(skeys(oldSC))==341 and skeys(oldSC)<=skeys(SC)
for r in SC:
    assert not r['original_source_predicate_closed'] and resolve(r['current_root_record'])==by[r['consumer_test_ordinal']]
DISC=read(P['new_discovery_handoff'])['questions'];oldDISC=read(I['complete_inputs']['complete_discovery_handoff'])['questions'];db={d['id']:d for d in DISC}
assert len(db)==len(DISC)==535 and len(oldDISC)==493
for d in oldDISC:assert db[d['id']]['tests']==d['tests']
inherited={(d['id'],n)for d in oldDISC for n in d['tests']};assert len(inherited)==2529
IC=read(P['inherited_discovery_complete_consumers'])['rows'];assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in IC}==inherited
for r in IC:
    assert resolve(r['current_selected_record'])==by[r['consumer_test_ordinal']] and not r['whole_parent_closed']
    resolve(r['exact_inherited_consumer_question']);resolve(r['primary_substantive_consumer_pass'])
T=read(P['successor_test_portfolio']);assert T['successor_campaign']==409 and not T['successor_opened'] and len(T['tests'])==89
bindings=set();discovery_pairs=set();source_pairs=set()
for t in T['tests']:
    n=t['ordinal'];r=by[n];assert resolve(t['current_scoped_input_ref'])==r
    assert t['actual_receiver']==r['actual_receiver']
    if n!=87:assert t['current_exact_residuals']==[r['remaining_operand']] and t['next_exact_test']==r['next_exact_test']
    else:
        assert 'required closure input' in t['next_exact_test'] and 'changed Theory409' in t['next_exact_test']
    assert t['completed_results_are_inputs'] and not t['replay_completed_proofs_as_new_work'] and not t['whole_binding_coverage_from_this_test_alone']
    for ref in t['complete_literal_binding_obligations']:
        b=resolve(ref);bindings.add((b['commitment_id'],b['facet_id']))
    discovery_pairs.update((d['id'],n)for d in t['additional_discovery_questions'])
    source_pairs.update((s['source_kind'],s['source_id'],n)for s in t['source_specific_consumer_followups'])
assert bindings==pending and discovery_pairs=={(d['id'],n)for d in DISC for n in d['tests']} and len(discovery_pairs)==2740
assert source_pairs==skeys(SC)
assert set(db['t407-integral-indexed-DPP-ring-order']['tests'])=={56,61,72,75}
out=dict(schema='Theory408IndependentExactBindingReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,recommendation='RETAIN-ALL-COMPOUND-BINDINGS-WITH-COMPLETED-SUBCLAUSE-INPUTS',accepted_bindings=[],bindings=[],record_ids=[],new_whole_binding_closures=0,broad_parent_closures=0,old_completed_inputs=131,total_completed_inputs=131,pending_bindings=2299,broad_parents_pending=63,pending_facets=562,all_historical_contexts=5353,active_contexts=5168,completed_contexts=185,opening_operative_view=S['operative_binding_view'],selected_records=pin(SEL),continuity_advisory=pin(PREF),full_coverage=P['complete_binding_supplement'],lifecycle=P['local_debt_lifecycle'],successor_portfolio=P['successor_test_portfolio'],literal_variants=601,all2299_literal_completion_variants_match_their_rows=True,all2299_global_context_index_sets_independently_reconstructed=True,completed_prefix_exactly_preserved=True,all_pending_rows_have_actual_current_producer=True,producer_joins_checked=joins,watched_passes_checked=watched,owned_counts=dict(owned),crosslane_original_producer_rows_reviewed=len(cross),crosslane_primary_counts=dict(Counter(r['primary_lane']for r in cross)),source_actions_exact_prefix=46,supplemental_source_prefix=60,new_supplemental_sources=11,current_sources=117,source_consumer_prefix=341,current_source_consumers=387,inherited_discovery_groups=493,inherited_discovery_consumer_pairs=2529,current_discovery_groups=535,current_discovery_consumer_pairs=2740,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,qualified_DPP_all_four_consumers_preserved=True,scientific_adjudication='Compact integral22 and primitiveNS18, positive product metric, index4 equations, special84 rational basis, H7/off-ray and full cable, additive Q8 H4, local cumulant inverse and measurable M81 are completed receiver-local inputs. The original compound predicates retain actual geometric/cochain/family/native/physical or multiplicative obligations. None of the new local clauses proves an entire original literal binding.',review_scope='Independent exact partition, literal, context, current producer, source/discovery and all89 successor comparison. This is not2299 independent mathematical experiments.',public_activation_claimed=False,remote_state_claimed=False,review_evidence=[pin(OUT+'initial-evidence-review-v1.json'),pin(OUT+'current-selection-review-v1.json'),pin(D+'review-integral/completion-candidates-v1.json')],same_campaign_public_tests='Mandatory408 closure work; successor87 consumes the completed public receipt and reopens only after changed409 dependencies.')
freeze('local-binding-review-v1.json',out)
print(json.dumps(dict(status='PASS-ADVISORY',pending=2299,completed=131,producer_joins=joins,watched=watched,variants=601,source_pairs=387,discovery_pairs=2740)))
