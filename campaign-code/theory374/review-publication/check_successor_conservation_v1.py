"""Check actual append-only scope/ledger conservation without changing authority."""
from pathlib import Path
import hashlib, json, subprocess
R=Path(__file__).resolve().parents[3]
D=R/'campaign-code/theory374/review-publication'
def read(p):return json.loads((R/p).read_bytes())
def canonical(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
def pin(p):
    p=R/p if not isinstance(p,Path)else p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def checked(x):
    got=pin(x['path']);assert got['bytes']==x['bytes']and got['sha256']==x['sha256'];return got
opening=read('campaign-code/theory374/execution-scope-v1.json')
successor=read('planning/after-theory374/scope-v1.json')
coverage=read('campaign-code/theory374/root/complete-receiver-coverage-v1.json')
proposal=read('campaign-code/theory374/review-publication/coverage-proposal-v1.json')
catalog=read('atlas-deltas/theory374/reviewed-records-v1.json')['records']
view=read('campaign-code/theory374/root/operative-successor-view-v1.json')
completed=read('campaign-code/theory374/root/local-debt-lifecycle-v1.json')['completed_bindings']
oldq={q['commitment_id']:q for q in opening['questions']};newq={q['commitment_id']:q for q in successor['questions']}
assert len(oldq)==len(newq)==63 and set(oldq)==set(newq)
oldpairs={(cid,f['facet_id'])for cid,q in oldq.items()for f in q['current_facet_receiver_interpretations']}
done={(r['commitment_id'],r['facet_id'])for r in completed};assert len(done)==10 and done<=oldpairs
operative=oldpairs-done;cover={(r['commitment_id'],r['facet_id'])for r in coverage['rows']}
assert coverage['root_adjudicated']is True and len(coverage['rows'])==len(cover)==1838 and cover==operative
assert len({r['facet_id']for r in coverage['rows']})==464
original_fields=['question','completion_test','next_action','accepted_pending_source_actions_from_theory368']
perparent=[];newcontexts=[]
for cid,q in oldq.items():
    s=newq[cid]
    for field in original_fields:assert s.get(field)==q.get(field),(cid,field)
    n=len(q['current_facet_receiver_interpretations'])
    assert s['current_facet_receiver_interpretations'][:n]==q['current_facet_receiver_interpretations'],cid
    additions=s['current_facet_receiver_interpretations'][n:]
    for f in additions:
        r=next(r for r in catalog if r['id']==f['facet_id'])
        assert r['record_kind']=='pending-question'and cid in r['parents']
        assert f['current_remaining_operand']==r['remaining_operand']
        assert f['literal_registered_guards']==r['guards']
        assert f['original_parent_question']==q['question']and f['original_parent_completion_test']==q['completion_test']
        assert f['original_facet_or_broader_parent_closed']is False and f['native_receiver_inferred']is False
        newcontexts.append((cid,f['facet_id']))
    perparent.append(dict(commitment_id=cid,old_contexts=n,new_contexts=len(additions),original_question_completion_next_action_source_actions_unchanged=True,full_old_context_prefix_unchanged=True))
assert sum(r['old_contexts']for r in perparent)==4771
assert len(newcontexts)==306 and len(set(newcontexts))==306
newpairs={(cid,f['facet_id'])for cid,q in newq.items()for f in q['current_facet_receiver_interpretations']}
assert newpairs-done=={tuple(x)for x in view['operative_pairs']}
assert len(newpairs-done)==2144 and len({f for c,f in newpairs-done})==516
assert {tuple(x)for x in view['completed_local_pairs']}==done
assert len({f for c,f in newcontexts})==52
assert sum(len(q['current_facet_receiver_interpretations'])for q in newq.values())==5077
for original,row in zip(proposal['rows'],coverage['rows']):
    assert row['root_adjudicated']is True and row['original_parent_closed']is False and row['broader_original_completion_test_satisfied']is False
    for field in ['commitment_id','facet_id','all_full_original_context_refs','full_original_parent_ref','original_completion_test','original_operative_reconstruction_chain','individually_authored_facet_ref','pass_ref','mathematical_source_evidence','controlling_qualification_refs']:
        assert row[field]==original[field],(row['commitment_id'],row['facet_id'],field)
assert len(coverage['source_action_rows'])==46 and {x['global_source_inventory_index']for x in coverage['source_action_rows']}==set(range(46))
assert len(coverage['parent_rows'])==63 and {x['commitment_id']for x in coverage['parent_rows']}==set(oldq)
for kind in ['parent_rows','source_action_rows']:
    for x in coverage[kind]:assert x['root_adjudicated']is True and x['broader_original_completion_test_satisfied']is False
for x in coverage['completed_local_input_rows']:assert x['completed_local_input_only']is True and x['remaining_parent_pending']is True
raw=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes();prefix=opening['opening_prefix'];old=raw[:prefix['bytes']]
assert hashlib.sha256(old).hexdigest()==prefix['sha256']and len(old.splitlines())==1283
events=[json.loads(l)for l in raw.splitlines()];assert len(events)==1347
appended=events[1283:];assert len(appended)==64 and appended[0]['event']=='change'
attempts=[x for x in appended if x['event']=='attempt'];assert len(attempts)==63 and {x['commitment_id']for x in attempts}==set(oldq)
assert all(x['full_parent_closed']is False and x['outcome']=='partial'and x['adjudicated_by']=='root'for x in attempts)
assert successor['opening_prefix']['bytes']==len(raw)and successor['opening_prefix']['sha256']==hashlib.sha256(raw).hexdigest()
assert successor['opening_event_count']==len(events)
conservation=read('campaign-code/theory374/root/continuity-conservation-v1.json');assert conservation['status']=='PASS';checked(conservation['successor']);checked(conservation['operative_view'])
receipt=dict(schema='Theory374IndependentSuccessorConservation-v1',status='PASS',authority='Engineering conservation of root-adjudicated scope and immutable evidence; no new mathematical admission.',inputs=[pin(p)for p in ['campaign-code/theory374/execution-scope-v1.json','planning/after-theory374/scope-v1.json','campaign-code/theory374/root/complete-receiver-coverage-v1.json','campaign-code/theory374/review-publication/coverage-proposal-v1.json','atlas-deltas/theory374/reviewed-records-v1.json','campaign-code/theory374/root/operative-successor-view-v1.json','campaign-code/theory374/root/local-debt-lifecycle-v1.json','campaign-code/theory374/root/continuity-conservation-v1.json','discovery-frontier/commitments-v1.jsonl']],opening_pair_exact_equality=True,old_contexts=4771,completed_local_inputs=10,original_parents=63,original_literal_source_actions=46,opening_operative_bindings=1838,opening_operative_facets=464,new_pending_facets=52,new_binding_contexts=306,successor_operative_bindings=2144,successor_operative_facets=516,successor_contexts=5077,ledger_opening_events=1283,ledger_final_events=1347,ledger_old_prefix_preserved=True,old_source_actions_and_guards_unchanged=True,broader_parents_closed=0,perparent=perparent,automatic_promotions=0,authority_mutations=0,commits=0)
p=D/'successor-conservation-receipt-v1.json';assert not p.exists();p.write_text(json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',receipt=pin(p),successor_bindings=2144,successor_contexts=5077)))
