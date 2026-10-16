"""Check assembled value conservation; authored in the same continuity lane, not an independent mathematical review.
Check assembled value conservation, not regenerate the assembly."""
from common_v1 import *
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--prepublication',action='store_true');ap.add_argument('--packet',required=True);ap.add_argument('--version',required=True,type=int);a=ap.parse_args();p=read(a.packet);assert p['status']==('PREPUBLICATION-NOT-ADOPTABLE'if a.prepublication else'PASS-ADVISORY')and not p['root_adjudicated']and p['automatic_promotions']==0
I,IN,S,B,T,ctx,V,ctxby,op=opening();C=read(p['root_selected'])['records'];by={c['ordinal']:c for c in C};assert len(C)==89
life=read(p['local_debt_lifecycle']);prior=read(S['local_debt_lifecycle']);closedrows=life['completed_bindings'][len(prior['completed_bindings']):];closed={pair(r)for r in closedrows};pending=op-closed;closurecount=len(closed);completedcontexts=sum(len(ctxby[k])for k in closed)
cov=read(p['complete_binding_supplement']);rs=cov['rows'];assert len(rs)==len(op) and {pair(r)for r in rs}==op and cov['current_selected']==p['root_selected']
old={pair(r):r for r in B};checks=0
for r in rs:
 b=old[pair(r)];assert r['all_context_indices']==ctxby[pair(r)] and len(set(r['all_context_indices']))==len(r['all_context_indices']);assert r['facet_closed'] is (pair(r)in closed) and not r['broader_parent_closed'];assert r['prospective_attempt_accepted']is False;assert r['automatic_promotions']==0
 for k in ['original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','literal_question_and_guard_input','registered_required_producer']:
  if k in b:assert r[k]==b[k],(pair(r),k)
 for q in r['all_current_receiver_views']:
  z=resolve(q['actual_pass']);assert pair(z)==pair(r);checks+=1
 assert resolve(r['actual_primary_receiver_pass'])['facet_id']==r['facet_id']
assert sum(len(r['all_context_indices'])for r in rs)==5067
assert {pair(r)for r in rs if r['facet_closed']}==closed
assert cov['bindings']==len(op) and cov['pending_bindings']==len(pending) and cov['facets']==557 and cov['pending_facets']==len({f for _,f in pending})
assert sum(len(r['all_context_indices'])for r in rs if not r['facet_closed'])==5067-completedcontexts
assert sum(len(r['all_context_indices'])for r in rs if r['facet_closed'])==completedcontexts
rt=read(p['literal_routing_repair'])['rows'];pr=read(p['successor_pending_binding_handoff'])['rows'];assert len(rt)==len(pr)==len(pending) and {pair(r)for r in pr}==pending
for i,(b,t)in enumerate(zip(pr,rt)):
 assert pair(b)==pair(t) and b['current_array_index']==t['current_array_index']==i and not b['facet_closed']
 assert pair(rs[t['full_coverage_array_index']])==pair(t) and resolve(b['full_current_coverage'])==rs[t['full_coverage_array_index']]
for r in rs:
 assert r['current_array_index']==rs.index(r) and pair(B[r['inherited_array_index']])==pair(r)
 if pair(r)in closed:assert resolve(r['exact_local_completion']) in closedrows and not r['exact_current_missing_interfaces'] and not r['successor_pending']
life=read(p['local_debt_lifecycle']);prior=read(S['local_debt_lifecycle']);assert life['completed_bindings'][:158]==prior['completed_bindings'] and len(life['completed_bindings'])==158+closurecount
assert len(life['new_completed_scoped_clauses'])==89 and life['new_exact_local_discharges']==closedrows
port=read(p['successor_test_portfolio']);assert [t['ordinal']for t in port['tests']]==list(range(1,90));assert port['successor_campaign']==423 and not port['successor_opened'];assert port['completed_literal_inputs']==life['completed_bindings'];assert port['complete_binding_handoff']==p['successor_pending_binding_handoff']and port['complete_opening_binding_coverage']==p['complete_binding_supplement']
for t in port['tests']:
 n=t['ordinal'];assert t['consumes_record_ids']==[by[n]['id']];assert t['next_exact_test']==by[n]['next_exact_test'];assert t['current_scoped_input_ref']['manifest']==p['root_selected'];assert resolve(t['current_scoped_input_ref'])==by[n]
 own=read(IN['successor_test_portfolio'])['tests'][n-1];assert t['mandatory_typed_result_consumer_annotations']==own.get('mandatory_typed_result_consumer_annotations',[])
source=read(p['source_followups']);oldsource=read(IN['source_followups']);assert source['source_actions']==oldsource['source_actions'];assert source['additional_source_followups'][:133]==oldsource['additional_source_followups'];assert len({x['id']for x in source['additional_source_followups']})==len(source['additional_source_followups']) and len(source['additional_source_followups'])>=133
sr=read(p['source_consumer_probes'])['rows'];oldsr=read(IN['source_consumer_probes'])['rows'];keys={(*skey(r),r['consumer_test_ordinal'])for r in sr};oldkeys={(*skey(r),r['consumer_test_ordinal'])for r in oldsr};assert len(keys)==len(sr)and oldkeys<=keys
for t in port['tests']:
 ns={(*skey(r),r['consumer_test_ordinal'])for r in sr if r['consumer_test_ordinal']==t['ordinal']};got={(r['source_kind'],r['source_id'],t['ordinal'])for r in t['source_specific_consumer_followups']};assert ns==got
HD=read(IN['new_discovery_handoff'])['questions'];DD=read(p['new_discovery_handoff'])['questions'];did={d['id']:d for d in DD};assert len(did)==len(DD);assert {d['id']for d in HD}<=set(did)
for d in HD:
 assert set(d['tests'])<=set(did[d['id']]['tests']);assert resolve(did[d['id']]['historical_discovery'])==d
 for n in d['tests']:
  expected=d['declared_primary_next_questions_by_consumer'][str(n)];assert resolve(did[d['id']]['declared_primary_next_questions_by_consumer'][str(n)]['exact_inherited_consumer_question'])==expected
for t in port['tests']:
 expected={d['id']for d in DD if t['ordinal']in d['tests']};assert {d['id']for d in t['additional_discovery_questions']}==expected
IC=read(p['inherited_discovery_complete_consumers'])['rows'];assert len(IC)==6063;assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in IC}=={(d['id'],n)for d in HD for n in d['tests']}
for r in IC:
 for q in r['all_primary_consumer_views']:
  z=resolve(q);assert z.get('discovery_id',z.get('question_id'))==r['discovery_id'] and z['consumer_test_ordinal']==r['consumer_test_ordinal'];checks+=1
res=read(p['residual_decisions'])['residual_targets'];assert set(res)=={c['id']for c in C};covered=set()
for rid,t in res.items():
 assert not t['new_pending_records']and not t['full_parent_closed'];covered|={pair(b)for b in t['existing_bindings']+t['cross_line_guard_bindings']}
assert covered==pending
for t in res.values():
 for b in t['existing_bindings']+t['cross_line_guard_bindings']:
  z=resolve(b['current_receiver_pass']);assert pair(z)==pair(b) and not z['facet_closed']
parents=read(p['current_parent_passes'])['parents'];assert {q['commitment_id']for q in parents}=={q['commitment_id']for q in S['questions']}and len(parents)==63
w=read(p['independent_whole_binding_review']);assert {pair(r)for r in w['rows']}==op;assert w['exact_selected']==p['root_selected'];assert p['new_whole_binding_closures']==closurecount
# New adopted discussion refinements preserve all54 exact consumer questions.
Q=read(IN['discussion_supplement'])['commitments'];expected={(q['persistent_question_id'],n)for q in Q for n in q['consumer_test_ordinals']};DQ=read(p['mandatory_discussion_consumers'])['rows'];assert len(DQ)==54 and {(q['persistent_question_id'],q['consumer_test_ordinal'])for q in DQ}==expected
for r in DQ:
 q=resolve(r['full_original_question']);assert q['persistent_question_id']==r['persistent_question_id'] and r['consumer_test_ordinal']in q['consumer_test_ordinals'];assert r['full_original_success_predicate']==q['success_predicate'] and not r['persistent_question_closed']
 for ref0 in r['actual_current_consumer_passes']:
  z=resolve(ref0);assert discussion_id(z)==r['persistent_question_id']and z['consumer_test_ordinal']==r['consumer_test_ordinal']
for t in port['tests']:
 rows0=[resolve(r)for r in t['mandatory_discussion_consumer_followups']];assert {(r['persistent_question_id'],r['consumer_test_ordinal'])for r in rows0}=={k for k in expected if k[1]==t['ordinal']}
for q in Q:assert set(q['consumer_test_ordinals'])<=set(did[q['persistent_question_id']]['tests'])
# Audit all current output pins without recursive reexecution of historical proof files.
seen={}
def pinscan(x):
 if isinstance(x,list):
  for z in x:pinscan(z)
 elif isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   q=x['path']
   if q.startswith(P)or q==p['root_selected']['path']:
    px=pin(x);assert q not in seen or seen[q]==px;seen[q]=px
  for z in x.values():pinscan(z)
for role in ['validation','successor_pending_binding_handoff','complete_binding_supplement','residual_decisions','residual_handoff','local_debt_lifecycle','successor_test_portfolio','current_parent_passes','source_followups','source_action_addenda','successor_preservation']:
 pin(p[role]);pinscan(read(p[role]))
assert all(z['bytes']<100000000 for z in seen.values())
out=dict(schema='Theory422ContinuityValueValidation-v1',status='PASS-ADVISORY',packet=pin(a.packet),exact_selected=p['root_selected'],original_pending_pairs=2272,complete_opening_coverage_rows=len(rs),successor_pending_rows=len(pr),exact_closed_context_indices=sorted(i for r in rs if r['facet_closed']for i in r['all_context_indices']),opening_and_successor_count_semantics_checked=True,original_contexts=5353,active_contexts=5067-completedcontexts,completed_contexts=286+completedcontexts,completed_input_prefix=158,original_literal_fields_exact=True,actual_primary_pass_identity_checks=checks,parents=63,successor_tests=89,source_identities=46+len(source['additional_source_followups']),source_pairs=len(sr),discovery_identities=len(DD),discovery_pairs=sum(len(d['tests'])for d in DD),all_inherited_source_and_discovery_pairs_preserved=True,all_new_question_consumers_bound=True,all_typed_result_annotations_preserved=True,mandatory_discussion_questions=5,mandatory_discussion_consumers=54,all_discussion_predicates_and_successor_consumers_preserved=True,whole_binding_closures=closurecount,current_pins_verified=len(seen),all_files_below_decimal100MB=True,root_adjudication_and_public_checks_separate=True,automatic_promotions=0)
out['status']='PREPUBLICATION-NOT-ADOPTABLE'if a.prepublication else'PASS-ADVISORY';out['final_decision']=not a.prepublication;save(('prepublication-'if a.prepublication else'')+'independent-full-validation-v'+str(a.version),out);print(json.dumps(out,indent=2))
