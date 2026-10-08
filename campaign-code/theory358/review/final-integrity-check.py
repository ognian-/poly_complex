"""Read-only physical and append-only publication audit; no native constructors."""
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[3]
BASELINE = '16952bedd1a1fac8336b15a09edff81786710b05'
RUNTIME_SHA = '020e39beb680f1cac00cf20731f6d97c7d57f1580c0ac7cecd5ab7fc0402844a'
COLS = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')
errors = []
checked = []
cache = {}


def check(ok, what, **details):
    if not ok:
        errors.append(dict(check=what, **details))
    return ok


def digest(path):
    p = (ROOT / path).resolve()
    if p not in cache:
        h = hashlib.sha256()
        with p.open('rb') as f:
            for chunk in iter(lambda: f.read(1048576), b''):
                h.update(chunk)
        cache[p] = h.hexdigest()
    return cache[p]


def pin(path, expected, owner):
    try:
        actual = digest(path)
    except OSError as e:
        return check(False, 'missing pinned file', path=path, owner=owner, error=str(e))
    checked.append(dict(path=path, expected=expected, actual=actual, owner=owner))
    return check(actual == expected, 'physical digest mismatch', path=path,
                 owner=owner, expected=expected, actual=actual)


def read(path):
    return json.loads((ROOT / path).read_text())


def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=True)


def value_sha(x):
    return hashlib.sha256(canonical(x).encode('ascii')).hexdigest()


def refs(x, owner):
    if isinstance(x, dict):
        if isinstance(x.get('path'), str) and re.fullmatch(r'[a-f0-9]{64}', str(x.get('sha256', ''))):
            pin(x['path'], x['sha256'], owner)
        for key, value in x.items():
            if key in ('artifact_hashes', 'root_packet_hashes') and isinstance(value, dict):
                for path, expected in value.items():
                    if isinstance(expected, str) and re.fullmatch(r'[a-f0-9]{64}', expected):
                        pin(path, expected, owner)
            if key.endswith('_path') and isinstance(value, str):
                expected = x.get(key[:-5] + '_sha256')
                if isinstance(expected, str) and re.fullmatch(r'[a-f0-9]{64}', expected):
                    pin(value, expected, owner)
            refs(value, owner)
    elif isinstance(x, list):
        for value in x:
            refs(value, owner)


def lines(path):
    with (ROOT / path).open() as f:
        return [json.loads(s) for s in f if s.strip()]


def prior_atlas_files(path):
    """Physical files in the parent chain, only for an exact new-ID scan."""
    paths = []
    seen = set()
    while path not in seen:
        seen.add(path)
        manifest = read(path)
        if isinstance(manifest.get('deltas'), dict):
            paths.extend(d['path'] for d in manifest['deltas'].values())
            path = manifest.get('parent_manifest', manifest.get('parent'))
            if path:
                continue
        paths.append(path)
        break
    return sorted(set(paths))


def main():
    manifest_path = 'theory358-runtime-dependencies.json'
    manifest = read(manifest_path)
    pin(manifest_path, RUNTIME_SHA, 'active runtime')
    pins = manifest['pins']
    check(len(pins) == 2529, 'runtime pin count', actual=len(pins), expected=2529)
    check(len({r['path'] for r in pins}) == len(pins), 'duplicate runtime pin paths')
    refs(pins, 'active runtime 2529 pins')
    source = (ROOT / 'apoly/theory358_services.py').read_text()
    tree = ast.parse(source)
    assignments = {n.targets[0].id: ast.literal_eval(n.value) for n in tree.body
                   if isinstance(n, ast.Assign) and len(n.targets) == 1
                   and isinstance(n.targets[0], ast.Name)
                   and n.targets[0].id in ('DEPENDENCY_SHA', 'DEPENDENCY_PATH', 'MODULES', 'OUTPUTS')}
    check(assignments['DEPENDENCY_SHA'] == RUNTIME_SHA, 'active service SHA literal')
    check(assignments['DEPENDENCY_PATH'] == manifest_path, 'active service manifest path')
    active = "DEPENDENCY_SHA = '" + RUNTIME_SHA + "'"
    check(source.count(active) == 1, 'sole activation literal')
    normalized = source.replace(active, "DEPENDENCY_SHA = 'PENDING'", 1)
    check(hashlib.sha256(normalized.encode()).hexdigest() == manifest['reviewed_unactivated_service']['sha256'],
          'service differs beyond reviewed activation')
    check(set(assignments['MODULES']) == set(assignments['OUTPUTS']) and len(assignments['MODULES']) == 10,
          'ten declared service families')

    freeze_reports = []
    for p in sorted((ROOT / 'campaign-code/theory358').rglob('*.json')):
        if ('freeze' in p.name or p.name == 'manifest.json') and not p.name.startswith('final-integrity'):
            rel = str(p.relative_to(ROOT))
            data = read(rel)
            before = len(checked)
            refs(data, rel)
            freeze_reports.append(dict(path=rel, sha256=digest(rel), physical_references=len(checked)-before))
    source_records = [
        'campaign-code/theory358/geometry/source-ledger.json',
        'campaign-code/theory358/frontier-sources/selected-source-reading.json',
        'campaign-code/theory358/frontier-sources/angular-primary-pin.json',
        'campaign-code/theory358/periods/primary-download-pins.json',
        'campaign-code/theory358/periods/period-source-advisory.json',
        'campaign-code/theory358/search/source-review.json',
    ]
    for p in source_records:
        refs(read(p), p)
    spans = []
    for name, record in read(source_records[0])['sources'].items():
        raw = (ROOT / record['path']).read_bytes().splitlines(keepends=True)
        for span in record['actually_read_spans']:
            actual = hashlib.sha256(b''.join(raw[span['start_line']-1:span['end_line']])).hexdigest()
            check(actual == span['span_sha256'], 'geometry selected source span', source=name, span=span)
            spans.append(dict(source=record['path'], start=span['start_line'], end=span['end_line'], actual=actual))
    for record in read(source_records[1])['reads']:
        path = record['physical_source']['path']
        raw = (ROOT / path).read_text().splitlines()
        for span in record['selected_read_ranges']:
            actual = hashlib.sha256(('\n'.join(raw[span['start_line']-1:span['end_line']])+'\n').encode()).hexdigest()
            check(actual == span['selected_text_sha256'], 'frontier selected source span', source=path, span=span)
            spans.append(dict(source=path, start=span['start_line'], end=span['end_line'], actual=actual))

    publications = []
    new_ids = {c: set() for c in COLS}
    totals = {c: 0 for c in COLS}
    totals.update(grammar=0, coordinates=0, works=0)
    previous_current = read('theory358-baseline.json')['data']
    for tag in ('theory358', 'theory358-addendum'):
        pp = tag+'-publication.json'
        publication = read(pp)
        refs(publication, pp)
        check(publication['parent'] == previous_current, 'publication parent chain', publication=tag)
        spec = read(publication['specification']['path'])
        refs(spec, publication['specification']['path'])
        current = publication['current']
        atlas = read(current['atlas'])
        parent = read(atlas['parent_manifest'])
        pin(atlas['parent_manifest'], atlas['parent_manifest_sha256'], current['atlas'])
        check(atlas['format_version'] == 2, 'atlas v2 format', publication=tag)
        check(atlas['parent_semantic_digest'] == parent['target_semantic_digest'], 'atlas semantic parent boundary', publication=tag)
        deltas = {}
        for col in COLS:
            d = atlas['deltas'][col]
            meta = atlas['collections'][col]
            pin(d['path'], d['file_sha256'], current['atlas'])
            rows = lines(d['path'])
            expected = list(range(meta['parent_length'], meta['target_length']))
            check([v['ordinal'] for v in rows] == expected, 'append-only atlas ordinals', publication=tag, collection=col)
            check(all(v['collection'] == col for v in rows), 'atlas collection labels', publication=tag, collection=col)
            check(len(rows) == d['record_count'] == meta['delta_length'] == publication['new_counts'][col], 'atlas delta count', publication=tag, collection=col)
            check(meta['parent_length'] == parent['collections'][col]['target_length'], 'atlas parent length', publication=tag, collection=col)
            check(meta['target_length'] == publication['global_counts'][col], 'atlas global length', publication=tag, collection=col)
            ids = [v['payload']['id'] for v in rows]
            check(len(ids) == len(set(ids)) and not new_ids[col].intersection(ids), 'duplicate publication IDs', publication=tag, collection=col)
            new_ids[col].update(ids)
            refs(rows, d['path'])
            check(all(v['payload'].get('automatic_promotions') == 0 for v in rows), 'atlas authority zero', publication=tag, collection=col)
            totals[col] += len(rows)
            deltas[col] = len(rows)

        grammar = read(current['grammar'])
        gp = read(grammar['parent_manifest'])
        pin(grammar['parent_manifest'], grammar['parent_manifest_sha256'], current['grammar'])
        pin(grammar['delta_path'], grammar['delta_sha256'], current['grammar'])
        gr = lines(grammar['delta_path'])
        check(grammar['format_version'] == 2 and grammar['parent_target_digest'] == gp['target_digest'], 'grammar parent boundary', publication=tag)
        check(grammar['parent_length'] == gp['target_length'], 'grammar parent length', publication=tag)
        check([v['ordinal'] for v in gr] == list(range(grammar['parent_length'], grammar['target_length'])), 'append-only grammar ordinals', publication=tag)
        check(len(gr) == grammar['delta_length'] == publication['grammar_added'], 'grammar added count', publication=tag)
        check(grammar['target_length'] == publication['grammar_total'], 'grammar total count', publication=tag)
        check([v['payload']['id'] for v in gr] == ['P'+str(i+1) for i in range(grammar['parent_length'], grammar['target_length'])], 'grammar ID ordinal agreement', publication=tag)
        refs(gr, grammar['delta_path'])
        coords = read(current['coordinates'])
        refs(coords, current['coordinates'])
        pin(coords['jsonl'], coords['jsonl_sha256'], current['coordinates'])
        pin(coords['parent_delta'], coords['parent_delta_sha256'], current['coordinates'])
        cp = read(coords['parent_manifest']['path'])
        cr = lines(coords['jsonl'])
        check(cr == coords['records'], 'coordinate JSONL/metadata agreement', publication=tag)
        check(coords['parent_count'] == cp['target_count'] and coords['target_count'] == coords['parent_count']+coords['new_count'], 'coordinate append-only count', publication=tag)
        check(len(cr) == coords['new_count'] == publication['coordinates_added'] and coords['target_count'] == publication['coordinate_total'], 'coordinate publication count', publication=tag)
        ccopy = {k: v for k, v in coords.items() if k != 'digest'}
        check(value_sha(ccopy) == coords['digest'], 'coordinate manifest semantic digest', publication=tag)
        for row in cr:
            check(value_sha({k: v for k, v in row.items() if k != 'semantic_hash'}) == row['semantic_hash'], 'coordinate record semantic digest', publication=tag, coordinate=row['id'])
        work = atlas['top_level_overlay']['phase_grouped_work_records']
        records = work['records']
        check(len(records) == work['count'] == publication['work_addresses'] == len(spec['works']), 'work count', publication=tag)
        check([v['work'] for v in records] == list(range(work['first'], work['last']+1)), 'work address order', publication=tag)
        refs(records, current['atlas']+' grouped works')
        for row in records:
            refs(read(row['evidence']['path']), row['evidence']['path'])
        totals['grammar'] += len(gr)
        totals['coordinates'] += len(cr)
        totals['works'] += len(records)
        publications.append(dict(tag=tag, new_counts=deltas, grammar=len(gr), coordinates=len(cr), works=len(records), work_first=work['first'], work_last=work['last'], current=current))
        previous_current = current
    expected_totals = dict(nodes=53, edges=72, higher_cells=0, proof_routes=30, residual_signatures=30, grammar=40, coordinates=21, works=31)
    check(totals == expected_totals, 'combined publication totals', actual=totals, expected=expected_totals)
    check(publications[1]['work_first'] == publications[0]['work_last']+1, 'initial/addendum work address adjacency')
    check(read('search-current.json')['data'] == previous_current, 'active search current publication data')
    old_files = prior_atlas_files(read('theory358-baseline.json')['data']['atlas'])
    pattern = r'"id"\s*:\s*"(?:'+ '|'.join(re.escape(i) for ids in new_ids.values() for i in sorted(ids)) + r')"'
    old_matches = subprocess.run(['rg', '--no-heading', '-l', pattern, *old_files], cwd=ROOT, text=True, capture_output=True)
    check(old_matches.returncode == 1, 'new atlas IDs collide with baseline physical parent chain', matches=old_matches.stdout, error=old_matches.stderr)

    lean_path = 'campaign-code/theory357/lean-receipt.json'
    lean = read(lean_path)
    lean_pins = {v['path']:v['sha256'] for v in pins}
    for p in (lean_path, lean['file']['path']):
        pin(p, lean_pins[p], 'selective Lean retained runtime pin')
        old = subprocess.check_output(['git', 'show', BASELINE+':'+p], cwd=ROOT)
        check(hashlib.sha256(old).hexdigest() == digest(p), 'selective Lean artifact changed from baseline', path=p)
    refs(lean, lean_path)
    added = subprocess.check_output(['git','diff','--name-only','--diff-filter=A',BASELINE,'--'],cwd=ROOT,text=True).splitlines()
    untracked = subprocess.check_output(['git','ls-files','--others','--exclude-standard'],cwd=ROOT,text=True).splitlines()
    added = sorted(set(added+untracked))
    sizes = sorted([dict(path=p,bytes=(ROOT/p).stat().st_size) for p in added if (ROOT/p).is_file()], key=lambda x:x['bytes'], reverse=True)
    oversized = [v for v in sizes if v['bytes'] >= 100000000]
    check(not oversized, 'new file reaches 100MB', files=oversized)
    return dict(schema='Theory358FinalIntegrityAdvisory-v1', authority='read-only physical/structural audit; root authoritative validation and closure remain required', automatic_promotions=0,
                baseline_commit=BASELINE, workspace_head=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
                status='passed' if not errors else 'failed', failures=errors, runtime=dict(sha256=RUNTIME_SHA,pins=len(pins),normalized_reviewed_service_unchanged=True),
                freeze_manifests=freeze_reports, selected_source_span_hashes=spans, publication=publications, combined_totals=totals,
                exact_new_id_scan_parent_files=len(old_files), selective_lean=dict(receipt_path=lean_path,sha256=digest(lean_path),file=lean['file'],scope=lean['scope'],unchanged_from_baseline=True,kernel_replayed=False),
                new_files=dict(count=len(sizes),threshold_bytes=100000000,oversized=oversized,largest=sizes[:8]),
                physical_pin_reference_checks=len(checked),unique_physical_files_hashed=len(cache), checked_references=checked,
                nonclaims=['No constructor or historical mathematical computation replayed','No new source theorem read or promoted','Full materialized atlas/grammar semantic digests were not recomputed; parent pins, append-only ordinals, IDs, delta bytes, coordinate digests and publication pins were checked'])


if __name__ == '__main__':
    result = main()
    out = ROOT/'campaign-code/theory358/review/final-integrity-advisory.json'
    if out.exists():
        raise ValueError('append-only advisory already exists')
    out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:result[k] for k in ('status','failures','runtime','combined_totals','physical_pin_reference_checks','unique_physical_files_hashed')},sort_keys=True))
