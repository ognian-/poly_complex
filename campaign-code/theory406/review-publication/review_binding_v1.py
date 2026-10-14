"""Independent exact-predicate/partition checks for the sealed Theory406 handoff."""
from collections import defaultdict,Counter
from review_publication_v1 import ROOT,D,H,OUT,SEL,read,pin,check,refs,resolve,freeze
import json

def pairs(rows):return {(r['commitment_id'],r['facet_id'])for r in rows}
def skeys(rows):return {(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in rows}

PREF=D+'review-continuity/advisory-packet-v1.json'
assert pin(PREF)==dict(path=PREF,bytes=6924,sha256='a13ed9af82a85ddbe0dcb7421369a408c0fcca210667abe78f25d7621774051c')
P=read(PREF);I=read(D+'continuity-prep/inventory-v1.json');S=read(H+'execution-scope-v1.json')
for ref in refs(P):check(ref)
C=read(SEL)['records'];by={r['ordinal']:r for r in C}
assert P['root_selected']==pin(SEL)and len(C)==89
assert P['new_whole_binding_closures']==P['broad_parent_closures']==P['new_exact_local_discharges']==0
V=read(S['operative_binding_view']);pending={tuple(p)for p in V['operative_pairs']};done={tuple(p)for p in V['completed_local_pairs']}
assert len(pending)==2302 and len(done)==128 and not pending&done
B=read(P['complete_binding_supplement']);L=read(P['local_debt_lifecycle']);oldL=read(S['local_debt_lifecycle'])
assert pairs(B['rows'])==pending and len(B['rows'])==2302
assert L['completed_bindings']==oldL['completed_bindings']and pairs(L['completed_bindings'])==done
assert L['all_broad_original_parents_pending']and not L['new_exact_local_discharges']
CI=read(B['context_inventory']);oldCI=read(I['complete_inputs']['complete_context_inventory']);assert CI==oldCI
positions=defaultdict(list)
for i,r in enumerate(CI['contexts']):positions[r['commitment_id'],r['facet_id']].append(i)
active={i for p in pending for i in positions[p]};completed={i for p in done for i in positions[p]}
assert len(active)==5171 and len(completed)==182 and active|completed==set(range(5353))and not active&completed
oldB=read(I['complete_inputs']['complete_receiver_coverage']);oldby={(r['commitment_id'],r['facet_id']):r for r in oldB['rows']}
joins=0;variants=set()
for r in B['rows']:
    p=r['commitment_id'],r['facet_id'];prior=oldby[p]
    assert r['all_context_indices']==positions[p]
    assert r['original_question']==prior['original_question']and r['original_completion_test']==prior['original_completion_test']
    vr=r['receiver_local_argument']['literal_variant_adjudication'];v=resolve(vr);pv=resolve(prior['receiver_local_argument']['literal_variant_adjudication']);variants.add(vr['json_pointer'])
    assert v['literal_question']==r['original_question']and v['literal_completion_test']==r['original_completion_test']
    assert v['exact_remaining_literal_clauses']==pv['exact_remaining_literal_clauses']
    assert not v['complete_literal_question_answered']and not r['facet_closed']and not r['broader_parent_closed']
    assert r['current_residual']['historical_residual_is_not_reasserted_as_current']
    assert isinstance(resolve(r['actual_primary_receiver_pass']),dict)
    assert r['current_scoped_candidate_inputs']and r['receiver_local_argument']['current_changed_producers'],p
    for ref in r['current_scoped_candidate_inputs']:
        row=resolve(ref);assert row==by[row['ordinal']]
    for ref in r['receiver_local_argument']['current_changed_producers']:
        donor=resolve(ref);row=by[donor['ordinal']];assert resolve(donor['current_selected_record'])==row
        for key in ['actual_receiver','guards','remaining_operand','next_exact_test']:assert donor[key]==row[key]
        joins+=1
assert len(variants)==602
cross=read(B['crosslane_interfaces'])['rows'];counts=Counter(r['primary_lane']for r in cross)
assert len(pairs(cross))==len(cross)==35
for r in cross:assert not r['full_original_predicate_executed']
F=read(P['source_followups']);oldF=read(I['complete_inputs']['complete_source_followups'])
assert F['source_actions']==oldF['source_actions']and len(F['source_actions'])==46
assert F['additional_source_followups'][:58]==oldF['additional_source_followups']and len(F['additional_source_followups'])==59
SC=read(P['source_consumer_probes'])['rows'];oldSC=read(I['complete_inputs']['complete_source_consumer_probes'])['rows']
assert len(skeys(SC))==len(SC)==339 and len(skeys(oldSC))==332
assert skeys(SC)-skeys(oldSC)=={('supplemental','villaflor-loyola-1812.03964v5-conic-periods',n)for n in (23,29,76,78,83,88,89)}
for r in SC:
    assert not r['original_source_predicate_closed']
    assert resolve(r['current_root_record'])==by[r['consumer_test_ordinal']]
DISC=read(P['new_discovery_handoff'])['questions'];oldDISC=read(I['complete_inputs']['complete_discovery_handoff'])['questions'];db={d['id']:d for d in DISC}
assert len(db)==len(DISC)==455 and len(oldDISC)==420
for r in oldDISC:assert db[r['id']]['tests']==r['tests']
inherited={(d['id'],n)for d in oldDISC for n in d['tests']};assert len(inherited)==2195
IC=read(P['inherited_discovery_complete_consumers'])['rows'];assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in IC}==inherited
for r in IC:
    assert resolve(r['current_selected_record'])==by[r['consumer_test_ordinal']]and not r['whole_parent_closed']
    resolve(r['exact_inherited_consumer_question']);resolve(r['primary_substantive_consumer_pass'])
T=read(P['successor_test_portfolio']);assert T['successor_campaign']==407 and not T['successor_opened']and len(T['tests'])==89
bindings=set();discovery_pairs=set();source_pairs=set()
for t in T['tests']:
    n=t['ordinal'];r=by[n];assert resolve(t['current_scoped_input_ref'])==r
    assert t['current_exact_residuals']==[r['remaining_operand']]and t['next_exact_test']==r['next_exact_test']and t['actual_receiver']==r['actual_receiver']
    assert t['completed_results_are_inputs']and not t['replay_completed_proofs_as_new_work']and not t['whole_binding_coverage_from_this_test_alone']
    for ref in t['complete_literal_binding_obligations']:
        b=resolve(ref);bindings.add((b['commitment_id'],b['facet_id']))
    discovery_pairs.update((d['id'],n)for d in t['additional_discovery_questions'])
    source_pairs.update((s['source_kind'],s['source_id'],n)for s in t['source_specific_consumer_followups'])
assert bindings==pending and discovery_pairs=={(d['id'],n)for d in DISC for n in d['tests']}and len(discovery_pairs)==2341
assert source_pairs==skeys(SC)
out=dict(schema='Theory406IndependentExactBindingReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',bindings=[],record_ids=[],new_producers=[],new_whole_binding_closures=0,broad_parent_closures=0,old_completed_inputs=128,total_completed_inputs=128,pending_bindings=2302,broad_parents_pending=63,pending_facets=563,all_historical_contexts=5353,active_contexts=5171,completed_contexts=182,actual_context_count_derivation=dict(historical_bindings=2430,historical_contexts=5353,inherited_completed_bindings=128,inherited_completed_contexts=182,new_completed_bindings=0,new_completed_contexts=0,opening_investigated_bindings=2302,opening_investigated_contexts=5171,successor_active_contexts=5171,successor_completed_bindings=128,successor_completed_contexts=182,successor_pending_bindings=2302,successor_pending_facets=563),opening_operative_view=S['operative_binding_view'],selected_records=pin(SEL),continuity_advisory=pin(PREF),full_coverage=P['complete_binding_supplement'],lifecycle=P['local_debt_lifecycle'],successor_portfolio=P['successor_test_portfolio'],all2302_literal_completion_variants_match_their_rows=True,literal_variants=602,all2302_global_context_index_sets_independently_reconstructed=True,completed_prefix_exactly_preserved=True,all_pending_rows_have_actual_current_producer=True,producer_joins_checked=joins,crosslane_original_producer_rows_reviewed=len(cross),crosslane_primary_counts=dict(counts),source_actions_exact_prefix=46,supplemental_source_prefix=58,new_supplemental_sources=1,current_sources=105,source_consumer_prefix=332,current_source_consumers=339,inherited_discovery_groups=420,inherited_discovery_consumer_pairs=2195,current_discovery_groups=455,current_discovery_consumer_pairs=2341,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,scientific_adjudication='The anti8 construction and each other scoped producer remain inputs to compound original predicates. Two distinct remaining rank4 tasks, invariant compact6, full134 marking, integral gluing, family transport and the historical common Hensel embedding remain explicit; no complete compound binding is supplied by coverage joins.',review_scope='Independent exact comparison of every literal question/completion predicate, all global context indices, completed prefix, current qualified producer joins, inherited source/discovery pairs and all89 successor clauses; not2302 independent mathematical experiments.',public_activation_claimed=False,remote_state_claimed=False,review_evidence=[pin(OUT+'evidence-review-v1.json'),pin(OUT+'current-selection-review-v1.json')])
freeze('local-binding-review-v1.json',out)
print(json.dumps(dict(status='PASS-ADVISORY',pending_bindings=2302,completed=128,contexts=5353,producer_joins=joins,sources=105,source_pairs=339,discovery_pairs=2341)))
