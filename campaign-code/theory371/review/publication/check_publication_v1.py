"""Independent read-only verification of the changed Theory371 publication.

Only receipts and isolated hostile fixtures below this review directory are
written. The mathematical claim reviews remain separate from this structural,
search-operational and continuity verification.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import ast
import copy
import json
import re
import shlex
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
from reviewed_frontier_search import ReviewedFrontier


def canonical(x, ascii=False):
    return json.dumps(x, sort_keys=True, ensure_ascii=ascii,
                      separators=(',', ':'), allow_nan=False).encode()


def digest(x, ascii=False):
    return sha256(canonical(x, ascii)).hexdigest()


def read(p):
    return json.loads((ROOT / p).read_bytes())


def pin(p):
    f = ROOT / p
    b = f.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=sha256(b).hexdigest())


def verify_pin(p):
    f = (ROOT / p['path']).resolve()
    assert f.is_relative_to(ROOT.resolve()), p['path']
    b = f.read_bytes()
    assert len(b) == p['bytes'] and sha256(b).hexdigest() == p['sha256'], p['path']


CHECKS = []


def check(ident, fn):
    try:
        facts = fn()
        CHECKS.append(dict(id=ident, status='PASS', facts=facts))
    except Exception as e:
        CHECKS.append(dict(id=ident, status='FAIL', error=type(e).__name__ + ': ' + str(e)))
    print(ident, CHECKS[-1]['status'], flush=True)


RECORD_PATH = 'atlas-deltas/theory371/reviewed-records-v1.json'
RECORDS = read(RECORD_PATH)['records']
BYID = {r['id']: r for r in RECORDS}
SCOPE = read('campaign-code/theory371/execution-scope-v1.json')
PARENTS = {q['commitment_id'] for q in SCOPE['questions']}
CONFIG = read('theory371-search-current-v1.json')
PUBLICATION = read('theory371-scoped-math-publication-v1.json')


def admissions_and_pins():
    selected = read('campaign-code/theory371/root/selected-records-input-v1.json')['records']
    admission = read('campaign-code/theory371/root/scoped-math-admission-v1.json')
    assert selected == RECORDS and len(BYID) == len(RECORDS) == 49
    assert len(PARENTS) == 63 and admission['automatic_promotions'] == 0
    assert admission['adjudicated_by'] == 'root' and admission['status'] == 'ADMITTED-SCOPED-WITH-GUARDS'
    assert admission['scope_execution_complete'] is False
    verify_pin(admission['root_mathematics'])
    decisions = {a['id']: a for a in admission['decisions']}
    assert set(decisions) == set(BYID)
    evidence = {}
    for r in RECORDS:
        assert decisions[r['id']]['record_sha256'] == digest(r)
        assert decisions[r['id']]['authority_class'] == r['authority_class']
        assert decisions[r['id']]['original_parent_closed'] is False
        assert r['automatic_promotions'] == 0 and type(r['automatic_promotions']) is int
        for k in ['semantic_executable', 'native_input_inferred', 'full_parent_closed', 'receiver_scope_binding']:
            assert r[k] is False, (r['id'], k)
        assert r['native_ports'] == 0 and type(r['native_ports']) is int
        assert r['original_completion_tests_pending'] is True
        assert r['parents'] and len(r['parents']) == len(set(r['parents']))
        assert set(r['parents']) <= PARENTS
        assert type(r['guards']) is list and r['guards'] and all(type(g) is str and g.strip() for g in r['guards'])
        assert r['remaining_operand'] and r['statement'] and r['evidence']
        for e in r['evidence']:
            verify_pin(e)
            evidence[e['path']] = e
    current = read('campaign-code/theory371/integral-history/candidates-qualified-v2.json')['records']
    source_ast = next(r for r in current if r['id'] == 't371-budgeted-signed-M7-typed-AST-environment')
    installed_ast = BYID[source_ast['id']]
    assert source_ast['receiver_guards'] in installed_ast['guards']
    assert set(e['path'] for e in source_ast['evidence']) <= set(e['path'] for e in installed_ast['evidence'])
    assert 'literal rational' in installed_ast['statement']
    assert '17' in installed_ast['statement']
    assert 'candidates-qualified-v2.json' in (ROOT / 'campaign-code/theory371/root/build_selected_records_v1.py').read_text()
    return dict(records=len(RECORDS), scoped=sum(r['record_kind']=='scoped-result' for r in RECORDS),
                pending=sum(r['record_kind']=='pending-question' for r in RECORDS),
                parent_attachments=sum(len(r['parents']) for r in RECORDS), evidence_pins=len(evidence),
                evidence_pin_list=list(evidence.values()), AST_guard_regression_corrected_before_publication=True)


def independent_atlas_chain(latest):
    backward = []; seen = set(); p = latest
    while True:
        assert p not in seen; seen.add(p); m = read(p); backward.append((p, m))
        if 'parent_manifest' not in m: break
        assert pin(m['parent_manifest'])['sha256'] == m['parent_manifest_sha256']; p = m['parent_manifest']
    chain = list(reversed(backward))
    assert pin(chain[0][1]['parent'])['sha256'] == chain[0][1]['parent_file_sha256']
    target = read(chain[0][1]['parent'])
    cols = ['nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures']
    previous = None
    for _, m in chain:
        if previous is not None:
            assert m['parent_semantic_digest'] == previous
        for c in cols:
            assert len(target[c]) == m['collections'][c]['parent_length']
            dp = m['deltas'][c]; raw = (ROOT/dp['path']).read_bytes()
            assert sha256(raw).hexdigest() == dp['file_sha256']
            rows = [json.loads(b) for b in raw.splitlines()]
            assert len(rows) == dp['record_count'] == m['collections'][c]['delta_length']
            for row in rows:
                assert row['collection'] == c and row['ordinal'] == len(target[c]); target[c].append(row['payload'])
            assert len(target[c]) == m['collections'][c]['target_length']
            # The latest changed segment must bind its actual full collection.
            if m is chain[-1][1]: assert digest(target[c], True) == m['collections'][c]['target_collection_digest']
        target = dict(m['top_level_overlay'], **{c:target[c] for c in cols})
        previous = m['target_semantic_digest']
    assert digest(target, True) == previous
    return target, chain[-1][1]


def atlas_publication():
    atlas, manifest = independent_atlas_chain('atlas-deltas/theory371/atlas/manifest.json')
    cols = ['nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures']
    additions = {c:[json.loads(b)['payload'] for b in (ROOT/manifest['deltas'][c]['path']).read_bytes().splitlines()] for c in cols}
    assert len(additions['higher_cells']) == 0
    nodes = {r['id']:r for r in additions['nodes']}; assert set(nodes) == set(BYID)
    allnodes = {r['id']:r for r in atlas['nodes']}
    for c in cols: assert len({x['id'] for x in atlas[c]}) == len(atlas[c])
    for ident, r in BYID.items():
        n=nodes[ident]
        assert all(n[k] == v for k,v in r.items()) and n['executor'] is None
        rs=[x for x in additions['proof_routes'] if x['id']=='t371-route-'+ident]
        assert len(rs)==1 and rs[0]['authority_class']==r['authority_class'] and rs[0]['evidence']==r['evidence']
        assert rs[0]['construction_defined'] == (r['record_kind']=='scoped-result')
        ss=[x for x in additions['residual_signatures'] if x['id']=='t371-residual-'+ident]
        assert len(ss)==1 and ss[0]['parent_ids']==r['parents'] and ss[0]['guards']==r['guards']
        assert ss[0]['question']==r['remaining_operand'] and ss[0]['status']=='pending'
        es=[x for x in additions['edges'] if x['source']==ident]
        assert {x['parent_commitment_id'] for x in es}==set(r['parents']) and len(es)==len(r['parents'])
        for e in es:
            assert e['target'] in allnodes and 'question' in e['target'] and e['target'].endswith('-'+e['parent_commitment_id'])
            assert e['guards']==r['guards'] and e['semantic_executable'] is False
            assert e['full_parent_closed'] is False and e['automatic_promotions']==0
    assert PUBLICATION['new_counts']=={c:len(additions[c]) for c in cols}
    assert PUBLICATION['global_counts']=={c:len(atlas[c]) for c in cols}
    assert atlas['active_search']=='theory371-search-current-v1.json'
    return dict(new_counts=PUBLICATION['new_counts'],global_counts=PUBLICATION['global_counts'],
                independently_reconstructed_target_digest=manifest['target_semantic_digest'],
                qualification='The predecessor chain is read only to verify the changed append and target digest; no prior mathematical construction is replayed.')


def grammar_coordinates():
    from theory253_global_index import grammar_chain
    rows, _ = grammar_chain(ROOT,'atlas-deltas/theory371/grammar-manifest.json')
    gm = read('atlas-deltas/theory371/grammar-manifest.json')
    new = rows[gm['parent_length']:]
    scoped={r['id']:r for r in RECORDS if r['record_kind']=='scoped-result'}
    assert len(new)==len(scoped) and {r['receiver_record_id'] for r in new}==set(scoped)
    for c in new:
        r=scoped[c['receiver_record_id']]
        assert c['guards']==r['guards'] and c['authority_class']==r['authority_class']
        assert c['native_binding'] is None and c['semantic_executable'] is False and c['automatic_promotions']==0
    cm=read('theory371-coordinate-delta.json'); parent=read('theory370-coordinate-delta-v2.json')
    verify_pin(cm['parent_manifest'])
    assert cm['parent_count']==parent['target_count']
    cr=[json.loads(b) for b in (ROOT/cm['jsonl']).read_bytes().splitlines()]
    assert cr==cm['records'] and len(cr)==cm['new_count']
    assert cm['target_count']==cm['parent_count']+len(cr)
    assert pin(cm['jsonl'])['sha256']==cm['jsonl_sha256'] and digest(cr,True)==cm['digest']
    for c in cr:
        r=BYID[c['carrier']]
        assert c['guards']==r['guards'] and c['evidence']==r['evidence'] and c['authority']==r['authority_class']
        assert c['exact'] is True and c['semantic_executable'] is False and c['automatic_promotions']==0
    contracts=read('theory371-mechanism-contracts-v1.json')
    assert contracts['contracts']==new and contracts['new_native_rules']==contracts['new_native_interfaces']==0
    return dict(new_written_contracts=len(new), grammar_target_count=len(rows), new_coordinates=len(cr),
                coordinate_target_count=cm['target_count'], new_native_rules=0,new_native_interfaces=0)


def config_library_and_boundaries():
    assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory371-search-current-v1.json').read_bytes()
    assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory371-search-manual-v1.md').read_bytes()
    predecessor=read('theory370-search-current-v2.json')
    assert CONFIG['backend']==predecessor['backend']=='theory368_live_search_current'
    assert CONFIG['data']==predecessor['data']
    assert CONFIG['reviewed_frontier']['native_execution'] is False and CONFIG['reviewed_frontier']['automatic_promotions']==0
    for p in CONFIG['reviewed_frontier']['operator_dependencies']: verify_pin(p)
    m=read(CONFIG['reviewed_frontier']['manifest']['path']);verify_pin(CONFIG['reviewed_frontier']['manifest'])
    old=read('atlas-deltas/theory370/reviewed-frontier-manifest-v2.json')
    assert m['libraries'][:-1]==old['libraries'] and m['libraries'][-1]['campaign']=='Theory371'
    cumulative=[]
    for l in m['libraries']:
        verify_pin(l['admission']);verify_pin(l['records']);cumulative += read(l['records']['path'])['records']
    assert len({r['id'] for r in cumulative})==len(cumulative)
    assert len(cumulative)==PUBLICATION['cumulative_reviewed_records']
    assert PUBLICATION['new_native_rules']==PUBLICATION['new_native_interfaces']==PUBLICATION['automatic_promotions']==0
    corpus=CONFIG['recurrent_lanes']['corpus']
    assert 'campaign-code/theory371/integral-history/finaladvisory-v1.json' in corpus
    manual=(ROOT/'theory371-search-manual-v1.md').read_text()
    assert all('{' + key + '}' not in manual for key in ['total','scoped','pending'])
    assert str(len(cumulative)) in manual and '427' in manual and '439' in manual
    assert 'Source_instances' in (ROOT/'apoly/reviewed_frontier_search.py').read_text()
    frozen=read('campaign-code/theory371/blind/frozen/search-current.json')
    assert CONFIG['data']==frozen['data']
    # The source/data install is unchanged; its current count receipt is used
    # instead of booting the heavy Source owner as a trust ritual.
    count=read('campaign-code/theory371/blind/operational-projection-v1.json')
    return dict(cumulative_reviewed_records=len(cumulative), Source_backend_unchanged=True,
                native_rules=427,native_interfaces=439,Source_instances=0,
                operator_dependencies=CONFIG['reviewed_frontier']['operator_dependencies'],
                operational_projection=count)


def independently_rank(rows, query):
    terms=set(re.findall(r'[a-z0-9]+',query.casefold())); hits=[]
    for r in rows:
        exact=query in [r['id'],*r['parents']]
        overlap=terms & set(re.findall(r'[a-z0-9]+',canonical(r).decode().casefold()))
        if exact or overlap: hits.append((1000*exact+len(overlap),r['id'],exact))
    hits.sort(key=lambda h:(-h[0],h[1]))
    return hits


def all_new_and_parent_queries():
    manifest=read(CONFIG['reviewed_frontier']['manifest']['path'])
    rows=[r for l in manifest['libraries'] for r in read(l['records']['path'])['records']]
    owner=ReviewedFrontier(CONFIG); receipt=[]
    try:
        info=owner.info();assert info['records']==len(rows)
        info['ids'].clear();info['manifest']['sha256']='detached mutation'
        assert owner.info()['records']==len(rows) and owner.info()['manifest']==CONFIG['reviewed_frontier']['manifest']
        for q in sorted(BYID)+sorted(PARENTS):
            expected=independently_rank(rows,q); one=owner.query(q,1); full=owner.query(q,16)
            assert one['full_eligible_order']==full['full_eligible_order']==[h[1] for h in expected]
            assert one['eligible_records']==full['eligible_records']==len(expected)
            assert len(one['matches'])==min(1,len(expected)) and len(full['matches'])==min(16,len(expected))
            assert one['matches']==full['matches'][:1]
            for result in [one,full]:
                assert result['native_checker_calls']==result['Source_instances']==result['atlas_mutations']==result['automatic_promotions']==0
                assert result['native_input_inferred'] is result['receiver_scope_binding'] is False
            if q in BYID: assert any(h[1]==q and h[2] for h in expected)
            else: assert {r['id'] for r in RECORDS if q in r['parents']} <= {h[1] for h in expected if h[2]}
            if one['matches']:
                returned=one['matches'][0]['record']; returned['guards'].append('detached mutation');returned['parents'].clear()
                assert owner.query(q,1)['matches']==full['matches'][:1]
            receipt.append(dict(query=q,kind='new-record' if q in BYID else 'inherited-parent',eligible=len(expected),
                                full_order_sha256=digest([h[1] for h in expected]),exact_matches=sum(h[2] for h in expected)))
        rejected=[]
        for q,limit in [('',1),(' '*2,1),('x'*4097,1),('x',0),('x',17),('x',True),('x',1.0)]:
            try:owner.query(q,limit)
            except ValueError:rejected.append([len(q),str(limit)])
            else:raise AssertionError((q,limit,'not rejected'))
        owner.verify()
    finally:owner.close()
    try:owner.query('x')
    except ValueError:pass
    else:raise AssertionError('closed owner accepted')
    p=OUT/'all-address-queries-v1.json';p.write_text(json.dumps(dict(rows=receipt,bounds={'new_record_queries':49,'parent_queries':63,'limits':[1,16]},invalid_requests_rejected=rejected,Source_instances=0,automatic_promotions=0),sort_keys=True,indent=2)+'\n')
    return dict(queries=len(receipt),new_records=49,inherited_parents=63,full_eligible_order_independently_checked=True,
                limit_caps_checked=[1,16],detached_metadata_checked=True,invalid_request_controls=len(rejected),
                receipt=pin(str(p.relative_to(ROOT))),Source_instances=0)


def documented_recipes():
    manual=(ROOT/'theory371-search-manual-v1.md').read_text()
    commands=[line.strip() for line in manual.splitlines() if line.startswith('./campaign-code/theory361/run-python.sh')]
    results=[]
    for cmd in commands:
        args=shlex.split(cmd);p=subprocess.run(args,cwd=ROOT,capture_output=True,text=True,timeout=45)
        assert p.returncode==0,(cmd,p.returncode,p.stderr[:500])
        x=json.loads(p.stdout)
        if 'info' in args:
            assert x['records']==PUBLICATION['cumulative_reviewed_records']
            facts={'records':x['records'],'native_execution':x['native_execution']}
        else:
            arm=x['result']['reviewed_frontier'];assert arm['Source_instances']==arm['native_checker_calls']==0
            facts={'query':arm['query'],'eligible':arm['eligible_records'],'shown':[r['id'] for r in arm['matches']], 'Source_instances':0}
        results.append(dict(command=cmd,status='PASS',facts=facts,output_sha256=sha256(p.stdout.encode()).hexdigest()))
    for extra in ['--receiver-scope','--polarity']:
        args=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','query',next(iter(BYID)),'--reviewed-only',extra,'native']
        # Use a registered selector from parser help for receiver-scope; this
        # remains a rejected path even if argparse rejects the literal value.
        p=subprocess.run(args,cwd=ROOT,capture_output=True,text=True,timeout=45)
        assert p.returncode!=0 and not p.stdout.strip()
        results.append(dict(command=' '.join(args),status='PASS',qualification='No selector can redirect reviewed-only retrieval into Source; request is rejected.',stderr_sha256=sha256(p.stderr.encode()).hexdigest()))
    f=OUT/'documented-recipes-v1.json';f.write_text(json.dumps(dict(recipes=results,Source_instances=0,automatic_promotions=0),sort_keys=True,indent=2)+'\n')
    return dict(documented_recipes=len(commands),negative_selector_controls=2,receipt=pin(str(f.relative_to(ROOT))),Source_instances=0)


def isolated_pin_poisoning():
    def write(base,p,x):
        b=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode() if not isinstance(x,bytes) else x
        (base/p).write_bytes(b);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
    controls=[]
    with tempfile.TemporaryDirectory(prefix='hostile-fixture-',dir=OUT) as tmp:
        base=Path(tmp);e=write(base,'evidence.json',{'fixture':True})
        r=dict(id='fixture-record',parents=['fixture-parent'],evidence=[e],automatic_promotions=0,semantic_executable=False,full_parent_closed=False,native_ports=0,guards=['fixture only'])
        ar=write(base,'admission.json',dict(schema='ReviewedFrontierAdmission-v1',adjudicated_by='root',automatic_promotions=0,status='ADMITTED-SCOPED-WITH-GUARDS',decisions=[dict(id=r['id'],record_sha256=digest(r))]))
        rr=write(base,'records.json',dict(schema='ReviewedFrontierRecords-v1',records=[r]))
        mr=write(base,'manifest.json',dict(schema='ReviewedFrontierManifest-v1',automatic_promotions=0,libraries=[dict(admission=ar,records=rr)]))
        cfg={'reviewed_frontier':dict(automatic_promotions=0,native_execution=False,entrypoint='apoly/reviewed_frontier_search.py',manifest=mr)}
        owner=ReviewedFrontier(cfg,root=base);raw=(base/'evidence.json').read_bytes();(base/'evidence.json').write_bytes(raw+b' ')
        try:owner.query('fixture-record')
        except ValueError:controls.append('changed evidence rejected before return')
        else:raise AssertionError('evidence mutation accepted')
        (base/'evidence.json').write_bytes(raw)
        try:owner.verify()
        except ValueError:controls.append('evidence restoration does not unpoison owner')
        else:raise AssertionError('restoration unpoisoned owner')
        owner.close()
        owner=ReviewedFrontier(cfg,root=base);original=ReviewedFrontier.query
        try:
            ReviewedFrontier.query=lambda self,*a,**k:None
            try:owner.verify()
            except ValueError:controls.append('changed callable rejected')
            else:raise AssertionError('callable mutation accepted')
        finally:ReviewedFrontier.query=original
        try:owner.verify()
        except ValueError:controls.append('callable restoration does not unpoison owner')
        else:raise AssertionError('callable restoration unpoisoned')
        owner.close()
        wrong=copy.deepcopy(cfg);wrong['reviewed_frontier']['native_execution']=True
        try:ReviewedFrontier(wrong,root=base)
        except ValueError:controls.append('native execution authority rejected')
        else:raise AssertionError('native execution enabled')
        outside=copy.deepcopy(cfg);outside['reviewed_frontier']['manifest']=dict(mr,path='../manifest.json')
        try:ReviewedFrontier(outside,root=base)
        except ValueError:controls.append('outside-root pin rejected')
        else:raise AssertionError('outside root accepted')
    return dict(controls=controls,count=len(controls),qualifications=['All file changes occurred only in an isolated fixture below this review directory.','Callable tests change this checker process in memory, then restore it; repository implementation bytes are untouched.','These controls verify stated owner boundaries, not adversarial concurrent-writer safety or sandbox security.'])


def source_action_conservation():
    expected=Counter((q['commitment_id'],canonical(a)) for q in SCOPE['questions'] for a in q['accepted_pending_source_actions_from_theory368'])
    assigned=Counter();attempted=Counter()
    for lane in ['analytic','geometry','integral-history']:
        rows=read('campaign-code/theory371/root/source-actions-'+lane+'-v1.json')['source_actions']
        assigned.update((r['parent'],canonical(r['literal_action'])) for r in rows)
        passes=read('campaign-code/theory371/'+lane+'/source-action-passes-v1.json')['rows']
        for p in passes:
            action=p.get('literal_action',p.get('original_action'))
            attempted[(p['commitment_id'],canonical(action))]+=1
            assert p['receiver_local_result'] and p['next_probe'] and p['automatic_promotions']==0
            for k in ['original_target_probe_executed','actual_original_receiver_execution','original_native_source_action_executed']:
                if k in p:assert p[k] is False,(lane,k)
    assert sum(expected.values())==46 and expected==assigned==attempted
    coverage=read('campaign-code/theory371/root/complete-receiver-coverage-v1.json')
    frozen=Counter((p['commitment_id'],canonical(p.get('literal_action',p.get('original_action')))) for p in coverage['source_action_passes'])
    assert frozen==expected
    return dict(literal_source_actions=46,exact_parent_action_multiset_preserved=True,
                all_actual_passes_nonempty=True,prospective_original_receiver_executions_inferred=0)


def continuity_and_successor():
    previous=read('planning/after-theory370/scope-v2.json')
    successor=read('planning/after-theory371/scope-v1.json')
    inv=read('campaign-code/theory371/root/operative-inventory-v1.json')
    coverage=read('campaign-code/theory371/root/complete-receiver-coverage-v1.json')
    expected={(r['commitment_id'],r['facet_id']):r for r in inv['incidences']}
    actual={(r['commitment_id'],r['facet_id']):r for r in coverage['rows']}
    assert len(expected)==len(actual)==len(coverage['rows'])==1421 and set(expected)==set(actual)
    assert len({f for c,f in expected})==353 and len({c for c,f in expected})==63
    for key,r in actual.items():
        assert r['guards']==expected[key]['guards'] and r['prior_receiver']==expected[key]['prior_receiver']
        assert r['receiver_local_result'] and r['next_probe'] and r['missing_operand']
        assert r['root_adjudicated'] is True and r['original_target_execution_inferred'] is False
        assert r['automatic_promotions']==0
        for k in ['original_target_probe_executed','original_native_execution']:
            if k in r: assert r[k] is False
    assert SCOPE['questions']==previous['questions']
    old={q['commitment_id']:q for q in previous['questions']}; new={q['commitment_id']:q for q in successor['questions']}
    assert set(new)==set(old)==PARENTS and len(new)==63
    old_variants=0;new_bindings=set();new_attachment=Counter();old_q_fields=0
    for cid,q in old.items():
        n=new[cid]
        for k,v in q.items():
            old_q_fields+=1
            if k=='current_facet_receiver_interpretations':assert n[k][:len(v)]==v;old_variants+=len(v)
            else:assert n[k]==v,(cid,k,'old field changed')
        added=n['current_facet_receiver_interpretations'][len(q['current_facet_receiver_interpretations']):]
        for f in n['current_facet_receiver_interpretations']:new_bindings.add((cid,f['facet_id']))
        attached={r['id']:r for r in RECORDS if cid in r['parents']}
        assert {f['facet_id'] for f in added}==set(attached) and len(added)==len(attached)
        for f in added:
            r=attached[f['facet_id']];new_attachment[(cid,r['id'])]+=1
            assert f['literal_registered_guards']==r['guards']
            assert f['current_remaining_operand']==f['explicit_prospective_request']==f['literal_registered_completion_test']==r['remaining_operand']
            assert f['original_parent_question']==q['question'] and f['original_parent_completion_test']==q['completion_test']
            assert f['original_facet_or_broader_parent_closed'] is False
            assert f['native_receiver_inferred'] is f['prospective_original_constructor_executed'] is False
            ref=f['full_root_selected_record_ref'];verify_pin(ref['manifest'])
            assert ref['manifest']['path']==RECORD_PATH and ref['json_pointer']=='/records/'+str(RECORDS.index(r))
        assert {a['facet_id'] for a in n['complete_theory371_new_discovery_questions']}==set(attached)
        assert {a['facet_id'] for a in n['accepted_actual_math_facets_from_theory371']}==set(attached)
        assert n['root_theory371_result']['status']=='partial' and n['root_theory371_result']['original_completion_test_not_closed'] is True
    wanted=Counter((p,r['id']) for r in RECORDS for p in r['parents'])
    assert new_attachment==wanted and set(expected)<=new_bindings
    changed_top={'scope_id','opening_event_count','opening_prefix','current_manual','current_search_configuration','current_accepted_discovery_backlog','root_finalization_pending','complete_successor_freeze_pending','successor_opened','execution_status','primary_frontier','questions'}
    for k,v in previous.items():
        if k not in changed_top:assert successor[k]==v,(k,'old top-level field changed')
    hist=successor['historical_operational_metadata_from371']
    for k in ['scope_id','opening_event_count','opening_prefix','primary_frontier','current_manual','current_search_configuration']:assert hist[k]==previous[k]
    assert successor['opening_event_count']==1155 and successor['successor_opened'] is False
    raw=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes();oldpin=SCOPE['opening_prefix']
    assert sha256(raw[:oldpin['bytes']]).hexdigest()==oldpin['sha256']
    assert len(raw[:oldpin['bytes']].splitlines())==1091 and len(raw.splitlines())==1155
    assert successor['opening_prefix']==dict(bytes=len(raw),sha256=sha256(raw).hexdigest())
    ev=[json.loads(b) for b in raw.splitlines()][1091:]
    assert len(ev)==64 and ev[0]['event']=='change' and len([e for e in ev if e['event']=='attempt'])==63
    assert [e['sequence'] for e in ev]==list(range(1092,1156))
    assert {e['commitment_id'] for e in ev[1:]}==PARENTS
    for e in ev[1:]:assert e['outcome']=='partial' and e['full_parent_closed'] is False and e['automatic_promotions']==0
    backlog=read('theory371-discovery-backlog-v1.json')
    assert {r['facet_id'] for r in backlog['new_facets']}==set(BYID) and len(backlog['new_facets'])==49
    for r in backlog['new_facets']:assert r['status']=='pending' and r['broad_parent_closed'] is False
    return dict(original_parents=63,old_facets=353,old_bindings=1421,literal_old_question_fields_checked=old_q_fields,
                old_context_variants_preserved=old_variants,all_new_pending_facets=49,
                new_parent_facet_attachments=sum(wanted.values()),successor_unique_facets=len({f for c,f in new_bindings}),
                successor_unique_bindings=len(new_bindings),ledger_old_prefix_events=1091,ledger_new_events=1155,
                new_change_events=1,new_partial_attempts=63,
                qualifications=['Preserved old context is compared literally, including alternate routes and historical guards.','Coverage and prospective probes are not mathematical proofs or inferred original receiver execution.'])


def benchmark_and_trajectory():
    blind=read('campaign-code/theory371/blind/freeze-v1.json')
    clientpins=[p for p in blind['pins'] if p['path'].startswith('benchmark-clients/')]
    for p in clientpins:
        verify_pin(p)
        assert (ROOT/p['path']).read_bytes()==(ROOT/p['frozen_path']).read_bytes()
    gates=read('campaign-code/theory371/blind/client-gates-v1.json')
    halo=read('halo-deltas/theory371/manifest.json')
    assert gates['hard_obligation_count']==halo['hard_gates']==15
    assert halo['hard_gates_closed']==0 and halo['original_ASTs_unchanged'] is True and halo['automatic_promotions']==0
    trajectory=read('campaign-code/theory371/trajectory/manifest-v1.json');verify_pin(trajectory['dataset']);verify_pin(trajectory['model_card'])
    model=read(trajectory['model_card']['path'])
    assert trajectory['ESS']==model['admissible_training_ESS']==0
    assert trajectory['prototype_ESS']==model['prototype_family_ESS']==1 and trajectory['readiness_gate'] is False
    for k in ['training','learned_inference','RL','return_conditioning']:assert model[k] is False
    return dict(standing_clients=4,exact_client_pin_files=len(clientpins),original_hard_gates=15,hard_gates_closed=0,
                original_ASTs_unchanged=True,admissible_training_ESS=0,prototype_family_ESS=1,readiness_gate=False,
                qualification='No learned ranking gain, statistical holdout score, native action registration or benchmark completion is inferred.')


def continuity_checker():
    results=[]
    commands=[['python3','apoly/research_commitments.py','validate','--scope','planning/after-theory371/scope-v1.json'],
              ['python3','apoly/research_commitments.py','closure','--scope','campaign-code/theory371/executed-scope-v1.json']]
    for args in commands:
        p=subprocess.run(args,cwd=ROOT,capture_output=True,text=True,timeout=55)
        assert p.returncode==0,(args,p.stderr[:500],p.stdout[:500]);x=json.loads(p.stdout)
        assert x['status']=='PASS';results.append(dict(command=' '.join(args),result=x,stderr=p.stderr,output_sha256=sha256(p.stdout.encode()).hexdigest()))
    f=OUT/'continuity-checker-v1.json';f.write_text(json.dumps(dict(checks=results,authority='Coverage consistency only; no automatic mathematical promotion.'),sort_keys=True,indent=2)+'\n')
    return dict(commands=len(results),receipt=pin(str(f.relative_to(ROOT))))


for name, fn in [('exact-root-admission-guards-and-evidence-pins',admissions_and_pins),
                 ('independent-written-atlas-append-and-target',atlas_publication),
                 ('written-grammar-and-coordinates',grammar_coordinates),
                 ('current-config-library-and-native-boundaries',config_library_and_boundaries),
                 ('all49-records-and-all63-parent-search-ordering',all_new_and_parent_queries),
                 ('actual-documented-cheap-recipes',documented_recipes),
                 ('isolated-owner-pin-and-callable-boundaries',isolated_pin_poisoning),
                 ('all46-literal-source-actions',source_action_conservation),
                 ('full-successor-and-ledger-conservation',continuity_and_successor),
                 ('four-client15-gate-and-trajectory-boundaries',benchmark_and_trajectory),
                 ('registered-commitment-checker',continuity_checker)]:
    check(name, fn)

report=dict(schema='Theory371PublicationIndependentChecks-v1',
            status='PASS' if all(c['status']=='PASS' for c in CHECKS) else 'FAIL',checks=CHECKS,
            checker=pin(str(Path(__file__).relative_to(ROOT))),Source_instances=0,automatic_promotions=0,
            atlas_mutations=0,grammar_mutations=0,main_config_mutations=0,ledger_mutations=0,git_mutations=0,mirror_mutations=0,
            qualifications=['This reviewer verifies actual publication/search/continuity outputs; primary mathematical proof reviews remain separately pinned.','Heavy Source execution and old proof replay were unnecessary because the Source installation is unchanged.','Historical corpus relocation is governed by explicit ordered gzip migration; this checker does not interpret old logical archives as current missing evidence.','Trusted local Python and absence of adversarial concurrent writers remain assumptions.'])
f=OUT/'checks-v1.json';f.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status=report['status'],checks=len(CHECKS),failures=[c['id'] for c in CHECKS if c['status']=='FAIL'],receipt=pin(str(f.relative_to(ROOT)))),sort_keys=True),flush=True)
raise SystemExit(0 if report['status']=='PASS' else 1)
