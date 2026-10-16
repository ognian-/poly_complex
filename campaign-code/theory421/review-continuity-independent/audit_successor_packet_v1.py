"""Independent value conservation audit of final assembled Theory421 successor."""
from audit_inherited_joins_v3 import ROOT,D,BASE,read,pin,resolve,pair,sourcekey
import argparse,json
ap=argparse.ArgumentParser();ap.add_argument('--packet',required=True);a=ap.parse_args();p=read(a.packet)
assert p['status']=='PASS-ADVISORY' and p['automatic_promotions']==0 and p['root_adjudicated'] is False
I=read(BASE+'root/opening/inventory-v1.json');inp=I['complete_inputs'];old=read(inp['complete_binding_handoff'])['rows'];oldby={pair(x):x for x in old}
sel=read(p['root_selected']);assert sel['root_adjudicated'] and len(sel['records'])==89
lc=read(p['local_binding_review']);assert lc['selected_records']==p['root_selected'] and lc['accepted_bindings']==[] and lc['independent_of_primary'] and lc['final_review']
cov=read(p['complete_binding_supplement'])['rows'];pending=read(p['successor_pending_binding_handoff'])['rows'];routing=read(p['literal_routing_repair'])['rows']
assert len(cov)==len(pending)==len(routing)==2272 and {pair(r)for r in cov}==set(oldby)
fields=['original_question','original_completion_test','original_parent_question','original_parent_completion_test','original_question_ref','literal_question_and_guard_input','registered_required_producer']
for i,r in enumerate(cov):
 oldr=oldby[pair(r)];assert all(r[k]==oldr[k]for k in fields if k in oldr)
 assert r['all_context_indices']==oldr['all_context_indices']
 assert not r['facet_closed'] and not r['full_parent_closed'] and not r['broader_parent_closed'] and not r['prospective_attempt_accepted']
 assert r['exact_current_missing_interfaces']
 assert pair(resolve(r['actual_primary_receiver_pass']))==pair(r)
 for v in r['all_current_receiver_views']:assert pair(resolve(v['actual_pass']))==pair(r)
 for ref in r['current_qualified_producers']:assert ref['manifest']==p['root_selected'] and resolve(ref)in sel['records']
for i,(r,t)in enumerate(zip(pending,routing)):
 assert pair(r)==pair(t) and r['current_array_index']==t['current_array_index']==i
 assert resolve(r['full_current_coverage'])==cov[r['full_coverage_array_index']]
life=read(p['local_debt_lifecycle']);oldscope=read(BASE+'root/execution-scope-v1.json');oldlife=read(oldscope['local_debt_lifecycle'])
assert life['completed_bindings']==oldlife['completed_bindings'] and len(life['completed_bindings'])==158
assert life['new_exact_local_discharges']==[] and p['new_whole_binding_closures']==0
port=read(p['successor_test_portfolio']);tests=port['tests'];assert [t['ordinal']for t in tests]==list(range(1,90)) and port['successor_campaign']==422 and port['successor_opened'] is False
for t,r in zip(tests,sel['records']):
 assert t['consumes_record_ids']==[r['id']] and resolve(t['current_scoped_input_ref'])==r and t['next_exact_test']==r['next_exact_test']
 assert t['current_qualified_guards']==r['guards'] and t['broader_parents_remain_open'] is True
oldD=read(inp['new_discovery_handoff'])['questions'];newD=read(p['new_discovery_handoff'])['questions'];by={d['id']:d for d in newD};assert len(by)==len(newD)
for d in oldD:
 n=by[d['id']];assert resolve(n['historical_discovery'])==d and set(d['tests'])<=set(n['tests'])
 for k in d['tests']:assert resolve(n['declared_primary_next_questions_by_consumer'][str(k)]['exact_inherited_consumer_question'])==d['declared_primary_next_questions_by_consumer'][str(k)]
for t in tests:
 assert {q['id']for q in t['additional_discovery_questions']}=={d['id']for d in newD if t['ordinal']in d['tests']}
q8=by['t421-q8-order-eight-orientation-beyond-C4-restrictions'];assert set(q8['tests'])=={4,16,73,83} and q8['whole_parent_closed'] is False
o=by['t420-root-octic-four-phase-inverse'];assert o['original_discovery_producer_question_completed'] is True and o['watched_compound_comparisons_still_pending'] is True and len(o['tests'])==10
for n in o['tests']:assert o['declared_primary_next_questions_by_consumer'][str(n)]['do_not_repeat_completed_sign_reconstruction'] is True
src=read(p['source_followups']);oldsrc=read(inp['source_followups']);assert src['source_actions']==oldsrc['source_actions'] and src['additional_source_followups'][:129]==oldsrc['additional_source_followups']
sr=read(p['source_consumer_probes'])['rows'];oldsr=read(inp['source_consumer_probes'])['rows'];sk={(*sourcekey(r),r['consumer_test_ordinal'])for r in sr};osk={(*sourcekey(r),r['consumer_test_ordinal'])for r in oldsr};assert len(sk)==len(sr) and osk<=sk
for t in tests:assert {(*sourcekey(r),r['consumer_test_ordinal'])for r in sr if r['consumer_test_ordinal']==t['ordinal']}=={(r['source_kind'],r['source_id'],t['ordinal'])for r in t['source_specific_consumer_followups']}
oldQ=read(inp['discussion_supplement'])['commitments'];qr=read(p['mandatory_discussion_consumers'])['rows'];expected={(q['persistent_question_id'],n)for q in oldQ for n in q['consumer_test_ordinals']}
assert len(qr)==54 and {(q['persistent_question_id'],q['consumer_test_ordinal'])for q in qr}==expected
for q in qr:assert q['full_original_success_predicate']==resolve(q['full_original_question'])['success_predicate'] and not q['persistent_question_closed']
for t in tests:assert {(resolve(q)['persistent_question_id'],t['ordinal'])for q in t['mandatory_discussion_consumer_followups']}=={k for k in expected if k[1]==t['ordinal']}
newfiles=[('analytic/new-discovery-questions-v1.json','questions'),('integral-history/new-discovery-candidates-v1.json','questions'),('geometry/new-discoveries-v1.json','discoveries'),('root/new-discovery-questions-v1.json','questions'),('runtime/new-discoveries-v1.json','questions')]
for f,key in newfiles:
 for q in read(BASE+f)[key]:assert q['id']in by
blind=read(p['blind_orthogonal_dispositions']);peer=read(p['exact_peer_only_owned_join_audit'])
assert p['successor_pending_bindings']==2272 and p['successor_completed_inputs']==158 and p['successor_active_contexts']==5067 and p['successor_completed_contexts']==286
out=dict(schema='Theory421IndependentSuccessorPacketReview-v1',status='PASS-ADVISORY',independent_of_primary=True,root_adjudicated=False,automatic_promotions=0,packet=pin(a.packet),selected=p['root_selected'],literal_review=p['local_binding_review'],pending_bindings=2272,completed_inputs=158,contexts=5353,active_contexts=5067,completed_contexts=286,successor_tests=89,successor_unopened=True,old_discovery_ids=len(oldD),current_discovery_ids=len(newD),current_discovery_pairs=sum(len(d['tests'])for d in newD),inherited_discovery_pairs=5750,inherited_source_pairs=1164,current_source_pairs=len(sr),current_sources=len(src['source_actions'])+len(src['additional_source_followups']),discussion_pairs=54,exact_original_predicates_and_all_new_author_questions_preserved=True,Q8_four_consumers_pending=True,octic_completed_producer_ten_compound_consumers_pending=True,whole_binding_closures=0,whole_parent_closures=0,authority='Independent exact conservation and current receiver-boundary review. No proof is inferred from counts, shared families, source proximity or scheduling.',source_effort_audit_separate=True)
(D/'successor-packet-review-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps({k:v for k,v in out.items()if k in ['status','current_discovery_ids','current_discovery_pairs','current_source_pairs','current_sources']}))
