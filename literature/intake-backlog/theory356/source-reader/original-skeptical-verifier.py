"""Read-only reconstruction; output is confined to this advisory directory."""
import collections
import hashlib
import json
import re
from pathlib import Path

R = Path('/home/ogi-agent/github/poly_complex')
O = Path('/tmp/theory356-backlog')
OUT = Path('/tmp/theory356-backlog-skeptic')

def canon(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()

def digest(value):
    return hashlib.sha256(canon(value)).hexdigest()

def rows(path):
    return [json.loads(line) for line in Path(path).read_text().splitlines() if line.strip()]

pin_count = 0
def check_pin(pin):
    global pin_count
    p = Path(pin['path'])
    if not p.is_absolute():
        p = R / p
    raw = p.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == pin['sha256'], str(p)
    if 'bytes' in pin:
        assert len(raw) == pin['bytes'], str(p)
    pin_count += 1

def library(name):
    root = R / 'literature' / name
    manifests = sorted([json.loads(p.read_text()) for p in (root/'validated').glob('*.json')], key=lambda m:m['sequence'])
    assert [m['sequence'] for m in manifests] == list(range(1, len(manifests)+1))
    heads = {'readings': {}, 'mechanisms': {}}
    locations = {'readings': {}, 'mechanisms': {}}
    counts = collections.Counter()
    seen = set()
    prefix_heads = None
    for m in manifests:
        for pin in m['shards']:
            key = (pin['path'], pin['sha256'])
            if key in seen:
                continue
            seen.add(key)
            check_pin(pin)
            kind = pin['kind']
            assert kind in heads
            id_key = 'paper_id' if kind == 'readings' else 'mechanism_id'
            for line, raw in enumerate(Path(pin['path']).read_text().splitlines(), 1):
                if not raw.strip():
                    continue
                row = json.loads(raw)
                identifier = row[id_key]
                old = heads[kind].get(identifier)
                if old is None:
                    assert 'supersedes_sha256' not in row
                else:
                    assert row.get('supersedes_sha256') == digest(old)
                    assert row.get('correction_reason', '').strip()
                counts[kind] += 1
                heads[kind][identifier] = row
                locations[kind][identifier] = {
                    'kind':kind, 'path':str(Path(pin['path']).relative_to(R)),
                    'sha256':pin['sha256'], 'line':line,
                    'record_sha256':digest(row), 'validated_sequence':m['sequence']}
        if m['sequence'] == 471:
            prefix_heads = {k:dict(v) for k,v in heads.items()}
    assignment_manifest = json.loads((root/'assignments-manifest.json').read_text())
    assignments = {}
    sources = {}
    for pin in assignment_manifest['assignments']:
        check_pin(pin)
        a = json.loads(Path(pin['path']).read_text())
        assignments[a['assignment_id']] = a
        for s in a['sources']:
            assert s['paper_id'] not in sources
            sources[s['paper_id']] = s
    return {'root':root, 'heads':heads, 'locations':locations,
            'prefix_heads':prefix_heads, 'manifests':manifests,
            'raw_counts':dict(counts), 'assignments':assignments, 'sources':sources}

S = library('september-2026')
T = library('october-2026-high-value')
sr, sc = S['heads']['readings'], S['heads']['mechanisms']
tr, tc = T['heads']['readings'], T['heads']['mechanisms']
ik = json.loads((R/'literature/september-2026/snapshots/phase-ik-manifest.json').read_text())
assert digest(S['manifests'][:471]) == ik['validated_shard_manifest_digest']
ik_rows = {r['paper_id']:r for r in rows(R/'literature/september-2026/snapshots/phase-ik-reading-ledger.jsonl') if r['status'] != 'pending'}
ik_cards = {c['mechanism_id']:c for c in rows(R/'literature/september-2026/snapshots/phase-ik-mechanism-backlog.jsonl')}
assert set(ik_rows) == set(S['prefix_heads']['readings'])
assert set(ik_cards) == set(S['prefix_heads']['mechanisms'])
assert all(r['reading_receipt_sha256'] == digest(sr[p]) == digest(S['prefix_heads']['readings'][p]) for p,r in ik_rows.items())
assert all(digest(c) == digest(sc[p]) == digest(S['prefix_heads']['mechanisms'][p]) for p,c in ik_cards.items())
new_s = set(sr)-set(ik_rows)
overlap = set(sr)&set(tr)
new_t = set(tr)-set(sr)
target = new_s | new_t
assert len(new_s) == 1298 and len(overlap) == 279 and len(new_t) == 1554 and len(target) == 2852

manifest = json.loads((O/'entry-manifest.json').read_text())
for pin in manifest['artifacts'] + manifest['code_pins'] + [manifest['phase_ik_boundary'], manifest['recovery_boundary']]:
    check_pin(pin)
entries = rows(O/'post-takeover-entries.jsonl')
assert len(entries) == len({e['paper_id'] for e in entries}) == 2852
assert {e['paper_id'] for e in entries} == target
slot_counts = collections.Counter()
groups = collections.defaultdict(list)
card_ids = set()
for e in entries:
    d = S if e['library_root'].endswith('september-2026') else T
    p = e['paper_id']
    r = d['heads']['readings'][p]
    assert e['canonical_reading'] == d['locations']['readings'][p]
    assert e['assignment_id'] == r['assignment_id']
    check_pin(e['source_assignment_pin'])
    a = json.loads(Path(e['source_assignment_pin']['path']).read_text())
    assert a == d['assignments'][r['assignment_id']]
    assert p in a['paper_ids']
    refs = [d['locations']['mechanisms'][k] for k in r['mechanism_ids']]
    assert e['mechanism_refs'] == refs
    cs = [d['heads']['mechanisms'][k] for k in r['mechanism_ids']]
    assert all(c['paper_id'] == p for c in cs)
    assert e['main_result_count'] == len(r['main_results'])
    assert e['proof_map_count'] == len(r['proof_map'])
    assert e['card_count'] == len(cs)
    assert e['contact_rows'] == sum(len(c['atlas_hypotheses']) for c in cs)
    assert e['reading_depth'] == r['reading_depth']
    assert e['automatic_promotions'] == 0
    assert not e['fresh_source_reading_claimed'] and not e['mathematical_completeness_claimed']
    slot_counts['main_results'] += len(r['main_results'])
    slot_counts['proof_map'] += len(r['proof_map'])
    group = 'september_post_ik' if d is S else 'openai' if p.startswith('openai-math:') else 'wave_new'
    groups[group].append(e)
    card_ids.update(r['mechanism_ids'])
assert len(card_ids) == 11585
assert sum(e['contact_rows'] for e in entries) == 638
zero = rows(O/'zero-card-relation-questions.jsonl')
recovery = rows(O/'proof-map-recovery-questions.jsonl')
assert {e['paper_id'] for e in entries if not e['card_count']} == {e['paper_id'] for e in zero}
assert len(zero) == 1430 and len(recovery) == 151
assert {q['paper_id'] for q in recovery} == {q['paper_id'] for q in zero if q['original_proof_map']}
for q in zero:
    d = S if q['paper_id'] in new_s else T
    r = d['heads']['readings'][q['paper_id']]
    for dest, src in [('original_main_results','main_results'), ('original_proof_map','proof_map'),
                      ('original_source_anchors','source_anchors'), ('original_limitations','limitations'),
                      ('original_unread_parts','unread_parts'), ('original_disposition','disposition'),
                      ('original_reopening_condition','reopening_condition')]:
        assert q[dest] == r[src]
    assert not q['fresh_source_reading_claimed'] and not q['independent_verification_claimed']

inv = rows(T['root']/'inventory.jsonl')
wave_inv = rows(T['root']/'inventory-waves.jsonl')
ai_inv = rows(T['root']/'inventory-openai.jsonl')
assert len(inv) == len({r['paper_id'] for r in inv}) == 1833
assert {r['paper_id'] for r in inv} == set(tr)
assert {r['paper_id'] for r in wave_inv} | {r['paper_id'] for r in ai_inv} == set(tr)
assert len(wave_inv) == 1111 and len(ai_inv) == 722
memberships = rows(T['root']/'wave-memberships.jsonl')
ledger_pins = {m['manifest']['path']:m['manifest'] for m in memberships}
ledger_rows = {}
for path, pin in ledger_pins.items():
    check_pin(pin)
    ledger_rows[path] = rows(R/path)
assert set(ledger_pins) == {'../poly-assist/corpus-runs/wave44-manifest.jsonl', '../poly-assist/corpus-runs/wave45-manifest.jsonl', '../poly-assist/corpus-runs/wave-45-manifest.jsonl'}
assert len(memberships) == sum(len(v) for v in ledger_rows.values()) == 1111
for m in memberships:
    assert m['manifest_row'] == ledger_rows[m['manifest']['path']][m['manifest_line']-1]
    assert m['selected_paper_id'] in tr
assert {m['base_id'] for m in memberships} == {r['base_id'] for r in wave_inv}
families = rows(T['root']/'families.jsonl')
assert len(families) == len({r['family_id'] for r in ai_inv}) == 372
assert {p for f in families for p in f['members']} == {r['paper_id'] for r in ai_inv}
# Catalogue-path coverage is metadata accounting, not a fresh source proof read.
catalogue = (R/'../openai/math/CONTENTS.md').read_text()
paths = set(re.findall(r'(preprints/[^/\s]+)/[^)\s]+\.pdf', catalogue))
expected_paths = {str(Path(r['source_dir']).relative_to('../openai/math')) for r in ai_inv}
assert paths == expected_paths and len(paths) == 722
check_pin(ai_inv[0]['release_refs']['CONTENTS.md'])

reuse = rows(T['root']/'reuse-provenance.jsonl')
assert len(reuse) == 279 and {r['paper_id'] for r in reuse} == overlap
diff_read = collections.Counter()
diff_card = collections.Counter()
reuse_card_ids = set()
for r in reuse:
    p = r['paper_id']
    assert r['prior_reading_sha256'] == digest(sr[p])
    assert r['adopted_reading_sha256'] == digest(tr[p])
    assert r['selected_source_files_sha256'] == digest(S['sources'][p]['source_files']) == digest(T['sources'][p]['source_files'])
    assert sr[p]['reading_depth'] == tr[p]['reading_depth']
    diff_read.update(k for k in set(sr[p])|set(tr[p]) if sr[p].get(k) != tr[p].get(k))
    for c in r['prior_mechanisms']:
        k = c['mechanism_id']
        assert c['canonical_sha256'] == digest(sc[k])
        assert k in tc
        reuse_card_ids.add(k)
        diff_card.update(f for f in set(sc[k])|set(tc[k]) if sc[k].get(f) != tc[k].get(f))
assert len(reuse_card_ids) == 1347
assert set(tc)&set(sc) == reuse_card_ids
assert set(diff_read) <= {'assignment_id', 'limitations', 'correction_reason', 'supersedes_sha256'}
assert set(diff_card) <= {'correction_reason', 'supersedes_sha256'}

packets = json.loads((O/'manual-gap-packets-pinned.json').read_text())
check_pin({'path':str(R/'theory356-blind-halo.json'), 'sha256':packets['blind_packet_sha256']})
actual = json.loads((O/'actual-source-spans-v2.json').read_text())
assert len(packets['packets']) == len(actual['actual_read_spans']) == 4
source_read_spans = []
for q in packets['packets']:
    check_pin(q['source_pin'])
    assert q['canonical_reading'] == T['locations']['readings'][q['paper_id']]
    lines = (R/q['source_pin']['path']).read_text().splitlines()
    n = 0
    for span in q['actual_read_spans']:
        assert 1 <= span['start_line'] <= span['end_line'] <= len(lines)
        n += span['end_line']-span['start_line']+1
    source_read_spans.append({'paper_id':q['paper_id'], 'unique_lines':n, 'source_pin':q['source_pin']})
assert sum(s['unique_lines'] for s in source_read_spans) == 342

inherited_adopted = sorted(set(tr)&set(ik_rows))
all_library_receipts = [('september-2026', sr[p]) for p in sorted(new_s)] + [('october-2026-high-value', tr[p]) for p in sorted(tr)]
full_slots = collections.Counter()
adopted_slots = collections.Counter()
for _, r in all_library_receipts:
    full_slots['main_results'] += len(r['main_results'])
    full_slots['proof_map'] += len(r['proof_map'])
for p in overlap:
    adopted_slots['main_results'] += len(tr[p]['main_results'])
    adopted_slots['proof_map'] += len(tr[p]['proof_map'])
assert len(inherited_adopted) == 9
assert len(set(tr)&new_s) == 270
assert len(all_library_receipts) == 3131
assert len({r['paper_id'] for _,r in all_library_receipts}) == 2861
assert full_slots == {'main_results':9995, 'proof_map':12140}
assert adopted_slots == {'main_results':871, 'proof_map':1188}
completion = {
    'schema':'Theory356CompleteLibraryCoverageDenominatorGuard-v1',
    'post_ik_mathematically_new_exact_ids':len(target),
    'completion_library_keyed_refs':len(all_library_receipts),
    'completion_distinct_exact_ids':len({r['paper_id'] for _,r in all_library_receipts}),
    'october_all_refs':len(tr),
    'october_adopted_refs':len(overlap),
    'october_adopted_from_post_ik_refs':len(set(tr)&new_s),
    'october_adopted_from_inherited_ik_refs':len(inherited_adopted),
    'october_adopted_from_inherited_ik_exact_ids':inherited_adopted,
    'all_completion_slot_counts':dict(full_slots),
    'all_completion_slot_total':sum(full_slots.values()),
    'adopted_october_slot_counts':dict(adopted_slots),
    'slot_identity_required_fields':['library_root','canonical_reading.record_sha256','slot_kind','zero_based_slot_index'],
    'new_math_evidence_from_adoption':False,
    'automatic_promotions':0,'composable':False,
}

result = {
    'schema':'Theory356IndependentReadOnlyBacklogAudit-v1',
    'repository_baseline':'9982cc20a3544dde6f7e84f5b74e48cdcbd57c6c',
    'scope':'Canonical records, inventory/release metadata and four bounded source passages; no native source execution or source-global theorem verification',
    'independent_chronological_reconstruction':True,
    'pins_rechecked':pin_count,
    'phase_ik_prefix_sequence':471,
    'phase_ik_readings':len(ik_rows), 'phase_ik_cards':len(ik_cards),
    'changed_phase_ik_heads':0,
    'library_counts':{name:{'manifests':len(d['manifests']), 'reading_heads':len(d['heads']['readings']), 'card_heads':len(d['heads']['mechanisms']), 'raw_rows':d['raw_counts']} for name,d in [('september',S),('october',T)]},
    'partition':{g:{'sources':len(es), 'cards':sum(e['card_count'] for e in es), 'contacts':sum(e['contact_rows'] for e in es), 'zero_card_sources':sum(not e['card_count'] for e in es)} for g,es in groups.items()},
    'exact_denominator':len(target), 'distinct_post_ik_card_ids':len(card_ids),
    'zero_card_sources':len(zero), 'zero_card_proof_map_sources':len(recovery),
    'all_original_slot_counts':dict(slot_counts),
    'total_original_slots':sum(slot_counts.values()),
    'complete_wave_manifest_row_inclusion':True,
    'wave_manifest_rows_by_path':{k:len(v) for k,v in ledger_rows.items()},
    'complete_openai_catalogue_path_inclusion':True,
    'openai_catalogue_manuscripts':len(paths), 'openai_families':len(families),
    'reuse_readings':len(reuse), 'reuse_card_ids':len(reuse_card_ids),
    'adopted_reading_changed_fields':dict(diff_read), 'adopted_card_changed_fields':dict(diff_card),
    'depths':dict(collections.Counter(e['reading_depth'] for e in entries)),
    'all_entries_physical_rows_and_card_refs_valid':True,
    'four_packet_source_pins_and_ranges_valid':True,
    'bounded_packet_source_spans':source_read_spans,
    'automatic_promotions':0, 'composable':False,
    'thin_join_is_semantic_adjudication':False,
    'source_global_theorems_verified':False,
}
(OUT/'audit-result.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
(OUT/'completion-denominator-guard.json').write_text(json.dumps(completion,indent=2,sort_keys=True)+'\n')
print(json.dumps(result,indent=2,sort_keys=True))
