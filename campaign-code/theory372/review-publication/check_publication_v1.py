"""Independent read-only checks of the changed Theory372 publication.

Only review receipts below this directory are written. Mathematical acceptance
belongs to the root's separately pinned receiver-local adjudication.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import argparse
import gzip
import json
import re
import shlex
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
from reviewed_frontier_search import ReviewedFrontier


def canonical(x, ascii=False):
    return json.dumps(x, sort_keys=True, ensure_ascii=ascii,
                      separators=(',', ':'), allow_nan=False).encode()


def digest(x, ascii=False):
    return sha256(canonical(x, ascii)).hexdigest()


def read(p):
    raw = (ROOT / p).read_bytes()
    return json.loads(gzip.decompress(raw) if raw.startswith(b'\x1f\x8b') else raw)


def pin(p):
    b = (ROOT / p).read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=sha256(b).hexdigest())


def verify_pin(p):
    literal = Path(p['path'])
    assert not literal.is_absolute(), ('absolute installed pin', p['path'])
    f = (ROOT / literal).resolve()
    assert f.is_relative_to(ROOT.resolve()), p['path']
    b = f.read_bytes()
    assert type(p['bytes']) is int and len(b) == p['bytes'], p['path']
    assert sha256(b).hexdigest() == p['sha256'], p['path']


def freeze_receipt(name, x):
    p = OUT / name
    raw = (json.dumps(x, sort_keys=True, indent=2, allow_nan=False) + '\n').encode()
    assert not p.exists(), 'Review receipts are append-only: ' + str(p)
    p.write_bytes(raw)
    return pin(p.relative_to(ROOT))


RECORD_PATH = 'atlas-deltas/theory372/reviewed-records-v1.json'


def admissions_and_pins():
    records = read(RECORD_PATH)['records']
    byid = {r['id']: r for r in records}
    selected = read('campaign-code/theory372/root/selected-records-input-v2.json')['records']
    admission = read('campaign-code/theory372/root/scoped-math-admission-v1.json')
    parents = {q['commitment_id'] for q in read('campaign-code/theory372/execution-scope-v1.json')['questions']}
    assert selected == records and len(byid) == len(records)
    assert len(parents) == 63 and admission['automatic_promotions'] == 0
    assert admission['adjudicated_by'] == 'root' and admission['status'] == 'ADMITTED-SCOPED-WITH-GUARDS'
    assert admission['scope_execution_complete'] is False
    verify_pin(admission['root_mathematics'])
    decisions = {a['id']: a for a in admission['decisions']}
    assert len(decisions) == len(admission['decisions']) and set(decisions) == set(byid)
    reviewfreeze = read('campaign-code/theory372/root/reviewed-mathematics-freeze-v1.json')
    assert reviewfreeze['root_adjudicated'] is True
    reviews = list(reviewfreeze['reviews'].values())
    assert len(reviews) == 3
    expected_dirs = {'review-analytic', 'review-geometry', 'review-integral'}
    assert {Path(p['path']).parent.name for p in reviews} == expected_dirs
    for p in reviews:
        verify_pin(p)
        a = read(p['path'])
        assert not a.get('blocking_issues', []), p['path']
    evidence = {}
    for r in records:
        assert decisions[r['id']]['record_sha256'] == digest(r)
        assert decisions[r['id']]['authority_class'] == r['authority_class']
        assert decisions[r['id']]['original_parent_closed'] is False
        assert r['automatic_promotions'] == 0 and type(r['automatic_promotions']) is int
        for k in ['semantic_executable', 'native_input_inferred', 'full_parent_closed', 'receiver_scope_binding']:
            assert r[k] is False, (r['id'], k)
        assert r['native_ports'] == 0 and type(r['native_ports']) is int
        assert r['original_completion_tests_pending'] is True
        assert r['parents'] and len(r['parents']) == len(set(r['parents']))
        assert set(r['parents']) <= parents
        assert r['guards'] and all(type(g) is str and g.strip() for g in r['guards'])
        assert r['remaining_operand'] and r['statement'] and r['evidence']
        for e in r['evidence']:
            verify_pin(e)
            evidence[e['path']] = e
        own_review = next(p for p in reviews if Path(p['path']).parent.name == {
            'analytic': 'review-analytic', 'geometry': 'review-geometry',
            'integral-history': 'review-integral'}[r['integration_lane']])
        assert own_review['path'] in {e['path'] for e in r['evidence']}, r['id']
    return dict(records=len(records), scoped=sum(r['record_kind'] == 'scoped-result' for r in records),
                pending=sum(r['record_kind'] == 'pending-question' for r in records),
                parent_attachments=sum(len(r['parents']) for r in records),
                distinct_contained_evidence_pins=len(evidence), fresh_reviews=reviews)


def independent_atlas_chain(latest):
    backward = []
    seen = set()
    p = latest
    while True:
        assert p not in seen
        seen.add(p)
        m = read(p)
        backward.append((p, m))
        if 'parent_manifest' not in m:
            break
        assert pin(m['parent_manifest'])['sha256'] == m['parent_manifest_sha256']
        p = m['parent_manifest']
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
            dp = m['deltas'][c]
            raw = (ROOT / dp['path']).read_bytes()
            assert sha256(raw).hexdigest() == dp['file_sha256']
            rows = [json.loads(b) for b in raw.splitlines()]
            assert len(rows) == dp['record_count'] == m['collections'][c]['delta_length']
            for row in rows:
                assert row['collection'] == c and row['ordinal'] == len(target[c])
                target[c].append(row['payload'])
            assert len(target[c]) == m['collections'][c]['target_length']
            if m is chain[-1][1]:
                assert digest(target[c], True) == m['collections'][c]['target_collection_digest']
        target = dict(m['top_level_overlay'], **{c: target[c] for c in cols})
        previous = m['target_semantic_digest']
    assert digest(target, True) == previous
    return target, chain[-1][1]


def atlas_append():
    records = read(RECORD_PATH)['records']
    byid = {r['id']: r for r in records}
    atlas, manifest = independent_atlas_chain('atlas-deltas/theory372/atlas/manifest.json')
    cols = ['nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures']
    additions = {c: [json.loads(b)['payload'] for b in (ROOT / manifest['deltas'][c]['path']).read_bytes().splitlines()] for c in cols}
    assert additions['higher_cells'] == []
    nodes = {r['id']: r for r in additions['nodes']}
    allnodes = {r['id']: r for r in atlas['nodes']}
    assert set(nodes) == set(byid)
    for c in cols:
        assert len({x['id'] for x in atlas[c]}) == len(atlas[c])
    for ident, r in byid.items():
        n = nodes[ident]
        assert all(n[k] == v for k, v in r.items()) and n['executor'] is None
        rs = [x for x in additions['proof_routes'] if x['id'] == 't372-route-' + ident]
        assert len(rs) == 1 and rs[0]['authority_class'] == r['authority_class'] and rs[0]['evidence'] == r['evidence']
        assert rs[0]['construction_defined'] == (r['record_kind'] == 'scoped-result')
        ss = [x for x in additions['residual_signatures'] if x['id'] == 't372-residual-' + ident]
        assert len(ss) == 1 and ss[0]['parent_ids'] == r['parents'] and ss[0]['guards'] == r['guards']
        assert ss[0]['question'] == r['remaining_operand'] and ss[0]['status'] == 'pending'
        es = [x for x in additions['edges'] if x['source'] == ident and x['kind'] == 'enriches-pending-receiver']
        assert {x['parent_commitment_id'] for x in es} == set(r['parents']) and len(es) == len(r['parents'])
        for e in es:
            assert e['target'] in allnodes and 'question' in e['target'] and e['target'].endswith('-' + e['parent_commitment_id'])
            assert e['guards'] == r['guards'] and e['semantic_executable'] is False
            assert e['full_parent_closed'] is False and e['automatic_promotions'] == 0
    discharge_inputs = read('campaign-code/theory372/root/local-discharge-relations-v1.json')['rows']
    discharge_edges = [e for e in additions['edges'] if e['kind'] == 'answers-binding-local-test']
    assert len(discharge_edges) == len(discharge_inputs) == 10
    expected_discharge = {(e['source'], e['target'], e['commitment_id']) for e in discharge_inputs}
    actual_discharge = {(e['source'], e['closed_facet_id'], e['parent_commitment_id']) for e in discharge_edges}
    assert actual_discharge == expected_discharge
    for e in discharge_edges:
        assert e['source'] in byid and e['target'] in allnodes
        assert e['semantic_executable'] is False and e['automatic_promotions'] == 0
        assert e['full_parent_closed'] is False
    publication = read('theory372-scoped-math-publication-v1.json')
    assert publication['new_counts'] == {c: len(additions[c]) for c in cols}
    assert publication['global_counts'] == {c: len(atlas[c]) for c in cols}
    assert atlas['active_search'] == 'theory372-search-current-v1.json'
    return dict(new_counts=publication['new_counts'], global_counts=publication['global_counts'],
                independent_target_digest=manifest['target_semantic_digest'], old_mathematical_constructions_replayed=0)


def independent_grammar(latest):
    chain = []
    seen = set()
    p = latest
    while True:
        assert p not in seen
        seen.add(p)
        m = read(p)
        chain.append(m)
        if 'parent_manifest' not in m:
            break
        assert pin(m['parent_manifest'])['sha256'] == m['parent_manifest_sha256']
        p = m['parent_manifest']
    chain.reverse()
    base = read(chain[0]['parent'])
    assert digest(base, True) == chain[0]['parent_digest']
    rows = list(base['productions'])
    seen = {r['id'] for r in rows}
    previous = None
    for m in chain:
        assert len(rows) == m['parent_length']
        if previous is not None:
            assert m['parent_target_digest'] == previous
        raw = (ROOT / m['delta_path']).read_bytes()
        assert sha256(raw).hexdigest() == m['delta_sha256']
        addition = [json.loads(b) for b in raw.splitlines()]
        assert len(addition) == m['delta_length']
        for r in addition:
            assert r['ordinal'] == len(rows) and r['payload']['id'] not in seen
            seen.add(r['payload']['id'])
            rows.append(r['payload'])
        assert len(rows) == m['target_length']
        previous = m['target_digest']
    assert digest(rows, True) == previous
    return rows, chain[-1]


def grammar_coordinates():
    byid = {r['id']: r for r in read(RECORD_PATH)['records']}
    rows, gm = independent_grammar('atlas-deltas/theory372/grammar-manifest.json')
    new = rows[gm['parent_length']:]
    scoped = {i: r for i, r in byid.items() if r['record_kind'] == 'scoped-result'}
    assert len(new) == len(scoped) and {r['receiver_record_id'] for r in new} == set(scoped)
    for c in new:
        r = scoped[c['receiver_record_id']]
        assert c['guards'] == r['guards'] and c['authority_class'] == r['authority_class']
        assert c['native_binding'] is None and c['semantic_executable'] is False and c['automatic_promotions'] == 0
    cm = read('theory372-coordinate-delta.json')
    parent = read('theory371-coordinate-delta.json')
    verify_pin(cm['parent_manifest'])
    assert cm['parent_count'] == parent['target_count']
    assert cm['parent_delta'] == parent['jsonl'] and cm['parent_delta_sha256'] == parent['jsonl_sha256']
    cr = [json.loads(b) for b in (ROOT / cm['jsonl']).read_bytes().splitlines()]
    assert cr == cm['records'] and len(cr) == cm['new_count']
    assert cm['target_count'] == cm['parent_count'] + len(cr)
    assert pin(cm['jsonl'])['sha256'] == cm['jsonl_sha256'] and digest(cr, True) == cm['digest']
    assert len({c['id'] for c in cr}) == len(cr)
    for c in cr:
        r = byid[c['carrier']]
        assert c['guards'] == r['guards'] and c['evidence'] == r['evidence'] and c['authority'] == r['authority_class']
        assert c['exact'] is True and c['semantic_executable'] is False and c['automatic_promotions'] == 0
    contracts = read('theory372-mechanism-contracts-v1.json')
    assert contracts['contracts'] == new and contracts['new_native_rules'] == contracts['new_native_interfaces'] == 0
    return dict(new_written_contracts=len(new), grammar_target=len(rows), new_coordinates=len(cr),
                coordinate_target=cm['target_count'], new_native_rules=0, new_native_interfaces=0)


def current_library():
    cfg = read('theory372-search-current-v1.json')
    assert (ROOT / 'search-current.json').read_bytes() == (ROOT / 'theory372-search-current-v1.json').read_bytes()
    assert (ROOT / 'search-manual.md').read_bytes() == (ROOT / 'theory372-search-manual-v1.md').read_bytes()
    predecessor = read('theory371-search-current-v1.json')
    assert cfg['backend'] == predecessor['backend'] == 'theory368_live_search_current'
    assert cfg['data'] == predecessor['data']
    assert cfg['reviewed_frontier']['native_execution'] is False and cfg['reviewed_frontier']['automatic_promotions'] == 0
    for p in cfg['reviewed_frontier']['operator_dependencies']:
        verify_pin(p)
    verify_pin(cfg['reviewed_frontier']['manifest'])
    m = read(cfg['reviewed_frontier']['manifest']['path'])
    old = read('atlas-deltas/theory371/reviewed-frontier-manifest-v1.json')
    assert m['libraries'][:-1] == old['libraries'] and m['libraries'][-1]['campaign'] == 'Theory372'
    cumulative = []
    for l in m['libraries']:
        verify_pin(l['admission'])
        verify_pin(l['records'])
        cumulative += read(l['records']['path'])['records']
    publication = read('theory372-scoped-math-publication-v1.json')
    assert len({r['id'] for r in cumulative}) == len(cumulative) == publication['cumulative_reviewed_records']
    assert sum(r['record_kind'] == 'scoped-result' for r in cumulative) == publication['cumulative_scoped']
    assert sum(r['record_kind'] == 'pending-question' for r in cumulative) == publication['cumulative_pending']
    assert publication['new_native_rules'] == publication['new_native_interfaces'] == publication['automatic_promotions'] == 0
    for ref in cfg['recurrent_lanes']['corpus']:
        assert (ROOT / ref).is_file(), ref
    manual = (ROOT / 'theory372-search-manual-v1.md').read_text()
    assert all('{' + key + '}' not in manual for key in ['total', 'scoped', 'pending'])
    assert str(len(cumulative)) in manual and '427' in manual and '439' in manual
    return dict(cumulative_records=len(cumulative), cumulative_scoped=publication['cumulative_scoped'],
                cumulative_pending=publication['cumulative_pending'], Source_data_unchanged=True,
                native_rules=427, native_interfaces=439, full_Source_owner_boots=0)


def actual_address_queries():
    cfg = read('theory372-search-current-v1.json')
    manifest = read(cfg['reviewed_frontier']['manifest']['path'])
    rows = [r for l in manifest['libraries'] for r in read(l['records']['path'])['records']]
    newids = {r['id'] for r in read(RECORD_PATH)['records']}
    parents = {q['commitment_id'] for q in read('campaign-code/theory372/execution-scope-v1.json')['questions']}
    token_rows = [(r, set(re.findall(r'[a-z0-9]+', canonical(r).decode().casefold()))) for r in rows]
    owner = ReviewedFrontier(cfg)
    receipts = []
    try:
        assert set(owner.info()['ids']) == {r['id'] for r in rows}
        # New records and all broad parents exercise the changed dependency.
        # Existing record addresses are checked by the cumulative info manifest;
        # their unchanged historical owner controls are not replayed.
        for q in sorted(newids) + sorted(parents):
            terms = set(re.findall(r'[a-z0-9]+', q.casefold()))
            hits = []
            for r, words in token_rows:
                exact = q in [r['id'], *r['parents']]
                overlap = terms & words
                if exact or overlap:
                    hits.append((1000 * exact + len(overlap), r['id'], exact))
            hits.sort(key=lambda h: (-h[0], h[1]))
            result = owner.query(q, 4)
            assert result['full_eligible_order'] == [h[1] for h in hits]
            assert result['eligible_records'] == len(hits) and len(result['matches']) == min(4, len(hits))
            assert [r['id'] for r in result['matches']] == [h[1] for h in hits[:4]]
            for k in ['native_checker_calls', 'Source_instances', 'atlas_mutations', 'automatic_promotions']:
                assert result[k] == 0
            assert result['native_input_inferred'] is result['receiver_scope_binding'] is False
            if q in newids:
                assert any(h[1] == q and h[2] for h in hits)
            else:
                assert {r['id'] for r in rows if q in r['parents']} == {h[1] for h in hits if h[2]}
            receipts.append(dict(query=q, eligible=len(hits), full_order_sha256=digest([h[1] for h in hits]),
                                 exact_matches=sum(h[2] for h in hits), displayed_ids=[r['id'] for r in result['matches']]))
        owner.verify()
    finally:
        owner.close()
    ref = freeze_receipt('all-address-queries-v1.json', dict(rows=receipts, new_record_queries=len(newids),
                         parent_queries=len(parents), cumulative_ID_set_size=len(rows), Source_instances=0,
                         automatic_promotions=0, qualification='Changed reviewed pool only; old owner fixture controls are frozen predecessor evidence.'))
    return dict(queries=len(receipts), new_record_queries=len(newids), inherited_parent_queries=len(parents),
                cumulative_ID_set_size=len(rows), full_eligible_orders_independently_checked=True, receipt=ref)


def documented_recipes():
    manual = (ROOT / 'theory372-search-manual-v1.md').read_text()
    commands = [line.strip() for line in manual.splitlines() if line.startswith('./campaign-code/theory361/run-python.sh')]
    assert commands
    results = []
    publication = read('theory372-scoped-math-publication-v1.json')
    newids = {r['id'] for r in read(RECORD_PATH)['records']}
    for cmd in commands:
        args = shlex.split(cmd)
        p = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, timeout=55)
        assert p.returncode == 0, (cmd, p.returncode, p.stderr[:500])
        x = json.loads(p.stdout)
        if 'info' in args:
            assert x['records'] == publication['cumulative_reviewed_records'] and x['native_execution'] is False
            facts = dict(records=x['records'])
        else:
            arm = x['result']['reviewed_frontier']
            assert arm['Source_instances'] == arm['native_checker_calls'] == 0
            facts = dict(query=arm['query'], eligible=arm['eligible_records'], shown=[r['id'] for r in arm['matches']])
            if arm['query'] in newids:
                assert any(r['id'] == arm['query'] and r['exact_address'] for r in arm['matches'])
        results.append(dict(command=cmd, status='PASS', facts=facts, output_sha256=sha256(p.stdout.encode()).hexdigest()))
    ref = freeze_receipt('documented-recipes-v1.json', dict(recipes=results, Source_instances=0, automatic_promotions=0))
    return dict(documented_recipes=len(commands), actual_current_backend=True, receipt=ref)


def size_gate():
    p = subprocess.run(['git', 'status', '--porcelain=v1', '-z', '--untracked-files=all'], cwd=ROOT,
                       capture_output=True, check=True)
    paths = []
    for entry in p.stdout.split(b'\0'):
        if not entry:
            continue
        literal = entry[3:].decode()
        f = ROOT / literal
        if f.is_file():
            paths.append((literal, f.stat().st_size))
    assert paths
    oversize = [(p, n) for p, n in paths if n >= 100_000_000]
    assert not oversize, oversize
    return dict(checked_current_changed_files=len(paths), limit_exclusive_bytes=100_000_000,
                largest=sorted(paths, key=lambda row: -row[1])[:8],
                bound='Actual current changed files; root repeats staging gate if later writes change this set.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--checks', choices=['structure', 'search', 'all'], default='all')
    parser.add_argument('--receipt', default='checks-v1.json')
    args = parser.parse_args()
    checks = []
    structure = [('exact-root-admission-guards-contained-evidence-and-three-fresh-reviews', admissions_and_pins),
                 ('independent-written-atlas-append-and-target', atlas_append),
                 ('independent-written-grammar-and-coordinate-append', grammar_coordinates),
                 ('current-cumulative-library-and-native-boundaries', current_library),
                 ('actual-individual-GitHub-file-size-gate', size_gate)]
    search = [('new-record-and-all-parent-current-search-ordering', actual_address_queries),
              ('documented-current-reviewed-recipes', documented_recipes)]
    for ident, fn in (structure if args.checks == 'structure' else search if args.checks == 'search' else structure + search):
        try:
            checks.append(dict(id=ident, status='PASS', facts=fn()))
        except Exception as e:
            checks.append(dict(id=ident, status='FAIL', error=type(e).__name__ + ': ' + str(e)))
        print(ident, checks[-1]['status'], flush=True)
    report = dict(schema='Theory372PublicationIndependentChecks-v1',
                  status='PASS' if all(c['status'] == 'PASS' for c in checks) else 'FAIL', checks=checks,
                  checker=pin(Path(__file__).relative_to(ROOT)), Source_instances=0, automatic_promotions=0,
                  authoritative_mutations=0, mirror_mutations=0, git_mutations=0,
                  qualification='Structural and operational checks only. Root receiver-local mathematics and complete continuity checks are separately required.')
    ref = freeze_receipt(args.receipt, report)
    print(json.dumps(dict(status=report['status'], receipt=ref,
                         failures=[c['id'] for c in checks if c['status'] == 'FAIL']), sort_keys=True), flush=True)
    return 0 if report['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
