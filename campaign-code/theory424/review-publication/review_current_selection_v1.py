#!/usr/bin/env python3
"""Independent original/candidate/operative identity and no-closure review."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,gzip
R=Path(__file__).resolve().parents[3];H=Path(__file__).resolve().parent;D='campaign-code/theory424/'
cache={};pins={}
def pin(path):
 path=path['path'] if isinstance(path,dict) else path
 if path not in pins:
  b=(R/path).read_bytes();pins[path]=dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
 return pins[path]
def read(path):
 if isinstance(path,dict):assert pin(path)=={k:path[k]for k in ('path','bytes','sha256')};path=path['path']
 if path not in cache:
  b=(R/path).read_bytes();cache[path]=json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
 return cache[path]
def resolve(ref):
 x=read(ref['manifest'])
 for key in ref['json_pointer'].split('/')[1:]:x=x[int(key)]if isinstance(x,list)else x[key.replace('~1','/').replace('~0','~')]
 return x
def pair(row):return row['commitment_id'],row['facet_id']
def save(name,value):
 p=H/name;assert not p.exists();b=(json.dumps(value,indent=2,sort_keys=True)+'\n').encode();assert len(b)<100000000;p.write_bytes(b);return pin(str(p.relative_to(R)))
selected_path=D+'root/selected-records-input-v2.json';s=read(selected_path);rows=s['records'];selected=pin(selected_path)
assert s['root_adjudicated']is True and s['automatic_promotions']==0
assert [r['ordinal']for r in rows]==list(range(1,90)) and len({r['id']for r in rows})==89
qual=read(D+'root/receiver-qualifications-v1.json');over=read(D+'root/current-record-overrides-v2.json');overby={r['ordinal']:r for r in over['rows']}
changes=[];guards=0;reviews=set()
for r in rows:
 n=r['ordinal'];c=resolve(r['original_candidate']);old=resolve(r['current_receiver_ref']);test=resolve(r['opening_test_ref'])
 assert c['ordinal']==old['ordinal']==test['ordinal']==n
 for field in ('id','statement','actual_receiver','remaining_operand','next_exact_test'):
  assert r['original_candidate_'+field]==c[field],(n,field)
 assert r['original_candidate_guards']==c.get('guards',[]) and r['full_original_guards_ref']==r['original_candidate']
 assert r['inherited_receiver_description']==old['actual_receiver'] and r['consumes_record_ids']==[old['id']]
 assert r['id'].startswith('t424-') and r['root_adjudicated']is True and r['automatic_promotions']==0
 assert r['full_parent_closed']is False and r['full_original_predicate_closed']is False and r['original_completion_tests_pending']is True
 assert r['semantic_executable']is False and r['native_composable']is False and r['native_ports']==0
 assert r['remaining_operand'] and r['next_exact_test'] and r['actual_receiver']
 for q in qual['qualifications']:
  if n in q['consumer_test_ordinals']:
   assert q['id']in r['applied_root_qualification_ids'] and q['statement']in r['statement']
   assert set(q.get('guards',[]))<=set(r['guards']);guards+=len(q.get('guards',[]))
 if n in overby:
  assert overby[n]['original_candidate']==r['original_candidate'] and r['current_override']==pin(D+'root/current-record-overrides-v2.json')
  for field in ('id','actual_receiver','remaining_operand','next_exact_test'):
   if field in overby[n]['overrides']:assert r[field]==overby[n]['overrides'][field]
 for ref in r['independent_review_records']:
  assert ref['actual_review_depth_preserved']is True;resolve(ref);reviews.add(ref['manifest']['path'])
 for e in r['evidence']:assert pin(e)=={k:e[k]for k in ('path','bytes','sha256')}
 if r['id']!=c['id'] or r['actual_receiver']!=c['actual_receiver']:changes.append(dict(ordinal=n,original_id=c['id'],current_id=r['id'],original_receiver=c['actual_receiver'],current_receiver=r['actual_receiver']))
I=read(D+'root/opening/inventory-v1.json');inputs=I['complete_inputs'];opening=read(inputs['operative_binding_view']);B=read(inputs['complete_binding_handoff'])['rows'];T=read(inputs['complete_receiver_routing'])['rows'];V=read(inputs['complete_literal_variants'])['rows'];ctx=read(inputs['complete_context_inventory'])['contexts']
struct_path=D+'review-continuity/local-binding-structural-checks-v1.json.gz';struct=read(struct_path)
assert struct['current_selected']==selected and len(struct['rows'])==len(B)==2272
by_pair={pair(r):r for r in struct['rows']};assert len(by_pair)==2272
pending={tuple(x)for x in opening['operative_pairs']};completed={tuple(x)for x in opening['completed_local_pairs']};historical={tuple(x)for x in opening['all_historical_pairs']}
assert pending=={pair(r)for r in B}==set(by_pair) and not pending&completed and historical==pending|completed and len(completed)==158
comparisons=0
for i,(b,t)in enumerate(zip(B,T)):
 assert pair(b)==pair(t);r=by_pair[pair(b)]
 assert resolve(r['exact_original_predicate'])==b
 assert r['exact_question']==b['original_question'] and r['exact_completion_test']==b['original_completion_test']
 assert r['completion_decision']=='pending-original-interface' and r['automatic_promotions']==0
 producers=[resolve(ref)for ref in r['current_producers']]
 assert [p['ordinal']for p in producers]==t['current_changed_producer_test_ordinals']
 assert len(r['receiver_comparison'])==len(producers)
 for p,c in zip(producers,r['receiver_comparison']):
  assert c['ordinal']==p['ordinal'] and c['actual_receiver']==p['actual_receiver'] and c['completed_scoped_input']==p['statement']
  assert c['unprovided_interface']==p['remaining_operand'] and c['prospective_probe']==p['next_exact_test'] and c['guards']==p['guards'];comparisons+=1
assert len(V)==601 and len(ctx)==5353 and sum(pair(c)in pending for c in ctx)==5067
facts=dict(selected_records=89,original_pending_bindings=len(pending),pending_facets=len({f for c,f in pending}),pending_parents=len({c for c,f in pending}),original_literal_variants=len(V),original_contexts=len(ctx),active_contexts=sum(pair(c)in pending for c in ctx),completed_input_prefix=len(completed),current_producer_comparisons=comparisons)
selection_review=save('independent-selected-records-review-v1.json',dict(schema='Theory424IndependentSelectedRecordsReview-v1',status='PASS-ADVISORY',selected_records=selected,opening_operative_view=inputs['operative_binding_view'],facts=facts,original_candidate_and_inherited_receiver_fields_exact=True,explicit_current_identity_receiver_projections=changes,qualified_guards_checked=guards,named_review_packets=sorted(reviews),mathematical_authority_expanded=False,full_reproof_of_89_results=False,public_frontend_execution_pending=True,automatic_promotions=0,source_implementation_credit=0,implementation=pin(str(Path(__file__).relative_to(R)))))
reasonings=[
 dict(family='Integral marking and cycles',completed_operand='98 geometric cycles, symplectic cups and order-18 deck action',retained='Original 134/18/84, Work2 and de Rham comparisons; remaining order-144 actions and full49-by98 periods. Donor completeness does not identify the original consumer.'),
 dict(family='Rational octic monodromy and cycles',completed_operand='Rational rank900, T^8 fixed dimension13808, graph Smith form and signed cone cancellation',retained='Integral fourfold marking, original rank24 lattice and unrestricted Chow push/pull. A graph Smith form is not the fourfold Smith form, and T, T^8 and homogeneous mu8 differ.'),
 dict(family='Physical curl and entropy',completed_operand='Compatible nonpower four-jet and finite-entropy continuity',retained='An open interval, original12 endpoints and physical clock; continuity is not absolute continuity or the entropy-production identity.'),
 dict(family='CP heads and changed carriers',completed_operand='Minimal Stinespring dilations and amenable boundary/suspended receiver constructions',retained='Original cable trace/domain/ddstar intertwiners and equivariant normalized-state return. Dilation and changed carriers cannot silently become the original action.'),
 dict(family='Algebraic local and cubed loci',completed_operand='Same-W completed-stalk overlap map and candidate cubic divisibility',retained='Global cover, triple cocycles and Ext/semiregularity; original uncubed principal phases, complex place and multiplicities.'),
 dict(family='Runtime and trajectory',completed_operand='Three separately callable bounded checked services and finite symbolic route diagnostics',retained='Actual current public frontend checks remain separate; native AST semantics, original134/24 maps, physical iid/posterior and unrestricted constructions remain. Training ESS zero; no learned generalization.')]
local=save('independent-exact-binding-review-v1.json',dict(schema='Theory424IndependentExactBindingReview-v1',status='PASS-ADVISORY',independent_of_primary=True,independent_of_continuity_assembly=True,root_adjudicated=False,selected_records=selected,opening_operative_view=inputs['operative_binding_view'],original_literal_questions=inputs['complete_binding_handoff'],original_literal_variants=inputs['complete_literal_variants'],structural_proposal=pin(struct_path),selection_review=selection_review,reviewed_bindings=2272,reviewed_facets=557,accepted_bindings=[],bindings=[],record_ids=[],new_producers=[],new_whole_binding_closures=0,broad_parent_closures=0,pending_bindings=2272,old_completed_inputs=158,total_completed_inputs=158,recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,literal_decision_pending=False,final_review=True,whole_predicate_review_depth='Independent exact preservation and producer-interface comparison of every2272 row; bounded mathematical inspection of six families. No independent reproof of each mathematical result and no global impossibility claim. The accepted whole-binding set is empty.',receiver_local_reasons=reasonings,all_original_predicates_remain_pending=True,stale_historical_t403_flag='The three earlier public-source closures are absent from the actual424 pending set; no new closure credit is inferred.',automatic_promotions=0,source_implementation_credit=0))
print(json.dumps(dict(status='PASS-ADVISORY',selection_review=selection_review,local_binding_review=local,facts=facts)))
