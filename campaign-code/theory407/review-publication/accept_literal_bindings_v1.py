"""Exact independent local completion admission; no authoritative state writes."""
from audit_support_v1 import *
from collections import defaultdict
C=read(H+'binding-completion-candidates-v1.json');S=read(H+'execution-scope-v1.json');L=read(C['literal_questions']);selected=read(C['selected_records'])['records'];byid={r['id']:r for r in selected}
assert C['opening_operative_view']==S['operative_binding_view']
for ref in refs(C):check(ref)
for ref in refs(L):check(ref)
accepted=C['completed_bindings'];assert len(accepted)==3
for row, literal in zip(accepted,L['rows']):
 original=resolve(literal['original_literal_ref']);mapping=resolve(literal['original_mapping'])
 assert literal['literal_facet_question']==original['question'] and literal['literal_completion_test']==original['bounded_completion_predicate'] and literal['guards']==original['hostile_controls']
 assert literal['commitment_id'] in original['parent_ids']
 for k in ['commitment_id','facet_id','binding_index','all_context_indices']:assert literal[k]==mapping[k]
 for k,lk in [('commitment_id','commitment_id'),('facet_id','facet_id'),('literal_facet_question','literal_facet_question'),('literal_completion_test','literal_completion_test'),('literal_guards','guards')]:assert row[k]==literal[lk]
 assert row['all_historical_context_indices']==literal['all_context_indices']
 assert row['record_ids']==['t407-original134-rational-cycle-equations'] and byid[row['record_ids'][0]]['ordinal']==89
 assert row['full_literal_predicate_proved']is True and row['full_parent_closed']is False
 assert row['proof_evidence'] and row['dependency_evidence'] and row['reopening_conditions']
V=read(C['opening_operative_view']);old={tuple(x)for x in V['completed_local_pairs']};pending={tuple(x)for x in V['operative_pairs']};closed={(r['commitment_id'],r['facet_id'])for r in accepted};historical={tuple(x)for x in V['all_historical_pairs']}
assert len(old)==128 and len(pending)==2302 and closed<=pending and len(closed)==3 and old|pending==historical and not old&pending
I=read(D+'opening-inventory/inventory-v1.json');contexts=read(I['complete_inputs']['complete_context_inventory'])['contexts'];positions=defaultdict(list)
for i,r in enumerate(contexts):positions[r['commitment_id'],r['facet_id']].append(i)
newcontexts={i for k in closed for i in positions[k]};assert newcontexts=={5315,5334,5340}
active={i for k in pending-closed for i in positions[k]};complete={i for k in old|closed for i in positions[k]}
assert len(active)==5168 and len(complete)==185 and active|complete==set(range(5353))and not active&complete
result=dict(schema='Theory407IndependentExactBindingReview-v1',status='PASS-ADVISORY',recommendation='ACCEPT-EXACT-LITERAL-BINDINGS',independent_of_primary=True,automatic_promotions=0,selected_records=C['selected_records'],opening_operative_view=C['opening_operative_view'],literal_questions=C['literal_questions'],accepted_bindings=accepted,bindings=accepted,new_whole_binding_closures=3,broad_parent_closures=0,old_completed_inputs=128,total_completed_inputs=131,pending_bindings=2299,pending_facets=562,broad_parents_pending=63,all_historical_contexts=5353,active_contexts=5168,completed_contexts=185,completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,semantic_review=pin(OUT+'complete-class-predicate-review-v1.json'),candidate_binding_rows=pin(H+'binding-completion-candidates-v1.json'),current_selection_review=pin(OUT+'current-selection-review-v1.json'),original_discussion_and_mapping_independently_compared=True,all_literal_guards_and_completion_predicates_unchanged=True,exact_context_partition_independently_reconstructed=True,mathematical_result_count=1,historical_binding_owner_count=3,actual_context_count_derivation=dict(historical_bindings=len(historical),historical_contexts=5353,inherited_completed_bindings=128,inherited_completed_contexts=182,new_completed_bindings=3,new_completed_contexts=3,opening_investigated_bindings=2302,opening_investigated_contexts=5171,successor_active_contexts=5168,successor_completed_bindings=131,successor_completed_contexts=185,successor_pending_bindings=2299,successor_pending_facets=562),public_activation_claimed=False,remote_state_claimed=False,review_scope='Exact original predicate, hostile guard, current producer and dependency review for three bindings of one fixed rational Hodge40 class-portfolio result. Complete remaining-binding/source/discovery conservation is a subsequent independent review.',no_general_Hodge_or_integral_or_family_claim=True)
freeze('local-binding-review-v1.json',result)
print(json.dumps(dict(status='PASS-ADVISORY',accepted=3,pending=2299,completed=131,pins=len(checked))))
