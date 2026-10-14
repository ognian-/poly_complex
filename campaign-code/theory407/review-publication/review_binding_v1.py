"""Independent exact-predicate/partition checks for the sealed Theory407 handoff."""
from collections import defaultdict,Counter
from audit_support_v1 import ROOT,D,H,OUT,read,pin,check,refs,resolve,freeze
import argparse
p=argparse.ArgumentParser();p.add_argument("--continuity",required=True);p.add_argument("--continuity-sha256",required=True);args=p.parse_args()
SEL=H+"selected-records-input-v1.json"
import json

def pairs(rows):return {(r['commitment_id'],r['facet_id'])for r in rows}
def skeys(rows):return {(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in rows}

PREF=args.continuity
assert pin(PREF)['sha256']==args.continuity_sha256
P=read(PREF);I=read(D+'opening-inventory/inventory-v1.json');S=read(H+'execution-scope-v1.json')
for ref in refs(P):check(ref)
C=read(SEL)['records'];by={r['ordinal']:r for r in C}
assert P['root_selected']==pin(SEL)and len(C)==89
assert P['new_whole_binding_closures']==P['new_exact_local_discharges']==3 and P['broad_parent_closures']==0
A=read(P['binding_completion_admission']);assert A['root_adjudicated']is True and A['selected_records']==pin(SEL)
additions=A['completed_bindings'];closed=pairs(additions)
assert len(closed)==3 and {f for c,f in closed}=={'t403-discussion-k3-complete-class-portfolio'}
V=read(S['operative_binding_view']);pending={tuple(p)for p in V['operative_pairs']};done={tuple(p)for p in V['completed_local_pairs']}
assert len(pending)==2302 and len(done)==128 and not pending&done
B=read(P['complete_binding_supplement']);L=read(P['local_debt_lifecycle']);oldL=read(S['local_debt_lifecycle'])
assert pairs(B['rows'])==pending and len(B['rows'])==2302
assert L['completed_bindings'][:128]==oldL['completed_bindings'] and L['completed_bindings'][128:]==additions
assert pairs(L['completed_bindings'])==done|closed and not done&closed and closed<=pending
assert L['all_broad_original_parents_pending']and L['new_exact_local_discharges']==additions
successor_pending=pending-closed
CI=read(B['context_inventory']);oldCI=read(I['complete_inputs']['complete_context_inventory']);assert CI==oldCI
positions=defaultdict(list)
for i,r in enumerate(CI['contexts']):positions[r['commitment_id'],r['facet_id']].append(i)
active={i for p in pending for i in positions[p]};completed={i for p in done for i in positions[p]}
assert len(active)==5171 and len(completed)==182 and active|completed==set(range(5353))and not active&completed
new_contexts={i for p in closed for i in positions[p]};assert new_contexts=={5315,5334,5340}
assert len(active-new_contexts)==5168 and len(completed|new_contexts)==185
oldB=read(I['complete_inputs']['complete_receiver_coverage']);oldby={(r['commitment_id'],r['facet_id']):r for r in oldB['rows']}
joins=0;variants=set()
for r in B['rows']:
    p=r['commitment_id'],r['facet_id'];prior=oldby[p]
    assert r['all_context_indices']==positions[p]
    assert r['original_question']==prior['original_question']and r['original_completion_test']==prior['original_completion_test']
    vr=r['receiver_local_argument']['literal_variant_adjudication'];v=resolve(vr);pv=resolve(prior['receiver_local_argument']['literal_variant_adjudication']);variants.add(vr['json_pointer'])
    assert v['literal_question']==r['original_question']and v['literal_completion_test']==r['original_completion_test']
    assert v['exact_remaining_literal_clauses']==pv['exact_remaining_literal_clauses']
    assert v['complete_literal_question_answered']==(p in closed) and r['facet_closed']==(p in closed) and not r['broader_parent_closed']
    assert r['receiver_local_argument']['full_original_predicate_supplied']==(p in closed)
    if p in closed:assert r['exact_literal_completion'] in additions and r['current_residual']['exact_missing_original_operands']==[]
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
assert F['additional_source_followups'][:59]==oldF['additional_source_followups']and len(F['additional_source_followups'])==60
SC=read(P['source_consumer_probes'])['rows'];oldSC=read(I['complete_inputs']['complete_source_consumer_probes'])['rows']
assert len(skeys(SC))==len(SC)==341 and len(skeys(oldSC))==339
assert skeys(SC)-skeys(oldSC)=={('supplemental','bms2-1802.03261v2-actual-root-PD',n)for n in (26,27)}
for r in SC:
    assert not r['original_source_predicate_closed']
    assert resolve(r['current_root_record'])==by[r['consumer_test_ordinal']]
DISC=read(P['new_discovery_handoff'])['questions'];oldDISC=read(I['complete_inputs']['complete_discovery_handoff'])['questions'];db={d['id']:d for d in DISC}
assert len(db)==len(DISC)==493 and len(oldDISC)==455
for r in oldDISC:assert db[r['id']]['tests']==r['tests']
inherited={(d['id'],n)for d in oldDISC for n in d['tests']};assert len(inherited)==2341
IC=read(P['inherited_discovery_complete_consumers'])['rows'];assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in IC}==inherited
for r in IC:
    assert resolve(r['current_selected_record'])==by[r['consumer_test_ordinal']]and not r['whole_parent_closed']
    resolve(r['exact_inherited_consumer_question']);resolve(r['primary_substantive_consumer_pass'])
T=read(P['successor_test_portfolio']);assert T['successor_campaign']==408 and not T['successor_opened']and len(T['tests'])==89
bindings=set();discovery_pairs=set();source_pairs=set()
for t in T['tests']:
    n=t['ordinal'];r=by[n];assert resolve(t['current_scoped_input_ref'])==r
    assert t['current_exact_residuals']==[r['remaining_operand']]and t['next_exact_test']==r['next_exact_test']and t['actual_receiver']==r['actual_receiver']
    assert t['completed_results_are_inputs']and not t['replay_completed_proofs_as_new_work']and not t['whole_binding_coverage_from_this_test_alone']
    for ref in t['complete_literal_binding_obligations']:
        b=resolve(ref);bindings.add((b['commitment_id'],b['facet_id']))
    discovery_pairs.update((d['id'],n)for d in t['additional_discovery_questions'])
    source_pairs.update((s['source_kind'],s['source_id'],n)for s in t['source_specific_consumer_followups'])
assert bindings==successor_pending and discovery_pairs=={(d['id'],n)for d in DISC for n in d['tests']}and len(discovery_pairs)==sum(len(d['tests'])for d in DISC)
assert source_pairs==skeys(SC)

DQ=read(P['new_discovery_misbinding_qualification']);assert DQ['automatic_promotions']==0
assert 't407-integral-indexed-DPP-ring-order' in json.dumps(DQ)
dpp=db['t407-integral-indexed-DPP-ring-order'];assert set(dpp['tests'])=={56,61,72,75}
assert 'DPP' in json.dumps(dpp) and '72' in json.dumps(dpp)
assert len(discovery_pairs)==2529

out=dict(schema='Theory407IndependentExactBindingReview-v1',status='PASS-ADVISORY',independent_of_primary=True,automatic_promotions=0,recommendation='ACCEPT-EXACT-LITERAL-BINDINGS',accepted_bindings=additions,literal_questions=A['literal_questions'],bindings=additions,record_ids=sorted({r['id']for r in C if r['ordinal']in(78,83,88,89)}),new_producers=[pin(H+'marking/service-candidate-v1.json')],new_whole_binding_closures=3,broad_parent_closures=0,old_completed_inputs=128,total_completed_inputs=131,pending_bindings=2299,broad_parents_pending=63,pending_facets=562,all_historical_contexts=5353,active_contexts=5168,completed_contexts=185,actual_context_count_derivation=dict(historical_bindings=2430,historical_contexts=5353,inherited_completed_bindings=128,inherited_completed_contexts=182,new_completed_bindings=3,new_completed_contexts=3,opening_investigated_bindings=2302,opening_investigated_contexts=5171,successor_active_contexts=5168,successor_completed_bindings=131,successor_completed_contexts=185,successor_pending_bindings=2299,successor_pending_facets=562),opening_operative_view=S['operative_binding_view'],selected_records=pin(SEL),exact_local_completion_recommendation=pin(OUT+'complete-class-predicate-review-v1.json'),root_completion_admission=P['binding_completion_admission'],continuity_advisory=pin(PREF),full_coverage=P['complete_binding_supplement'],lifecycle=P['local_debt_lifecycle'],successor_portfolio=P['successor_test_portfolio'],all2302_literal_completion_variants_match_their_rows=True,literal_variants=602,all2302_global_context_index_sets_independently_reconstructed=True,completed_prefix_exactly_preserved=True,all_pending_rows_have_actual_current_producer=True,producer_joins_checked=joins,crosslane_original_producer_rows_reviewed=len(cross),crosslane_primary_counts=dict(counts),source_actions_exact_prefix=46,supplemental_source_prefix=59,new_supplemental_sources=1,current_sources=106,source_consumer_prefix=339,current_source_consumers=341,inherited_discovery_groups=455,inherited_discovery_consumer_pairs=2341,current_discovery_groups=493,current_discovery_consumer_pairs=len(discovery_pairs),do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,scientific_adjudication='Both original rank4 sectors and the fixed original134 rational Hodge40 equation constructor are completed local inputs. Compact index5 and explicit NS overlattice index720 columns, integral generation, family transport and historical common Hensel embedding remain distinct open questions; coverage joins supply no broad compound closure.',review_scope='Independent exact comparison of every literal question/completion predicate, all global context indices, completed prefix, current qualified producer joins, inherited source/discovery pairs and all89 successor clauses; not2302 independent mathematical experiments.',public_activation_claimed=False,remote_state_claimed=False,review_evidence=[pin(OUT+'evidence-review-v1.json'),pin(OUT+'current-selection-review-v1.json')])
out['previous_review']=pin(OUT+'local-binding-review-v1.json')
out['new_discovery_misbinding_qualification']=P['new_discovery_misbinding_qualification']
out['qualified_DPP_all_four_consumers_preserved']=True
freeze('local-binding-review-v2.json',out)
print(json.dumps(dict(status='PASS-ADVISORY',pending_bindings=2299,completed=131,contexts=5353,producer_joins=joins,sources=106,source_pairs=341,discovery_pairs=len(discovery_pairs))))
