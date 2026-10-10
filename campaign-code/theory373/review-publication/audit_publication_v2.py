"""Independent audit of the new publication and conserved successor, no constructor replay."""
from pathlib import Path
import hashlib, json, sys, subprocess, shlex, re
sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit_opening_v1 import ROOT, OUT, read, pin, check_pin, digest, canonical

COLS = ('nodes','edges','higher_cells','proof_routes','residual_signatures')
def atlas_digest(x): return digest(json.dumps(x,ensure_ascii=True,sort_keys=True,separators=(',',':')).encode())

def audit_late(base_publication, base_library, base_atlas, base_target, base_grammar, base_grammar_rows):
    p=read('theory373-scoped-math-publication-v2.json')
    records=read(check_pin(p['records'])['path'])['records']
    assert records==read('campaign-code/theory373/root/late-selected-records-input-v1.json')['records']
    assert len(records)==2 and len({r['id'] for r in records})==2
    admission=read(check_pin(p['root_admission'])['path'])
    decisions={r['id']:r for r in admission['decisions']}
    assert set(decisions)=={r['id'] for r in records}
    check_pin(admission['root_mathematics'])
    evidence={}
    for r in records:
        assert digest(canonical(r))==decisions[r['id']]['record_sha256']
        assert r['guards'] and r['statement'] and r['remaining_operand'] and r['authority_class']
        assert r['automatic_promotions']==r['native_ports']==0
        for k in ['semantic_executable','receiver_scope_binding','native_input_inferred','full_parent_closed']:assert r[k] is False
        assert r['original_completion_tests_pending'] is True
        for ep in r['evidence']:check_pin(ep);evidence[ep['path']]=ep
    scoped=[r for r in records if r['record_kind']=='scoped-result'];pending=[r for r in records if r['record_kind']=='pending-question']
    assert len(scoped)==p['scoped_mathematical_records']==1 and len(pending)==p['pending_new_questions']==1
    library=read(check_pin(p['search_library'])['path'])
    assert library['libraries'][:-1]==base_library['libraries']
    assert library['libraries'][-1]['records']==p['records'] and library['libraries'][-1]['admission']==p['root_admission']
    totals=[read(check_pin(x['records'])['path']) for x in library['libraries']]
    assert sum(len(t['records']) for t in totals)==p['cumulative_reviewed_records']==298
    assert sum(t['mathematical_results'] for t in totals)==p['cumulative_scoped']==172
    assert sum(t['pending_questions'] for t in totals)==p['cumulative_pending']==126
    atlas=read(check_pin(p['atlas'])['path'])
    assert atlas['parent_manifest']==base_publication['atlas']['path']
    assert atlas['parent_manifest_sha256']==base_publication['atlas']['sha256']
    assert atlas['parent_semantic_digest']==base_atlas['target_semantic_digest']
    additions={};target={c:list(base_target[c]) for c in COLS}
    for c in COLS:
        d=atlas['deltas'][c];raw=(ROOT/d['path']).read_bytes();assert digest(raw)==d['file_sha256']
        wrapped=[json.loads(line) for line in raw.splitlines()];m=atlas['collections'][c]
        assert m['parent_length']==len(target[c])==base_atlas['collections'][c]['target_length']
        assert all(x['collection']==c and x['ordinal']==m['parent_length']+i for i,x in enumerate(wrapped))
        additions[c]=[x['payload'] for x in wrapped];target[c].extend(additions[c])
        assert len(wrapped)==d['record_count']==m['delta_length']==p['new_counts'][c]
        assert len(target[c])==m['target_length']==p['global_counts'][c]
        assert len({x['id'] for x in target[c]})==len(target[c])
        assert atlas_digest(target[c])==m['target_collection_digest']
    target=dict(atlas['top_level_overlay'],**target)
    assert atlas_digest(target)==atlas['target_semantic_digest']
    assert not additions['higher_cells']
    assert {x['id'] for x in additions['nodes']}=={r['id'] for r in records}
    for r in records:
        n=next(x for x in additions['nodes'] if x['id']==r['id'])
        assert all(n[k]==v for k,v in r.items()) and n['executor'] is None
        edges=[x for x in additions['edges'] if x['source']==r['id']]
        assert {x['parent_commitment_id'] for x in edges}==set(r['parents'])
        assert all(x['guards']==r['guards'] and x['semantic_executable'] is x['full_parent_closed'] is False for x in edges)
        route=next(x for x in additions['proof_routes'] if x['id']=='t373-route-'+r['id'])
        residual=next(x for x in additions['residual_signatures'] if x['id']=='t373-residual-'+r['id'])
        assert route['name']==r['statement'] and route['evidence']==r['evidence']
        assert residual['question']==r['remaining_operand'] and residual['guards']==r['guards']
    gm=read(check_pin(p['grammar'])['path'])
    assert gm['parent_manifest']==base_publication['grammar']['path'] and gm['parent_manifest_sha256']==base_publication['grammar']['sha256']
    assert gm['parent_target_digest']==base_grammar['target_digest'] and gm['parent_length']==len(base_grammar_rows)
    raw=(ROOT/gm['delta_path']).read_bytes();assert digest(raw)==gm['delta_sha256']
    rows=[json.loads(line) for line in raw.splitlines()]
    assert len(rows)==gm['delta_length']==len(scoped)
    assert all(x['ordinal']==gm['parent_length']+i and x['payload']['semantic_executable'] is False and x['payload']['native_binding'] is None for i,x in enumerate(rows))
    assert {x['payload']['receiver_record_id'] for x in rows}=={r['id'] for r in scoped}
    assert gm['target_length']==gm['parent_length']+len(rows)
    assert atlas_digest(base_grammar_rows+[x['payload'] for x in rows])==gm['target_digest']
    coord=read(check_pin(p['coordinates'])['path']);assert coord['parent_manifest']==base_publication['coordinates']
    parent=read(check_pin(coord['parent_manifest'])['path'])
    assert coord['parent_count']==parent['target_count'] and coord['new_count']==len(scoped)
    assert coord['target_count']==coord['parent_count']+coord['new_count']
    raw=(ROOT/coord['jsonl']).read_bytes();assert digest(raw)==coord['jsonl_sha256']
    assert [json.loads(line) for line in raw.splitlines()]==coord['records'] and atlas_digest(coord['records'])==coord['digest']
    return p,records,scoped,pending,additions,evidence

def audit_cli(publication):
    recipes=[]
    manual=(ROOT/'search-manual.md').read_text()
    for line in manual.splitlines():
        if not line.startswith('./campaign-code/theory361/run-python.sh '):continue
        args=shlex.split(line); result=subprocess.run(args,cwd=ROOT,text=True,capture_output=True)
        assert result.returncode==0,(line,result.stderr)
        d=json.loads(result.stdout)
        if args[2]=='info':
            assert d['records']==publication['cumulative_reviewed_records']; summary=dict(records=d['records'],native_execution=d['native_execution'])
        else:
            r=d['result']['reviewed_frontier']; assert r['library_records']==publication['cumulative_reviewed_records']
            assert r['automatic_promotions']==0 and r['native_checker_calls']==0
            q=args[3]; ids=[x['id'] for x in r['matches']]
            if q.startswith('t373-'): assert ids and ids[0]==q and r['matches'][0]['exact_address'],q
            summary=dict(query=q,returned_ids=ids,eligible=r['eligible_records'],full_order_digest=digest(canonical(r['full_eligible_order'])),native_checker_calls=0)
        recipes.append(dict(command=line,exit_code=result.returncode,result=summary))
    (OUT/'current-cli-recipes-v2.json').write_text(json.dumps(dict(schema='Theory373IndependentCurrentRecipes-v1',recipes=recipes,manual_pin=pin('search-manual.md'),configuration_pin=pin('search-current.json'),automatic_promotions=0),sort_keys=True,indent=2)+'\n')
    return recipes

def main():
    publication = read('theory373-scoped-math-publication-v1.json')
    records_doc = read(check_pin(publication['records'])['path']); records = records_doc['records']
    selection = read('campaign-code/theory373/root/selected-records-input-v2.json')['records']
    assert records == selection
    assert len({r['id'] for r in records}) == len(records)
    admission = read(check_pin(publication['root_admission'])['path'])
    admitted = {r['id']: r for r in admission['decisions']}
    assert set(admitted) == {r['id'] for r in records}
    checked_evidence = {}
    for r in records:
        assert digest(canonical(r)) == admitted[r['id']]['record_sha256']
        assert r['guards'] and r['statement'] and r['remaining_operand'] and r['authority_class']
        assert r['automatic_promotions'] == r['native_ports'] == 0
        for field in ['semantic_executable','receiver_scope_binding','native_input_inferred','full_parent_closed']:
            assert r[field] is False, (r['id'],field)
        assert r['original_completion_tests_pending'] is True
        assert r['record_kind'] in ('scoped-result','pending-question')
        for p in r['evidence']:
            check_pin(p); checked_evidence[p['path']] = p
    scoped = [r for r in records if r['record_kind']=='scoped-result']
    pending = [r for r in records if r['record_kind']=='pending-question']
    assert len(scoped) == publication['scoped_mathematical_records']
    assert len(pending) == publication['pending_new_questions']
    library = read(check_pin(publication['search_library'])['path'])
    old_library = read('atlas-deltas/theory372/reviewed-frontier-manifest-v1.json')
    assert library['libraries'][:-1] == old_library['libraries']
    assert library['libraries'][-1]['records'] == publication['records']
    totals = [read(check_pin(x['records'])['path']) for x in library['libraries']]
    assert sum(len(x['records']) for x in totals) == publication['cumulative_reviewed_records']
    assert sum(x['mathematical_results'] for x in totals) == publication['cumulative_scoped']
    assert sum(x['pending_questions'] for x in totals) == publication['cumulative_pending']
    atlas = read(check_pin(publication['atlas'])['path']); old_atlas = read(atlas['parent_manifest'])
    assert pin(atlas['parent_manifest'])['sha256'] == atlas['parent_manifest_sha256']
    assert atlas['parent_semantic_digest'] == old_atlas['target_semantic_digest']
    additions = {}
    for col in COLS:
        p = atlas['deltas'][col]; raw = (ROOT/p['path']).read_bytes()
        assert digest(raw) == p['file_sha256']
        wrapped = [json.loads(line) for line in raw.splitlines()]; m = atlas['collections'][col]
        assert m['parent_length'] == old_atlas['collections'][col]['target_length']
        assert m['delta_length'] == p['record_count'] == len(wrapped)
        assert m['target_length'] == m['parent_length'] + len(wrapped)
        assert all(x['collection'] == col and x['ordinal'] == m['parent_length']+i for i,x in enumerate(wrapped))
        additions[col] = [x['payload'] for x in wrapped]
        assert len({x['id'] for x in additions[col]}) == len(additions[col])
        assert len(wrapped) == publication['new_counts'][col]
        assert m['target_length'] == publication['global_counts'][col]
    assert {x['id'] for x in additions['nodes']} == {r['id'] for r in records}
    assert len(additions['higher_cells']) == 0
    for r in records:
        node = next(x for x in additions['nodes'] if x['id']==r['id'])
        assert all(node[k]==v for k,v in r.items())
        assert node['executor'] is None
        edges = [x for x in additions['edges'] if x['source']==r['id']]
        assert {x['parent_commitment_id'] for x in edges} == set(r['parents'])
        assert all(x['full_parent_closed'] is False and x['semantic_executable'] is False and x['guards']==r['guards'] for x in edges)
    grammar = read(check_pin(publication['grammar'])['path']); old_grammar = read(grammar['parent_manifest'])
    assert pin(grammar['parent_manifest'])['sha256'] == grammar['parent_manifest_sha256']
    assert grammar['parent_target_digest'] == old_grammar['target_digest']
    assert grammar['parent_length'] == old_grammar['target_length']
    graw = (ROOT/grammar['delta_path']).read_bytes(); assert digest(graw)==grammar['delta_sha256']
    g = [json.loads(x) for x in graw.splitlines()]
    assert len(g) == grammar['delta_length'] == len(scoped)
    assert grammar['target_length'] == grammar['parent_length'] + len(g)
    assert {x['payload']['receiver_record_id'] for x in g} == {r['id'] for r in scoped}
    assert all(x['ordinal']==grammar['parent_length']+i and x['payload']['semantic_executable'] is False and x['payload']['native_binding'] is None for i,x in enumerate(g))
    # Reconstruct current append digests through public readers. These are changed
    # schema/data validation, not mathematical constructor replay.
    sys.path.insert(0,str(ROOT/'apoly'))
    from federated_atlas import manifest_chain
    from theory253_global_index import grammar_chain
    chain,base_path = manifest_chain(ROOT, publication['atlas']['path'])
    target = json.loads(base_path.read_bytes())
    for entry in chain:
        m = entry['data']
        for col in COLS:
            assert len(target[col]) == m['collections'][col]['parent_length']
            raw = (ROOT/m['deltas'][col]['path']).read_bytes()
            assert digest(raw) == m['deltas'][col]['file_sha256']
            for line in raw.splitlines():
                x=json.loads(line); assert x['ordinal']==len(target[col]); target[col].append(x['payload'])
            assert len(target[col])==m['collections'][col]['target_length']
        target = dict(m['top_level_overlay'], **{c:target[c] for c in COLS})
    assert atlas_digest(target)==atlas['target_semantic_digest']
    for col in COLS: assert atlas_digest(target[col])==atlas['collections'][col]['target_collection_digest']
    grammar_rows,_ = grammar_chain(ROOT,publication['grammar']['path'])
    assert len(grammar_rows)==grammar['target_length'] and atlas_digest(grammar_rows)==grammar['target_digest']
    coords = read(check_pin(publication['coordinates'])['path'])
    check_pin(coords['parent_manifest']); cbytes=(ROOT/coords['jsonl']).read_bytes()
    assert digest(cbytes)==coords['jsonl_sha256']
    assert coords['target_count']==coords['parent_count']+coords['new_count']
    assert coords['new_count']==len(scoped)
    assert [json.loads(x) for x in cbytes.splitlines()]==coords['records']
    assert atlas_digest(coords['records'])==coords['digest']
    if '--math-phase-only' in sys.argv:
        cfg=read('search-current.json');assert cfg==read('theory373-search-current-v1.json')
        assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory373-search-manual-v1.md').read_bytes()
        recipes=audit_cli(publication)
        review=read('campaign-code/theory373/root/reviewed-mathematics-freeze-v1.json')
        assert review['scope_closure_authorized'] is False
        assert admission['scope_execution_complete'] is False
        result=dict(schema='Theory373IndependentScopedMathPhaseAudit-v1',status='PASS-SCOPED-MATH-PHASE; CAMPAIGN-CLOSURE-BLOCKED',records=len(records),scoped=len(scoped),pending=len(pending),cumulative_records=publication['cumulative_reviewed_records'],evidence_pins_verified=len(checked_evidence),atlas_delta_counts={c:len(additions[c]) for c in COLS},atlas_semantic_digest_verified=True,grammar_digest_verified=True,documented_recipes=len(recipes),publication_pin=pin('theory373-scoped-math-publication-v1.json'),root_scope_closure_authorized=False,scope_execution_complete=False,remaining_blockers=['628 integral/history bindings require substantive exact-question/full-guard assessment','2919 postfeedback request/source pairs need primary-anchor delivery or explicit exposure-only qualification'],automatic_promotions=0,authority='Scoped mathematics publication only; no whole campaign execution or closure claim')
        (OUT/'math-phase-audit-v2.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
        print(json.dumps(result,sort_keys=True))
        return
    base_publication=publication
    publication,lr,ls,lp,la,le=audit_late(publication,library,atlas,target,grammar,grammar_rows)
    records=records+lr;scoped=scoped+ls;pending=pending+lp
    assert len({r['id'] for r in records})==len(records)==56
    assert len(scoped)==27 and len(pending)==29
    checked_evidence.update(le)
    additions={c:additions[c]+la[c] for c in COLS}
    cfg=read('search-current.json');assert cfg==read('theory373-search-current-v2.json')
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory373-search-manual-v2.md').read_bytes()
    assert cfg['current_written_atlas']==publication['atlas'] and cfg['current_written_grammar']==publication['grammar']
    assert cfg['current_written_coordinates']==publication['coordinates']
    recipes=audit_cli(publication)
    scope=read('campaign-code/theory373/execution-scope-v1.json')
    successor=read('planning/after-theory373/scope-v1.json')
    oldq={q['commitment_id']:q for q in scope['questions']}; newq={q['commitment_id']:q for q in successor['questions']}
    assert oldq.keys()==newq.keys() and len(oldq)==63
    late_path='campaign-code/theory373/root/equivariant-Work2-selector-question-v1.json'
    late=read(late_path);late_pairs={(b['commitment_id'],b['facet_id']) for b in late['bindings']}
    assert len(late_pairs)==2 and late['status']=='accepted-pending' and late['native_ports']==0
    assert late['full_broad_parent_closed'] is False
    for ep in late['evidence']:check_pin(ep)
    late_count=0
    oldpairs=set(); newpairs=set(); oldcontexts=0; newcontexts=0
    for cid,q in oldq.items():
        nq=newq[cid]
        for k,v in q.items():
            if k=='current_facet_receiver_interpretations': assert nq[k][:len(v)]==v, cid
            else: assert nq[k]==v,(cid,k)
        oldcs=q['current_facet_receiver_interpretations']; newcs=nq['current_facet_receiver_interpretations']
        oldcontexts+=len(oldcs); newcontexts+=len(newcs)
        oldpairs.update((cid,c['facet_id']) for c in oldcs);newpairs.update((cid,c['facet_id']) for c in newcs)
        added=newcs[len(oldcs):]
        expected=[r for r in pending if cid in r['parents']]
        assert {c['facet_id'] for c in added}=={r['id'] for r in expected}
        assert len(added)==len(expected)+sum(pair[0]==cid for pair in late_pairs)
        for offset,c in enumerate(added):
            if 'full_accepted_prospective_question_ref' in c:
                assert (cid,c['facet_id']) in late_pairs
                assert c['full_accepted_prospective_question_ref']==pin(late_path)
                prior=next(f for f in reversed(newcs[:len(oldcs)+offset]) if f['facet_id']==c['facet_id'])
                assert c['current_remaining_operand']==prior['current_remaining_operand']+' Additional accepted angle: '+late['remaining_operand']
                assert c['literal_registered_guards']==prior['literal_registered_guards']+late['guards']
                assert c['explicit_prospective_request']==late['question']+' '+late['prospective_test']
                assert c['literal_registered_completion_test']==c['current_remaining_operand']
                assert c['all_prior_facet_operands_and_guards_still_operative'] is True
                assert c['native_receiver_inferred'] is False and c['original_facet_or_broader_parent_closed'] is False
                assert c['original_parent_question']==q['question'] and c['original_parent_completion_test']==q['completion_test']
                late_count+=1
                continue
            r=next(r for r in expected if r['id']==c['facet_id'])
            assert c['explicit_prospective_request']==r['statement'] and c['literal_registered_guards']==r['guards']
            assert c['current_remaining_operand']==r['remaining_operand']
            assert c['original_parent_question']==q['question'] and c['original_parent_completion_test']==q['completion_test']
    assert late_count==2
    assert successor['late_accepted_binding_interpretation']==pin(late_path)
    lifecycle=read('campaign-code/theory373/root/local-debt-lifecycle-v1.json')
    predecessor_lifecycle=read('campaign-code/theory372/root/local-debt-lifecycle-v1.json')
    assert lifecycle['completed_bindings']==predecessor_lifecycle['completed_bindings']
    assert lifecycle['new_exact_local_discharges']==0
    completed={(x['commitment_id'],x['facet_id']) for x in lifecycle['completed_bindings']}
    operative=newpairs-completed
    view=read('campaign-code/theory373/root/operative-successor-view-v1.json')
    assert {tuple(x) for x in view['operative_pairs']}==operative
    assert {tuple(x) for x in view['all_historical_pairs']}==newpairs
    assert {tuple(x) for x in view['completed_local_pairs']}==completed
    handoff=read('campaign-code/theory373/root/residual-handoff-v2.json')
    assert {x['scoped_record'] for x in handoff['rows']}=={r['id'] for r in scoped}
    assert all(x['pending_record'] in {r['id'] for r in pending} and x['full_parent_closed'] is False for x in handoff['rows'])
    for x in handoff['rows']:
        s=next(r for r in scoped if r['id']==x['scoped_record']); p=next(r for r in pending if r['id']==x['pending_record'])
        assert x['literal_remaining_operand']==s['remaining_operand']==p['remaining_operand']
    base=read('theory373-baseline.json'); prefix=base['ledger_prefix']; raw=(ROOT/prefix['path']).read_bytes()
    assert digest(raw[:prefix['bytes']])==prefix['sha256']
    events=[json.loads(x) for x in raw[prefix['bytes']:].splitlines()]
    assert len(events)==64 and events[0]['event']=='change'
    attempts=events[1:];assert len(attempts)==63 and {e['commitment_id'] for e in attempts}==set(oldq)
    assert all(e['event']=='attempt' and e['outcome']=='partial' and e['full_parent_closed'] is False for e in attempts)
    assert successor['opening_event_count']==len(raw.splitlines())==1283
    assert successor['opening_prefix']==dict(bytes=len(raw),sha256=digest(raw))
    coverage=read('campaign-code/theory373/root/complete-receiver-coverage-v1.json')
    assert coverage['root_adjudicated'] and coverage['bindings']==1734 and coverage['source_actions']==46
    assert {(x['commitment_id'],x['facet_id']) for x in coverage['rows']}==oldpairs-completed
    result=dict(schema='Theory373IndependentPublicationConservationAudit-v2',status='PASS',records=len(records),scoped=len(scoped),pending=len(pending),cumulative_records=publication['cumulative_reviewed_records'],evidence_pins_verified=len(checked_evidence),atlas_delta_counts={c:len(additions[c]) for c in COLS},atlas_semantic_digest_verified=True,grammar_digest_verified=True,old_contexts=oldcontexts,successor_contexts=newcontexts,inherited_operative_bindings=len(oldpairs-completed),successor_operative_bindings=len(operative),successor_operative_facets=len({f for c,f in operative}),local_completed_bindings=len(completed),late_guarded_interpretations=late_count,literal_source_actions=46,original_parent_fields_exact=True,old_context_prefixes_exact=True,ledger_prefix_exact=True,new_events=len(events),documented_recipes=len(recipes),publication_pin=pin('theory373-scoped-math-publication-v2.json'),original_phase_publication_pin=pin('theory373-scoped-math-publication-v1.json'),successor_pin=pin('planning/after-theory373/scope-v1.json'),automatic_promotions=0,authority='independent publication/conservation audit; mathematical scoped authority inherited from explicit root decisions and fresh reviews')
    (OUT/'publication-audit-v2.json').write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__':main()
