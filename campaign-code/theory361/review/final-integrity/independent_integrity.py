"""Independent publication/conservation byte review; no mathematics executes.

Only this advisory directory is writable. The supplied output must be new.
Historical alias mismatches are checked against explicit frozen resolutions.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from datetime import datetime, timezone
import argparse
import json
import re

ROOT = Path(__file__).resolve().parents[4]
OUTDIR = Path(__file__).resolve().parent
COLS = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')
DOCS = [
    'theory361-baseline.json', 'campaign-code/theory361/execution-scope.json',
    'theory361-publication.json', 'theory361-publication-spec.json',
    'theory361-compact-publication.json',
    'theory361-commitment-adjudication-v3.json',
    'theory361-question-context-v3.json',
    'theory361-source-context-manifest-v3.json',
    'theory361-source-excerpt-pin-refinement.json',
    'theory361-source-context-refinement.json',
    'theory361-candidate-evidence-refinement.json',
    'theory360-admission-evidence-refinement.json',
    'theory361-coordinate-delta.json',
    'theory361-compact-coordinate-delta.json',
    'theory361-compact-guard-refinement.json',
]

def read(p):
    return json.loads((ROOT / p).read_text())

def rawpin(p):
    b = (ROOT / p).read_bytes()
    return dict(path=p, sha256=sha256(b).hexdigest(), bytes=len(b))

def run(include_current):
    docs = DOCS + [f'evidence/Theory361-work-{n}-v1.json' for n in range(41698, 41736)]
    if include_current:
        docs += ['theory361-current-context-publication.json',
                 'theory361-coordinate-conventions.json',
                 'atlas-deltas/theory361-current/atlas/manifest.json']
    frozen = {p: rawpin(p) for p in docs}
    issues, checks, pins, hashcache = [], {}, {}, {}
    def ensure(test, label, detail=None):
        checks[label] = bool(test)
        if not test:
            issues.append(dict(check=label, detail=detail))
    def digest(p):
        if p not in hashcache:
            f = ROOT / p
            hashcache[p] = sha256(f.read_bytes()).hexdigest() if f.is_file() else None
        return hashcache[p]
    def walk(v, doc, loc=''):
        if isinstance(v, dict):
            for pathkey in ('path', 'snapshot'):
                if isinstance(v.get(pathkey), str) and isinstance(v.get('sha256'), str):
                    key = (v[pathkey], v['sha256'])
                    pins.setdefault(key, []).append(dict(document=doc, location=loc, bytes=v.get('bytes')))
            for k, a in v.items():
                walk(a, doc, loc + '/' + k)
        elif isinstance(v, list):
            for i, a in enumerate(v):
                walk(a, doc, loc + '/' + str(i))
    for p in docs:
        walk(read(p), p)
    historical = {}
    for res in read('theory360-admission-evidence-refinement.json')['resolutions']:
        old, archive = res['original_proposed_ref'], res['physical_frozen_draft']
        historical[(old['path'], old['sha256'])] = dict(
            classification='historical provisional reference; archived exact bytes',
            resolution=rawpin('theory360-admission-evidence-refinement.json'), archive=archive)
        ensure(digest(archive['path']) == archive['sha256'], 'archive_360_' + old['path'])
    res = read('theory361-candidate-evidence-refinement.json')
    archive = dict(path=res['exact_original_bytes_archived_at'], sha256=res['original_candidate_digest'])
    historical[('campaign-code/theory361/corpus/receiver-probes-proof.md', res['original_candidate_digest'])] = dict(
        classification='unsealed advisory candidate, not current admitted proof',
        resolution=rawpin('theory361-candidate-evidence-refinement.json'), archive=archive)
    ensure(digest(archive['path']) == archive['sha256'], 'archive_361_unsealed_candidate')
    er = read('theory361-source-excerpt-pin-refinement.json')
    bad = er['historical_diagnostic_pair']
    historical[(bad['path'], bad['sha256'])] = dict(
        classification='explicit invalid diagnostic pair; not a valid content pin',
        resolution=rawpin('theory361-source-excerpt-pin-refinement.json'))
    ensure(er['historical_bad_pair_not_promoted'] is True, 'historical_bad_excerpt_excluded')
    results = []
    for (p, h), locations in sorted(pins.items()):
        actual = digest(p)
        row = dict(path=p, expected_sha256=h, actual_sha256=actual, occurrences=locations)
        if actual == h:
            row['classification'] = 'exact current bytes'
            for loc in locations:
                if loc['bytes'] is not None:
                    ensure((ROOT / p).stat().st_size == loc['bytes'],
                           'pin_length_' + loc['document'] + ':' + loc['location'])
        elif p == 'discovery-frontier/commitments-v1.jsonl':
            bounds = {loc['bytes'] for loc in locations}
            ok = len(bounds) == 1 and None not in bounds
            size = next(iter(bounds)) if ok else 0
            raw = (ROOT / p).read_bytes()
            ok = ok and sha256(raw[:size]).hexdigest() == h and raw[size-1:size] == b'\n'
            ensure(ok, 'opening_ledger_exact_append_only_prefix')
            row.update(classification='exact bounded opening prefix of growing ledger', prefix_bytes=size)
        elif (p, h) in historical:
            row.update(historical[(p, h)])
            if (p, h) == (bad['path'], bad['sha256']):
                ensure(all(x['document'] == 'theory361-source-excerpt-pin-refinement.json'
                           and x['location'] == '/historical_diagnostic_pair' for x in locations),
                       'invalid_excerpt_pair_only_explicit_diagnostic')
        else:
            ensure(False, 'unresolved_raw_pin', row)
            row['classification'] = 'unresolved defect'
        results.append(row)
    scope = read('campaign-code/theory361/execution-scope.json')
    adjud = read('theory361-commitment-adjudication-v3.json')
    context = read('theory361-question-context-v3.json')
    sources = read('theory361-source-context-manifest-v3.json')
    Q = {r['commitment_id']: r for r in scope['questions']}
    A = {r['commitment_id']: r for r in adjud['rows']}
    C = {r['commitment_id']: r for r in context['rows']}
    ensure(len(Q) == len(A) == len(C) == 63 and set(Q) == set(A) == set(C), 'all63_ids_exact')
    conservation = []
    for cid, q in Q.items():
        r, z = A[cid], C[cid]
        ensure(r['opening_record'] == q, 'opening_record_exact_' + cid)
        for k in ('question', 'completion_test', 'original_registered_next_action', 'original_registration_sequence'):
            ensure(r.get(k) == q.get(k), 'original_' + k + '_' + cid)
        for k in ('question', 'completion_test', 'original_registered_next_action'):
            ensure(z.get(k) == q.get(k), 'context_original_' + k + '_' + cid)
        for k in ('dependencies', 'watch_inputs', 'watch_lines', 'retained_guards', 'retained_facets', 'source_ids', 'local_evidence'):
            ensure(all(v in r.get(k, []) for v in q.get(k, [])), 'literal_conservation_' + k + '_' + cid)
        for k in ('retained_facets', 'retained_guards', 'source_ids', 'pending_prospective_facets'):
            ensure(z.get(k) == r.get(k), 'context_current_' + k + '_' + cid)
        ensure(r['full_parent_closed'] is False and r['automatic_promotions'] == 0, 'parent_pending_' + cid)
        conservation.append(dict(commitment_id=cid, opening_record_exact=r['opening_record'] == q,
                                 full_parent_closed=r['full_parent_closed']))
    fs = adjud['new_parent_attached_facets']
    ids = {f['facet_id'] for f in fs}
    ensure(len(fs) == len(ids) == 33, 'all33_facets')
    distinct = set()
    literal = 0
    for cid, r in A.items():
        for summary in r['new_facets_from_theory361']:
            literal += 1
            distinct.add((summary.split(': ', 1)[0], cid))
    declared = {(f['facet_id'], p) for f in fs for p in f['parents']}
    ensure(len(declared) == len(distinct) == 146 and distinct == declared, 'all146_distinct_attachments')
    for f in fs:
        for p in f['parents']:
            admitted = sum((A[p].get(k, []) for k in ('accepted_actual_math_facets', 'accepted_cross_facets', 'accepted_source_facets')), [])
            ensure(f in admitted, 'current_facet_exact_' + f['facet_id'] + '_' + p)
    ensure(len(sources['sources']) == len({r['source_id'] for r in sources['sources']}) == 86, 'all86_source_identities')
    ensure(len({r['physical_source']['path'] for r in sources['sources']}) == 67, 'all67_physical_source_paths')
    old = read('theory361-source-context-manifest-v2.json')['historical_sources']
    ensure(old == sources['historical_sources'] and len(old) == 81, 'all81_historical_source_rows_exact')
    for cid, row in A.items():
        ensure(set(row['source_ids']) <= {r['source_id'] for r in sources['sources']}, 'source_ids_resolve_' + cid)
    guard = read('theory361-compact-guard-refinement.json')
    byid = {f['facet_id']: f for f in fs}
    for g in guard['interpretations']:
        ensure(g['historical_prospect_guards'] == byid[g['facet_id']]['guards'], 'historical_guard_exact_' + g['facet_id'])
    ensure(guard['mathematical_rows_rewritten'] == 0 and guard['automatic_promotions'] == 0, 'guard_refinement_additive')
    atlas = []
    def atlas_chain(p):
        m = read(p)
        if 'parent_manifest' in m:
            pp = m['parent_manifest']
            ensure(digest(pp) == m['parent_manifest_sha256'], 'atlas_parent_raw_' + p)
            pm = read(pp)
            ensure(m['parent_semantic_digest'] == pm['target_semantic_digest'], 'atlas_parent_declared_semantic_' + p)
            for col in COLS:
                ensure(m['collections'][col]['parent_length'] == pm['collections'][col]['target_length'],
                       'atlas_chain_count_' + p + '_' + col)
            atlas_chain(pp)
        else:
            ensure(digest(m['parent']) == m['parent_file_sha256'], 'atlas_root_parent_raw_' + p)
        atlas.append(dict(manifest=rawpin(p), parent=m.get('parent_manifest', m.get('parent'))))
    final_atlas = 'atlas-deltas/theory361-current/atlas/manifest.json' if include_current else 'atlas-deltas/theory361-compact/atlas/manifest.json'
    atlas_chain(final_atlas)
    atlas_added = Counter()
    for p in ['atlas-deltas/theory361/atlas/manifest.json', 'atlas-deltas/theory361-compact/atlas/manifest.json'] + ([final_atlas] if include_current else []):
        m = read(p)
        for col in COLS:
            d, meta = m['deltas'][col], m['collections'][col]
            ensure(digest(d['path']) == d['file_sha256'], 'atlas_delta_raw_' + p + '_' + col)
            rows = [json.loads(x) for x in (ROOT / d['path']).read_text().splitlines()]
            ensure(len(rows) == d['record_count'] == meta['delta_length'], 'atlas_delta_count_' + p + '_' + col)
            ensure(meta['parent_length'] + len(rows) == meta['target_length'], 'atlas_target_count_' + p + '_' + col)
            ensure(all(x['collection'] == col and x['ordinal'] == meta['parent_length'] + i for i, x in enumerate(rows)),
                   'atlas_new_ordinals_' + p + '_' + col)
            atlas_added[col] += len(rows)
    grammar = []
    def grammar_chain(p):
        m = read(p)
        if 'parent_manifest' in m:
            pp = m['parent_manifest']; pm = read(pp)
            ensure(digest(pp) == m['parent_manifest_sha256'], 'grammar_parent_raw_' + p)
            ensure(m['parent_target_digest'] == pm['target_digest'], 'grammar_parent_declared_semantic_' + p)
            ensure(m['parent_length'] == pm['target_length'], 'grammar_chain_count_' + p)
            grammar_chain(pp)
        else:
            ensure((ROOT / m['parent']).is_file(), 'grammar_root_parent_exists_' + p)
        grammar.append(rawpin(p))
    grammar_chain('atlas-deltas/theory361-compact/grammar-manifest.json')
    grammar_added = 0
    for p in ['atlas-deltas/theory361/grammar-manifest.json', 'atlas-deltas/theory361-compact/grammar-manifest.json']:
        m = read(p); rows = [json.loads(x) for x in (ROOT / m['delta_path']).read_text().splitlines()]
        ensure(digest(m['delta_path']) == m['delta_sha256'], 'grammar_delta_raw_' + p)
        ensure(len(rows) == m['delta_length'] and m['parent_length'] + len(rows) == m['target_length'], 'grammar_delta_count_' + p)
        ensure(all(x['ordinal'] == m['parent_length'] + i for i, x in enumerate(rows)), 'grammar_new_ordinals_' + p)
        grammar_added += len(rows)
    ensure(grammar_added == 45, '45_grammar_added')
    coord_added = 0
    for p in ['theory361-coordinate-delta.json', 'theory361-compact-coordinate-delta.json']:
        m = read(p); rows = [json.loads(x) for x in (ROOT / m['jsonl']).read_text().splitlines()]
        ensure(digest(m['jsonl']) == m['jsonl_sha256'], 'coordinate_delta_raw_' + p)
        ensure(digest(m['parent_delta']) == m['parent_delta_sha256'], 'coordinate_parent_delta_raw_' + p)
        ensure(len(rows) == len(m['records']) == m['new_count'] and m['parent_count'] + len(rows) == m['target_count'], 'coordinate_delta_count_' + p)
        ensure(rows == m['records'], 'coordinate_jsonl_records_exact_' + p)
        coord_added += len(rows)
    ensure(coord_added == 12, '12_coordinates_added')
    workpins = []
    for n in range(41698, 41736):
        ev = f'evidence/Theory361-work-{n}-v1.json'; wp = f'work-{n}.md'; e = read(ev)
        ensure(e['work'] == n and e['automatic_promotions'] == 0, 'work_evidence_address_' + str(n))
        ensure(e['authority'] in ('recovery address; not an additional independent theorem',
                                 'recoveryaddress notadditionalindependenttheorem'),
               'work_not_independent_theorem_' + str(n))
        ensure((ROOT / wp).is_file(), 'work_markdown_exists_' + str(n))
        if (ROOT / wp).is_file():
            for link in re.findall(r'\]\(([^)]+)\)', (ROOT / wp).read_text()):
                ensure((ROOT / link).is_file(), 'work_link_exists_' + str(n) + '_' + link)
            workpins += [rawpin(ev), rawpin(wp)]
    if include_current:
        overlay = read(final_atlas)['top_level_overlay']
        for k, p in [('current_root_adjudication', 'theory361-commitment-adjudication-v3.json'),
                     ('current_original_question_context', 'theory361-question-context-v3.json'),
                     ('current_source_context', 'theory361-source-context-manifest-v3.json'),
                     ('current_compact_guard_refinement', 'theory361-compact-guard-refinement.json')]:
            ensure(overlay[k] == {k: v for k, v in rawpin(p).items() if k != 'bytes'}, 'current_pointer_' + k)
        ensure(overlay['grammar'] == 'atlas-deltas/theory361-compact/grammar-manifest.json', 'current_compact_grammar')
        ensure(overlay['coordinate_registry'] == dict(metadata='theory361-compact-coordinate-delta.json',
                 delta='theory361-compact-coordinate-delta.jsonl', count=1455), 'current_compact_coordinates')
        ensure(read('theory361-coordinate-conventions.json')['compact_cylinder']['coordinate_id'] == 'coord-t361-cone-pairing', 'current_cylinder_coordinate_exists')
        pub = read('theory361-current-context-publication.json')
        ensure(pub['mathematical_rows_added'] == pub['mathematical_rows_rewritten'] == 0, 'current_overlay_zero_mutation')
    ensure(all(rawpin(p) == frozen[p] for p in docs), 'reviewed_documents_stable_during_scan')
    return dict(schema='Theory361IndependentFinalIntegrityAdvisory-v1',
        created_at_utc=datetime.now(timezone.utc).isoformat(), adjudicated_by='independent advisory reviewer; root admissions only',
        automatic_promotions=0, include_current_overlay=include_current,
        checker=rawpin(str(Path(__file__).resolve().relative_to(ROOT))),
        authority='raw byte/declared parent chain/count/conservation inspection; no constructors, prior-proof replay, new source theorem import or formal proof',
        limitations=['Ancestor raw manifest links and declared semantic chains were checked; old collection semantic digests and proofs were not recomputed.',
                     'Guard refinement receives semantic review against written root proof, not a new geometric proof.',
                     'Campaign closure, live runtime evaluation, ledger closure and successor baseline are separate root responsibilities.'],
        counts=dict(full_questions=63, distinct_facets=33, distinct_parent_attachments=len(declared),
                    literal_summary_entries=literal, source_identities=86, physical_source_paths=67,
                    grammar_added=grammar_added, coordinates_added=coord_added, work_records=38,
                    atlas_added=dict(atlas_added)),
        frozen_documents=list(frozen.values()), raw_pin_audit=results, conservation=conservation,
        atlas_parent_chain=atlas, grammar_parent_chain=grammar, works=workpins,
        checks=checks, defects=issues, all_checks_pass=not issues)

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--include-current', action='store_true')
    parser.add_argument('--output', required=True)
    args = parser.parse_args()
    target = (OUTDIR / args.output).resolve()
    if target.parent != OUTDIR or target.exists():
        raise SystemExit('Output must be a new file in this advisory directory')
    report = run(args.include_current)
    target.write_text(json.dumps(report, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(output=str(target.relative_to(ROOT)), sha256=sha256(target.read_bytes()).hexdigest(),
                         all_checks_pass=report['all_checks_pass'], defects=report['defects'],
                         counts=report['counts'], raw_pin_pairs=len(report['raw_pin_audit']),
                         checks=len(report['checks']))))
