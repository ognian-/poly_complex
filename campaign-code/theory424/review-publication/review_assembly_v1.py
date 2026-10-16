#!/usr/bin/env python3
"""Independent value-conservation audit, not authored assembly/self-check reuse."""
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import argparse,json,gzip
R=Path(__file__).resolve().parents[3];H=Path(__file__).resolve().parent;D='campaign-code/theory424/'
cache={};pins={};states={}
def pin(p):
 p=p['path']if isinstance(p,dict)else p
 if p not in pins:
  path=R/p;b=path.read_bytes();s=path.stat();states[p]=(s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns);pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return pins[p]
def read(p):
 if isinstance(p,dict):assert pin(p)=={k:p[k]for k in ('path','bytes','sha256')},p;p=p['path']
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def resolve(ref):
 x=read(ref['manifest'])
 for k in ref['json_pointer'].split('/')[1:]:x=x[int(k)]if isinstance(x,list)else x[k.replace('~1','/').replace('~0','~')]
 return x
def pair(row):return row['commitment_id'],row['facet_id']
def skey(row):
 sid=row.get('source_id',row.get('id'));return ('literal',int(sid))if type(sid)is int or str(sid).isdecimal()else('supplemental',sid)
def save(name,j):
 p=H/name;assert not p.exists();p.write_text(json.dumps(j,indent=2,sort_keys=True)+'\n');return pin(str(p.relative_to(R)))
def dictionaries(x):
 if isinstance(x,dict):
  yield x
  for y in x.values():yield from dictionaries(y)
 elif isinstance(x,list):
  for y in x:yield from dictionaries(y)
pkt=D+'review-continuity/advisory-packet-v2.json';p=read(pkt)
assert p['status']=='PASS-ADVISORY' and p['root_adjudicated']is False and p['automatic_promotions']==0
selected=read(p['root_selected'])['records'];assert [r['ordinal']for r in selected]==list(range(1,90))
I=read(D+'root/opening/inventory-v1.json');IN=I['complete_inputs'];S=read(D+'root/execution-scope-v1.json')
oldB=read(IN['complete_binding_handoff'])['rows'];oldT=read(IN['complete_receiver_routing'])['rows'];oldV=read(IN['complete_literal_variants'])['rows'];ctx=read(IN['complete_context_inventory'])['contexts'];opening=read(IN['operative_binding_view'])
contexts=defaultdict(list)
for i,c in enumerate(ctx):contexts[pair(c)].append(i)
oldby={pair(b):b for b in oldB};op={tuple(v)for v in opening['operative_pairs']};assert op==set(oldby)
coverage=read(p['complete_binding_supplement']);B=coverage['rows'];by={pair(b):b for b in B};assert len(by)==len(B)==len(op)==2272 and set(by)==op
checks=0
for i,b in enumerate(B):
 original=oldby[pair(b)]
 for field in ('original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','literal_question_and_guard_input','registered_required_producer','query_sha256'):
  if field in original:assert b[field]==original[field],(pair(b),field)
 assert b['all_context_indices']==contexts[pair(b)] and b['current_array_index']==i
 assert b['facet_closed']is False and b['full_parent_closed']is False and b['broader_parent_closed']is False and b['prospective_attempt_accepted']is False
 assert b['current_binding_status']=='pending-original-interface' and b['successor_pending']is True
 assert resolve(b['historical_binding'])==original
 for q in b['all_current_receiver_views']:assert pair(resolve(q['actual_pass']))==pair(b);checks+=1
 assert pair(resolve(b['actual_primary_receiver_pass']))==pair(b)
 ns=b['current_changed_producer_test_ordinals'];assert [resolve(r)['ordinal']for r in b['current_qualified_producers']]==ns
 for n,ref in zip(ns,b['current_completed_scoped_inputs']):assert resolve(ref)==selected[n-1]['statement']
 for n,ref in zip(ns,b['exact_current_missing_interfaces']):assert resolve(ref)==selected[n-1]['remaining_operand']
assert sum(len(b['all_context_indices'])for b in B)==5067
T=read(p['literal_routing_repair'])['rows'];PB=read(p['successor_pending_binding_handoff'])['rows'];assert len(T)==len(PB)==2272
for i,(b,t)in enumerate(zip(PB,T)):
 assert pair(b)==pair(t)==pair(B[t['full_coverage_array_index']]) and b['current_array_index']==t['current_array_index']==i
 assert resolve(b['full_current_coverage'])==by[pair(b)]
 assert b['current_changed_producer_test_ordinals']==t['current_changed_producer_test_ordinals']
 assert t['current_changed_producer_test_ordinals']==oldT[b['inherited_array_index']]['current_changed_producer_test_ordinals']
V=read(p['literal_variant_adjudications'])['rows'];assert len(V)==len(oldV)==601
for v,old in zip(V,oldV):
 for k in ('facet_id','literal_question','literal_completion_test','inherited_completed_literal_clauses','exact_remaining_literal_clauses','complete_literal_question_answered'):
  if k in old:assert v[k]==old[k]
 assert resolve(v['inherited_full_variant'])==old and v['exact_original_predicate_unchanged']is True
life=read(p['local_debt_lifecycle']);oldlife=read(S['local_debt_lifecycle'])
assert life['completed_bindings']==oldlife['completed_bindings'] and len(life['completed_bindings'])==158
assert life['new_whole_binding_closures']==0 and life['new_exact_local_discharges']==[] and len(life['new_completed_scoped_clauses'])==89
portfolio=read(p['successor_test_portfolio']);tests=portfolio['tests'];oldtests=read(IN['successor_test_portfolio'])['tests']
assert portfolio['successor_campaign']==425 and portfolio['successor_opened']is False and portfolio['root_adjudicated']is False
assert portfolio['completed_literal_inputs']==life['completed_bindings'] and [t['ordinal']for t in tests]==list(range(1,90))
for t,old,s in zip(tests,oldtests,selected):
 assert t['consumes_record_ids']==[s['id']] and t['next_exact_test']==s['next_exact_test'] and t['actual_receiver']==s['actual_receiver']
 assert resolve(t['current_scoped_input_ref'])==s
 assert t['mandatory_typed_result_consumer_annotations']==old.get('mandatory_typed_result_consumer_annotations',[])
sources=read(p['source_followups']);oldsrc=read(IN['source_followups'])
assert sources['source_actions']==oldsrc['source_actions'] and sources['additional_source_followups'][:len(oldsrc['additional_source_followups'])]==oldsrc['additional_source_followups']
source_ids={('literal',s['source_action_ordinal'])for s in sources['source_actions']}|{('supplemental',s['id'])for s in sources['additional_source_followups']}
assert len(source_ids)==len(sources['source_actions'])+len(sources['additional_source_followups'])==195
sr=read(p['source_consumer_probes'])['rows'];osr=read(IN['source_consumer_probes'])['rows'];spairs={(*skey(r),r['consumer_test_ordinal'])for r in sr};ospairs={(*skey(r),r['consumer_test_ordinal'])for r in osr}
assert len(spairs)==len(sr)==1466 and ospairs<=spairs and {skey(r)for r in sr}==source_ids
for t in tests:
 assert {(r['source_kind'],r['source_id'],t['ordinal'])for r in t['source_specific_consumer_followups']}=={s for s in spairs if s[2]==t['ordinal']}
old_dis=read(IN['new_discovery_handoff'])['questions'];dis=read(p['new_discovery_handoff'])['questions'];dby={d['id']:d for d in dis};assert len(dby)==len(dis)==1219
for d in old_dis:
 now=dby[d['id']];assert resolve(now['historical_discovery'])==d and set(d['tests'])<=set(now['tests'])
 for n in d['tests']:assert resolve(now['declared_primary_next_questions_by_consumer'][str(n)]['exact_inherited_consumer_question'])==d['declared_primary_next_questions_by_consumer'][str(n)]
dpairs={(d['id'],n)for d in dis for n in d['tests']};assert len(dpairs)==sum(len(d['tests'])for d in dis)==7041
for d in dis:
 assert d['mandatory_successor_consumers']is True and set(d['declared_primary_next_questions_by_consumer'])=={str(n)for n in d['tests']}
for t in tests:
 assert {r['id']for r in t['additional_discovery_questions']}=={d for d,n in dpairs if n==t['ordinal']}
 for item in t['additional_discovery_questions']:assert resolve(item['question'])==dby[item['id']]
inherited=read(p['inherited_discovery_complete_consumers'])['rows'];oldpairs={(d['id'],n)for d in old_dis for n in d['tests']}
assert len(inherited)==len(oldpairs)==6687 and {(r['discovery_id'],r['consumer_test_ordinal'])for r in inherited}==oldpairs
for r in inherited:
 for ref in r['all_primary_consumer_views']:
  z=resolve(ref);assert z.get('discovery_id',z.get('question_id'))==r['discovery_id'] and z['consumer_test_ordinal']==r['consumer_test_ordinal'];checks+=1
Q=read(IN['discussion_supplement'])['commitments'];qpairs={(q['persistent_question_id'],n)for q in Q for n in q['consumer_test_ordinals']};discuss=read(p['mandatory_discussion_consumers'])['rows']
assert len(qpairs)==len(discuss)==54 and {(q['persistent_question_id'],q['consumer_test_ordinal'])for q in discuss}==qpairs
for r in discuss:
 old=resolve(r['full_original_question']);assert old['persistent_question_id']==r['persistent_question_id'] and r['full_original_success_predicate']==old['success_predicate'] and r['persistent_question_closed']is False
 assert resolve(r['current_qualified_producer'])==selected[r['consumer_test_ordinal']-1]
 for ref in r['actual_current_consumer_passes']:assert resolve(ref)['consumer_test_ordinal']==r['consumer_test_ordinal'];checks+=1
for t in tests:assert {(resolve(ref)['persistent_question_id'],resolve(ref)['consumer_test_ordinal'])for ref in t['mandatory_discussion_consumer_followups']}=={q for q in qpairs if q[1]==t['ordinal']}
residual=read(p['residual_decisions'])['residual_targets'];assert set(residual)=={s['id']for s in selected}
covered=set()
for rid,r in residual.items():
 assert not r['new_pending_records'] and r['full_parent_closed']is False
 for b in r['existing_bindings']+r['cross_line_guard_bindings']:
  assert pair(b)in op;covered.add(pair(b));z=resolve(b['current_receiver_pass']);assert pair(z)==pair(b) and z['facet_closed']is False
assert covered==op
parents=read(p['current_parent_passes'])['parents'];assert {q['commitment_id']for q in parents}=={q['commitment_id']for q in S['questions']} and len(parents)==63
whole=read(p['independent_whole_binding_review']);assert {pair(r)for r in whole['rows']}==op and whole['exact_selected']==p['root_selected']
# Every common current view must carry operative completed-clause and original-interface precedence.
qual_count=0
for doc in (coverage,portfolio,read(p['new_discovery_handoff']),read(p['source_consumer_probes']),read(p['literal_routing_repair'])):
 for q in dictionaries(doc):
  if 'current_root_selected'in q:
   assert q['current_root_selected']==p['root_selected'] and q['current_residual_semantics']==p['current_residual_semantics']
   assert q['completed_same_operands_supersede_stale_missing_prose_globally']is True and q['original_predicate_and_unprovided_original_interface_retained']is True;qual_count+=1
# Physical outputs and directly named manifest roles are independently hash checked.
for row in dictionaries(p):
 if {'path','bytes','sha256'}<=row.keys():assert pin(row)=={k:row[k]for k in ('path','bytes','sha256')};assert row['bytes']<100000000
for name,state in states.items():
 s=(R/name).stat();assert (s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)==state,('Changed during review',name)
facts=dict(selected_records=len(selected),original_pending_bindings=len(op),pending_facets=len({f for c,f in op}),pending_parents=63,original_contexts=len(ctx),active_contexts=5067,completed_contexts=286,completed_input_prefix=158,original_literal_variants=len(V),successor_tests=len(tests),successor_campaign=425,successor_opened=False,source_identities=len(source_ids),source_consumer_pairs=len(spairs),source_added_identities=11,source_added_consumer_pairs=len(spairs-ospairs),discovery_identities=len(dis),discovery_consumer_pairs=len(dpairs),discovery_added_identities=len(dis)-len(old_dis),discovery_added_consumer_pairs=len(dpairs-oldpairs),discussion_questions=len(Q),discussion_consumer_pairs=len(qpairs),actual_receiver_pass_identity_checks=checks,current_operative_qualified_views=qual_count,new_whole_binding_closures=0)
r=dict(schema='Theory424IndependentPublicationAssemblyValidation-v1',status='PASS-ADVISORY',continuity_advisory=pin(pkt),selected_records=p['root_selected'],opening_operative_view=IN['operative_binding_view'],independent_of_primary=True,independent_of_continuity_assembly=True,root_adjudicated=False,facts=facts,all_original_literal_fields_exact=True,all_source_discovery_discussion_pairs_preserved=True,completed_prefix_exactly_preserved=True,all_read_files_below_decimal100MB=all(ref['bytes']<100000000 for ref in pins.values()),direct_dependency_pins=list(pins.values()),scope='Exact value and pin conservation, receiver qualification and full successor consumer coverage. No independent reproof or independent experiment per copied consumer.',new_proof_credit=0,source_implementation_credit=0,automatic_promotions=0,authoritative_paths_written=[],implementation=pin(str(Path(__file__).relative_to(R))))
rref=save('independent-assembly-validation-v1.json',r)
advisory=save('advisory-packet-v1.json',dict(schema='Theory424IndependentPublicationReviewPacket-v1',status='PASS-ADVISORY',reviewed_packet=pin(pkt),selected_records=p['root_selected'],counts=facts,assembly_validation=rref,exact_binding_review=p['local_binding_review'],adapter_review=pin(D+'review-publication/independent-adapter-review-v1.json'),ledger_review=pin(D+'review-publication/independent-ledger-review-initial-v1.json'),root_adjudicated=False,independent_of_primary=True,automatic_promotions=0,source_implementation_credit=0,final_public_frontend_review_separate=True,post424_ledger_audit_pending=True))
print(json.dumps(dict(status='PASS-ADVISORY',validation=rref,packet=advisory,facts=facts)))
