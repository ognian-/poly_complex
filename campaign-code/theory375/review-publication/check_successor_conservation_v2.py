"""Independently resolve compact root coverage and conserve complete successor."""
from pathlib import Path
import gzip, hashlib, json, runpy
R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
pins, cache, pin_signatures, address_cache = {}, {}, {}, {}
def canonical(v): return json.dumps(v, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()
def pin(p, force=False):
    p = R / p if not isinstance(p, Path) else p
    key=str(p.resolve().relative_to(R)); s=p.stat()
    signature=(s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
    if not force and pin_signatures.get(key)==signature:return pins[key]
    raw = p.read_bytes()
    v = dict(path=str(p.resolve().relative_to(R)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())
    if v['path'] in pins: assert v == pins[v['path']], ('changed-during-audit', v['path'])
    pins[v['path']] = v; pin_signatures[key]=signature
    return v
def read(p):
    p = R / p if not isinstance(p, Path) else p; key = str(p.resolve())
    if key not in cache:
        pin(p); b = p.read_bytes(); cache[key] = json.loads(gzip.decompress(b) if p.suffix=='.gz' else b)
    return cache[key]
def checked(p):
    actual=pin(p['path']); assert actual['sha256']==p['sha256'] and actual['bytes']==p.get('bytes',actual['bytes']); return actual
def pointer(v, path):
    for k in path.split('/')[1:] if path else []:
        k=k.replace('~1','/').replace('~0','~');v=v[int(k)] if isinstance(v,list) else v[k]
    return v
def resolve(ref, namespace=None, override=None):
    p=override or ref.get('manifest') or ref.get('document_pin') or namespace[ref['document']]
    checked(p)
    key=(p['path'],p['sha256'],ref['json_pointer'],ref.get('canonical_sha256'),ref.get('canonical_bytes'))
    if key in address_cache:return address_cache[key]
    v=pointer(read(p['path']),ref['json_pointer']); raw=canonical(v)
    assert ref.get('canonical_bytes',len(raw))==len(raw) and ref.get('canonical_sha256',hashlib.sha256(raw).hexdigest())==hashlib.sha256(raw).hexdigest()
    address_cache[key]=v
    return v
opening=read('campaign-code/theory375/execution-scope-v1.json')
successor=read('planning/after-theory375/scope-v1.json')
coverage=read('campaign-code/theory375/root/complete-receiver-coverage-v1.json')
proposal=read('campaign-code/theory375/review-publication/coverage-proposal-v1.json')
catalog=read('atlas-deltas/theory375/reviewed-records-v1.json')['records']; records={r['id']:r for r in catalog}
view=read('campaign-code/theory375/root/operative-successor-view-v1.json')
completed=read('campaign-code/theory375/root/local-debt-lifecycle-v1.json')['completed_bindings']
previous_completed=read('campaign-code/theory374/root/local-debt-lifecycle-v1.json')['completed_bindings']
oldq={q['commitment_id']:q for q in opening['questions']}; newq={q['commitment_id']:q for q in successor['questions']}
assert len(oldq)==len(newq)==63 and set(oldq)==set(newq)
oldpairs={(cid,f['facet_id'])for cid,q in oldq.items()for f in q['current_facet_receiver_interpretations']}
old_done={(r['commitment_id'],r['facet_id'])for r in previous_completed}; done={(r['commitment_id'],r['facet_id'])for r in completed}
assert len(old_done)==10 and old_done<=done<=oldpairs
operative=oldpairs-old_done; cover={(r['commitment_id'],r['facet_id'])for r in coverage['rows']}
assert coverage['root_adjudicated'] is True and len(coverage['rows'])==len(cover)==2144 and cover==operative
assert len({f for c,f in cover})==516 and done-old_done<=cover
inventory=read('campaign-code/theory375/continuity-prep/generated/operative-inventory-v1.json'); namespace=inventory['documents']
proposals={(r['commitment_id'],r['facet_id']):r for r in proposal['rows']}
resolved_rows=[]; guard_occurrences=0; chain_hops=0
for r in coverage['rows']:
    key=(r['commitment_id'],r['facet_id']); original=proposals[key]
    assert r['root_adjudicated'] is True and r['original_parent_closed'] is False and r['broader_original_completion_test_satisfied'] is False
    if 'full_engineering_binding_ref' in r:
        full=resolve(r['full_engineering_binding_ref']); assert full==original
    else:
        full=r
        for field in ['commitment_id','facet_id','all_full_original_context_refs','full_original_parent_ref','original_completion_test','original_operative_reconstruction_chain','individually_authored_facet_ref','pass_ref','mathematical_source_evidence','controlling_qualification_refs']:
            assert r[field]==original[field],(key,field)
    actualparent=resolve(original['full_original_parent_ref'],namespace)
    assert actualparent['question']==oldq[key[0]]['question'] and actualparent['completion_test']==original['original_completion_test']==oldq[key[0]]['completion_test']
    for ref in original['all_full_original_context_refs']: resolve(ref,namespace)
    context=resolve(original['full_current_context_ref'],namespace)
    for guard in original['literal_current_guard_paths']:
        assert pointer(context,guard['json_pointer'])==guard['literal_value']; guard_occurrences+=1
    for completion in original['literal_current_completion_paths']:
        assert pointer(context,completion['json_pointer'])==completion['literal_value']
    for hop in original['original_operative_reconstruction_chain']:
        resolve(hop.get('full_row_ref',hop.get('full_registered_context_ref')),namespace,hop['document_pin']);chain_hops+=1
    assert resolve(original['individually_authored_facet_ref'])['facet_id']==key[1]
    for field in ['pass_ref','parent_pass_ref']:
        resolve(original[field])
    for ref in original['source_action_pass_refs']:resolve(ref)
    resolved_rows.append(key)
original_fields=['question','completion_test','next_action','accepted_pending_source_actions_from_theory368']
perparent=[]; newcontexts=[]
for cid,q in oldq.items():
    s=newq[cid]
    for field in original_fields: assert s.get(field)==q.get(field),(cid,field)
    n=len(q['current_facet_receiver_interpretations'])
    assert s['current_facet_receiver_interpretations'][:n]==q['current_facet_receiver_interpretations'],cid
    additions=s['current_facet_receiver_interpretations'][n:]
    for f in additions:
        r=records[f['facet_id']]; assert r['record_kind']=='pending-question' and cid in r['parents']
        assert f['current_remaining_operand']==r['remaining_operand'] and f['literal_registered_guards']==r['guards']
        assert f['original_parent_question']==q['question'] and f['original_parent_completion_test']==q['completion_test']
        assert f['original_facet_or_broader_parent_closed'] is False and f['native_receiver_inferred'] is False
        newcontexts.append((cid,f['facet_id']))
    perparent.append(dict(commitment_id=cid,old_contexts=n,new_contexts=len(additions),original_question_completion_next_action_source_actions_unchanged=True,full_old_context_prefix_unchanged=True))
assert sum(r['old_contexts']for r in perparent)==5077
assert len(newcontexts)==len(set(newcontexts))
assert set(newcontexts)=={(cid,r['id'])for r in catalog if r['record_kind']=='pending-question' for cid in r['parents']}
newpairs={(cid,f['facet_id'])for cid,q in newq.items()for f in q['current_facet_receiver_interpretations']}
assert newpairs-done=={tuple(x)for x in view['operative_pairs']}
assert {tuple(x)for x in view['completed_local_pairs']}==done
assert {tuple(x)for x in view['all_historical_pairs']}==newpairs
for kind in ['parent_rows','source_action_rows']:
    assert len(coverage[kind])=={'parent_rows':63,'source_action_rows':46}[kind]
    for r in coverage[kind]:
        assert r['root_adjudicated'] is True and r['broader_original_completion_test_satisfied'] is False
assert {r['global_source_inventory_index'] for r in coverage['source_action_rows']}==set(range(46))
proposal_parents={r['commitment_id']:r for r in proposal['parent_rows']}
proposal_actions={r['global_source_inventory_index']:r for r in proposal['source_action_rows']}
for r in coverage['parent_rows']:
    original=proposal_parents[r['commitment_id']]
    if 'full_engineering_parent_ref'in r:assert resolve(r['full_engineering_parent_ref'])==original
    resolve(original['evidence']); actual=resolve(original['full_original_parent_ref'],namespace)
    assert actual['completion_test']==original['original_completion_test']==oldq[r['commitment_id']]['completion_test']
for r in coverage['source_action_rows']:
    original=proposal_actions[r['global_source_inventory_index']]
    if 'full_engineering_source_action_ref'in r:assert resolve(r['full_engineering_source_action_ref'])==original
    resolve(original['evidence']);resolve(original['original_literal_action_ref'],namespace)
for r in proposal['completed_local_input_rows']:
    assert r['completed_local_input_only']is True and r['broad_original_parent_pending']is True
    for context in r['all_full_original_context_refs']:resolve(context,namespace)
raw=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes();prefix=opening['opening_prefix'];old=raw[:prefix['bytes']]
assert hashlib.sha256(old).hexdigest()==prefix['sha256'] and len(old.splitlines())==1347
events=[json.loads(l) for l in raw.splitlines()];assert len(events)==1411
appended=events[1347:];assert len(appended)==64 and appended[0]['event']=='change'
attempts=[e for e in appended if e['event']=='attempt'];assert len(attempts)==63 and {e['commitment_id']for e in attempts}==set(oldq)
assert all(e['full_parent_closed'] is False and e['outcome']=='partial' and e['adjudicated_by']=='root' for e in attempts)
assert successor['opening_prefix']['bytes']==len(raw) and successor['opening_prefix']['sha256']==hashlib.sha256(raw).hexdigest() and successor['opening_event_count']==len(events)
conservation=read('campaign-code/theory375/root/continuity-conservation-v1.json');assert conservation['status']=='PASS';checked(conservation['successor']);checked(conservation['operative_view'])
assert conservation['completed_local_bindings']==len(done)
for p in list(pins):pin(p,force=True)
receipt=dict(schema='Theory375IndependentSuccessorConservation-v1',status='PASS',authority='Engineering conservation and complete literal reference resolution only; root mathematics remains the promotion boundary.',
    inputs=list(pins.values()),opening_pair_exact_equality=True,old_contexts=5077,previous_completed_local_inputs=10,newly_completed_local_bindings=len(done-old_done),completed_local_inputs=len(done),original_parents=63,original_literal_source_actions=46,opening_operative_bindings=2144,opening_operative_facets=516,
    compact_root_coverage_supported=True,full_proposal_rows_resolved=len(resolved_rows),literal_guard_values_checked=guard_occurrences,paired_historical_hops_checked=chain_hops,
    new_pending_facets=len({f for c,f in newcontexts}),new_binding_contexts=len(newcontexts),successor_operative_bindings=len(newpairs-done),successor_operative_facets=len({f for c,f in newpairs-done}),successor_contexts=sum(len(q['current_facet_receiver_interpretations'])for q in newq.values()),
    ledger_opening_events=1347,ledger_final_events=1411,ledger_old_prefix_preserved=True,old_source_actions_and_guards_unchanged=True,broader_parents_closed=0,perparent=perparent,automatic_promotions=0,authority_mutations=0,commits=0)
out=D/'successor-conservation-receipt-v1.json';assert not out.exists();out.write_text(json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',receipt=pin(out),successor_bindings=len(newpairs-done),successor_contexts=receipt['successor_contexts'])))
