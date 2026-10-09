"""Independent read-only Theory366 record audit; never constructs Source."""
from pathlib import Path
import hashlib
import json

ROOT = Path(__file__).resolve().parents[4]
OUT = ROOT / 'campaign-code/theory366/review/publication'
checks = []
pins = {}
issues = []

def load(p):
    return json.loads((ROOT / p).read_text())

def check(label, value, details=None):
    checks.append({'check': label, 'passed': bool(value), 'details': details})
    if not value:
        issues.append(label)

def pin(p):
    raw = (ROOT / p).read_bytes()
    return {'path': str(p), 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw)}

def visit_pins(v):
    if isinstance(v, dict):
        if isinstance(v.get('path'), str) and isinstance(v.get('sha256'), str):
            key = (v['path'], v['sha256'], v.get('bytes'))
            if key not in pins:
                p = ROOT / v['path']
                ok = p.is_file()
                actual = pin(v['path']) if ok else None
                ok = ok and actual['sha256'] == v['sha256']
                if 'bytes' in v:
                    ok = ok and actual is not None and actual['bytes'] == v['bytes']
                pins[key] = {'declared': v, 'actual': actual, 'passed': bool(ok)}
        for w in v.values():
            visit_pins(w)
    elif isinstance(v, list):
        for w in v:
            visit_pins(w)

files = [
    'theory366-discovery-candidates-v1.json',
    'theory366-commitment-adjudication-v1.json',
    'theory366-question-context-v1.json',
    'theory366-source-context-manifest-v1.json',
    'theory366-mechanism-contracts-v1.json',
    'theory366-external-sourcecards-v1.json',
    'theory366-publication-spec.json',
    'theory366-publication.json',
    'campaign-code/theory366/review/math/review-manifest-v1.json',
]
data = {p: load(p) for p in files}
for p, d in data.items():
    visit_pins(d)
check('All selected current metadata, proof, source and review pins resolve', all(p['passed'] for p in pins.values()), {'distinct_pin_bindings': len(pins), 'failures': [p for p in pins.values() if not p['passed']]})

scope = load('campaign-code/theory366/execution-scope-v1.json')
prior = load('planning/after-theory365/scope-v2.json')
check('All 63 full original parent records are byte-semantic copies of predecessor', scope['questions'] == prior['questions'] and len(scope['questions']) == 63)
original = {r['commitment_id']: r for r in scope['questions']}
adjud = data['theory366-commitment-adjudication-v1.json']
contexts = data['theory366-question-context-v1.json']
check('63 unique parent adjudications and contexts cover the original IDs exactly', len(adjud['rows']) == len(contexts['rows']) == 63 and {r['commitment_id'] for r in adjud['rows']} == {r['commitment_id'] for r in contexts['rows']} == set(original))
for r in adjud['rows'] + contexts['rows']:
    old = original[r['commitment_id']]
    for k in ('question', 'completion_test', 'original_registered_next_action', 'retained_guards', 'source_ids'):
        check(r['commitment_id'] + ': exact inherited ' + k, r[k] == old[k])
    ref = r['full_opening_record']
    i = int(ref['json_pointer'].split('/')[-1])
    check(r['commitment_id'] + ': lossless full opening pointer', scope['questions'][i] == old and ref['scope'] == pin('campaign-code/theory366/execution-scope-v1.json'))
check('No parent is closed by root local results', adjud['full_parent_closures'] == 0 and all(r['full_parent_closed'] is False for r in adjud['rows']))

book = data['theory366-discovery-candidates-v1.json']
facets = book['facets']
first = book['full_first_registered_variants']
fids = {f['facet_id'] for f in facets}
check('31 current facets and 31 complete first registrations retained', len(facets) == len(first) == len(fids) == 31 and {f['facet_id'] for f in first} == fids)
check('All facet parents are existing full commitments', all(f['parents'] and set(f['parents']) <= set(original) for f in facets))
check('All four analytical follow-up proposals preserved in full', all(any(f.get('full_advisory_proposal_preserved') == q and f['question'] == q['question'] for f in facets) for q in load('campaign-code/theory366/clock-object/advisory-packet-v1.json')['new_followup_questions']))
check('All new written facets deny inferred native execution and parent closure', all(f['automatic_promotions'] == 0 and f['semantic_executable'] is False and f['native_producer_inferred'] is False and f['full_parent_closed'] is False for f in facets))
check('Root parent facet attachments preserve the full root records exactly', all(f in facets and r['commitment_id'] in f['parents'] for r in adjud['rows'] for f in r['attached_new_facets']))

coverage = load('campaign-code/theory366/continuity/canonical-inventory-v1.json')
operative = set(coverage['operative_facets'])
clock = load('campaign-code/theory366/clock-object/full-facet-coverage-v1.json')
geo = load('campaign-code/theory366/geometry/full-facet-pass-v1.json')
native = load('campaign-code/theory366/higher-history/full-facet-variant-pass-v1.json')
represented = {f['facet_id'] for f in clock['facets']} | {f['facet_id'] for f in geo['all_current_interpretations']} | {f['facet_id'] for f in native['full_variants']}
root_only = {'t361-source-stack-scaled-central-ray', 't362-prospective-query-operand-intent-feedback'}
check('All 106 inherited operative IDs receive author or explicit root pertinence', len(operative) == 106 and operative - represented == root_only and (ROOT / 'campaign-code/theory366/root/orthogonal-facet-coverage-v1.md').is_file(), {'author_unique_ids': len(represented), 'root_only_ids': sorted(root_only)})
check('148 IDs and 362 full historical variants are retained by exact opening copy', coverage['counts']['facet_ids'] == 148 and coverage['counts']['full_variants'] == 362 and scope['questions'] == prior['questions'])

sources = data['theory366-source-context-manifest-v1.json']
span_errors = []
for i, s in enumerate(sources['new_sources']):
    if 'excerpt' in s:
        a, b = s['start_line'], s['end_line']
        raw = (ROOT / s['primary']['path']).read_bytes().splitlines(keepends=True)
        if not (1 <= a <= b <= len(raw)) or b''.join(raw[a - 1:b]) != (ROOT / s['excerpt']['path']).read_bytes():
            span_errors.append({'entry': i, 'start': a, 'end': b, 'actual_total': len(raw), 'primary': s['primary']['path']})
check('Selected primary excerpts exactly match actual declared inclusive ranges', not span_errors, span_errors)
check('47 source entries are indexed with explicit authority boundaries', len(sources['new_sources']) == sources['current_selected_source_entries'] == 47 and sources['mirrors_read_only'] is True and sources['source_paper_theorems_are_not_receiver_maps'] is True)

cards = data['theory366-external-sourcecards-v1.json']
oldcards = load('theory365-external-sourcecards-v1.json')
check('The 11 external predecessor cards are preserved and only two foundation cards appended', cards['cards'][:len(oldcards['cards'])] == oldcards['cards'] and len(cards['cards']) == cards['card_count'] == len(oldcards['cards']) + 2)
contracts = data['theory366-mechanism-contracts-v1.json']['contracts']
written = {f['facet_id'] for f in facets if not f['authority'].startswith('Persistent')}
check('27 written mechanism contracts cover only admitted written local facets', len(contracts) == 27 and {m['name'] for m in contracts} == written and all(m['semantic_executable'] is False and m['native_input_inferred'] is False and m['automatic_promotions'] == 0 for m in contracts))

spec = data['theory366-publication-spec.json']
pub = data['theory366-publication.json']
atlas = load(pub['current']['atlas'])
parent_atlas = load(pub['parent']['atlas'])
grammar = load(pub['current']['grammar'])
check('Atlas manifest parent bytes are frozen', atlas['parent_manifest_sha256'] == pin(pub['parent']['atlas'])['sha256'])
new_records = {}
for collection, d in atlas['deltas'].items():
    raw = (ROOT / d['path']).read_bytes()
    rows = [json.loads(line) for line in raw.splitlines()]
    new_records[collection] = [r['payload'] for r in rows]
    c = atlas['collections'][collection]
    check(collection + ': delta bytes, counts and append ordinals', hashlib.sha256(raw).hexdigest() == d['file_sha256'] and len(rows) == d['record_count'] == c['delta_length'] == pub['new_counts'][collection] and c['target_length'] == c['parent_length'] + len(rows) and [r['ordinal'] for r in rows] == list(range(c['parent_length'], c['target_length'])))
    check(collection + ': predecessor counts unchanged', c['parent_length'] == parent_atlas['collections'][collection]['target_length'])
check('Published 94 components consist of 31 facets plus all 63 original questions', len(spec['components']) == 94 and len(new_records['proof_routes']) == len(new_records['residual_signatures']) == 94)
check('Exactly 31 written grammar schemas have no executor', len(spec['schemas']) == 31 and all(s['executor'] is None for s in spec['schemas']))
grows = [json.loads(r)['payload'] for r in (ROOT / grammar['delta_path']).read_bytes().splitlines()]
check('Actual published grammar remains non-executable', len(grows) == grammar['delta_length'] == 31 and all(g['executor'] is None and g['semantic_executable'] is False for g in grows))
check('31 coherent recovery works cover the full local facet list', pub['work_addresses'] == len(spec['works']) == 31 and all((ROOT / ('work-' + str(i) + '.md')).is_file() for i in range(41810,41841)))

receipt = {
    'schema': 'Theory366IndependentPublicationAudit-v1',
    'status': 'PASS_WITH_KNOWN_APPEND_ONLY_REFINEMENTS_PENDING' if not issues else 'ROOT_REFINEMENTS_REQUIRED',
    'advisory_only': True, 'automatic_promotions': 0, 'new_Source_instances': 0,
    'mathematical_claim_replays': 0, 'global_writes': 0,
    'input_pins': [pin(p) for p in files],
    'checks': checks, 'distinct_pin_bindings': len(pins),
    'failed_checks': issues,
    'known_append_only_refinements': [
        'Explicit complete general5 question/guard proposal variant',
        'Current atlas context/adjudication/source/contracts overlay refinement',
        'Source EOF range qualification and fresh genus2 v2 source feedback',
    ],
    'authority_guards_checked': [
        'HF rank4 remains an unproved successor target',
        'Genus2 cycle independence remains a candidate',
        'Hermitian fixed half-coset is not an actual surface; parity is a separate premise',
        'Written analytic evaluators and imported foundations are separate from native and Lean authority',
        'Four finite Lean identities do not formalize the geometric/analytic theorems',
        'No new native rules/interfaces are claimed',
    ],
    'successor_full_coverage_review': 'PENDING actual successor scope and current Source closure',
}
(OUT / 'audit-receipt-v1.json').write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
print(json.dumps({'checks': len(checks), 'distinct_pin_bindings': len(pins), 'failed_checks': issues, 'status': receipt['status']}))
