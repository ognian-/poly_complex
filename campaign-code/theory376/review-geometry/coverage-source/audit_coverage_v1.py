"""Read-only independent audit of sealed Theory376 geometry coverage.

This audits evidence preservation, not research completion or CM proofs.
It writes only within this audit directory. No campaign constructor is run.
"""
import collections
import datetime
import gzip
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
GEO = ROOT / 'campaign-code/theory376/geometry'


def canonical(x):
    return json.dumps(x, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()


def load(path):
    data = Path(path).read_bytes()
    return json.loads(gzip.decompress(data) if data[:2] == b'\x1f\x8b' else data)


def pin(path):
    path = Path(path).resolve()
    data = path.read_bytes()
    return {'path': str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
            'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


checked_files = {}
cache = {}
checks = collections.Counter()


def verified_file(ref):
    path = (ROOT / ref['path']).resolve()
    if path not in checked_files:
        checked_files[path] = pin(path)
    actual = checked_files[path]
    assert actual['sha256'] == ref['sha256'], (path, 'sha256')
    if 'bytes' in ref:
        assert actual['bytes'] == ref['bytes'], (path, 'bytes')
    checks['pin_verifications'] += 1
    return path


def resolve(ref, documents=None):
    manifest = ref.get('manifest') or documents[ref['document']]
    path = verified_file(manifest)
    if path not in cache:
        cache[path] = load(path)
    value = cache[path]
    pointer = ref.get('json_pointer', '')
    for escaped in pointer.split('/')[1:]:
        key = escaped.replace('~1', '/').replace('~0', '~')
        value = value[int(key)] if isinstance(value, list) else value[key]
    data = canonical(value)
    if 'canonical_sha256' in ref:
        assert hashlib.sha256(data).hexdigest() == ref['canonical_sha256'], (path, pointer)
    if 'canonical_bytes' in ref:
        assert len(data) == ref['canonical_bytes'], (path, pointer)
    checks['references_resolved'] += 1
    return value


aliases = []
null_guard_fields = []


def full_guards(value, path='', in_guard=False):
    """Walk originals, embedded JSON, and manifest aliases without null projection."""
    fields = []
    if isinstance(value, dict):
        if in_guard and 'manifest' in value and 'json_pointer' in value:
            resolved = resolve(value)
            aliases.append({'path': path, 'ref': value, 'resolved': resolved})
            fields.extend(full_guards(resolved, path + '/RESOLVED', True))
        for key, child in value.items():
            child_path = path + '/' + key
            is_guard = 'guard' in key.lower()
            if is_guard and child is None:
                null_guard_fields.append(child_path)
            if is_guard and child is not None:
                fields.append({'field_path': child_path, 'full_value': child})
            fields.extend(full_guards(child, child_path, in_guard or (is_guard and child is not None)))
    elif isinstance(value, list):
        for i, child in enumerate(value):
            fields.extend(full_guards(child, path + '/' + str(i), in_guard))
    elif isinstance(value, str) and value[:1] in ('{', '['):
        try:
            child = json.loads(value)
        except (TypeError, ValueError):
            return fields
        fields.extend(full_guards(child, path + '/PARSED_JSON', in_guard))
    return fields


seal = load(GEO / 'seal-v2.json')
assert pin(GEO / 'advisory-v1.json')['sha256'] == '0cf366856c7d1b86f29aaa1d813d4089aa4fbda0d9a160463fd8a95040d66064'
for ref in seal['all_files']:
    verified_file(ref)

A = load(GEO / 'inventory-exposure-v1.json.gz')
C = load(GEO / 'coverage-v1.json')
for key in ['parents_receipt', 'facets_receipt', 'bindings_receipt', 'history_receipt', 'actions_receipt', 'source_profiles']:
    verified_file(C[key])
for ref in A['documents'].values():
    verified_file(ref)
B = load(GEO / '609-literal-binding-passes-v1.json.gz')['bindings']
H = load(GEO / '1432-paired-resolved-history-contexts-v1.json.gz')
F = load(GEO / '205-authored-facet-passes-v1.json')['facets']
P = load(GEO / '16-primary-parent-passes-v1.json')['parents']
S = load(GEO / '12-literal-GLOBAL-source-action-passes-v1.json')['actions']
profiles = load(GEO / 'selected-source-profiles-and-primary-reads-v1.json.gz')
oldprofiles_path = ROOT / 'campaign-code/theory375/geometry/authored-source-profiles-and-primary-reads-v1.json.gz'
oldprofiles = load(oldprofiles_path)['profiles']
reads = load(GEO / 'primary-reads-v1.json.gz')

assert len(P) == len(A['questions']) == 16
for out, src in zip(P, A['questions']):
    assert all(out[key] == value for key, value in src.items())
    assert not out['full_parent_closed'] and out['automatic_promotions'] == 0
    full = resolve(src['full_question_ref'], A['documents'])
    assert full['commitment_id'] == src['commitment_id']
    checks['parents_verified'] += 1

facet_order = list(dict.fromkeys(b['facet_id'] for b in A['incidences']))
assert len(F) == len(facet_order) == 205
probes = [row.split('\t', 1) for row in (GEO / 'authored-facet-probes-v1.tsv').read_text().splitlines()]
assert len(probes) == 205 and len({row[1] for row in probes}) == 205
for i, f in enumerate(F):
    assert f['facet_id'] == facet_order[i] and f['facet_index'] == i
    assert probes[i] == [str(i), f['authored_prospective_test']]
    assert f['original_full_scope_pending'] and f['automatic_promotions'] == 0
    assert resolve(f['source_mechanism_profile']) == profiles['profiles'][f['role']]
    checks['facets_verified'] += 1

assert len(B) == len(A['incidences']) == 609
assert len(H['contexts']) == 1432
history_offset = 0
guard_counts = []
contexts_without_nonnull_guard_keys = 0
for i, (binding, original) in enumerate(zip(B, A['incidences'])):
    assert binding['binding_index'] == i
    for key in ('commitment_id', 'facet_id', 'original_operative_row', 'current_context'):
        assert binding[key] == original[key], (i, key)
    assert len(original['all_context_refs']) == len(original['complete_context_occurrences'])
    assert binding['complete_history_indices'] == list(range(history_offset, history_offset + len(original['all_context_refs'])))
    guard_fields = full_guards(original['original_operative_row'], '/original')
    for j, (ref, context) in enumerate(zip(original['all_context_refs'], original['complete_context_occurrences'])):
        h = H['contexts'][history_offset]
        assert h['index'] == history_offset and h['binding_index'] == i
        assert h['document_pin'] == A['documents'][ref['document']]
        assert h['original_reference'] == ref
        assert context == resolve(ref, A['documents']) == h['full_resolved_payload']
        fields = full_guards(context, '/contexts/' + str(j))
        assert fields == h['full_guard_fields'], (i, j, 'guard fields')
        guard_fields.extend(fields)
        contexts_without_nonnull_guard_keys += not bool(fields)
        history_offset += 1
        checks['full_contexts_verified'] += 1
    assert guard_fields and guard_fields == binding['all_original_and_current_guards'], i
    guard_counts.append(len(guard_fields))
    assert binding['automatic_promotions'] == 0 and binding['native_ports'] == 0
    assert binding['question_proposal_probe_feedback']['no_parent_closure']
    assert binding['question_proposal_probe_feedback']['exact_remaining_operand'] == original['current_context'].get('current_remaining_operand', original['original_operative_row']['remaining_operand'])
    parent = resolve(binding['original_parent_question_ref'], A['documents'])
    assert parent['commitment_id'] == binding['commitment_id']
    checks['bindings_verified'] += 1
assert history_offset == 1432
assert aliases == H['resolved_guard_aliases'] and len(aliases) == 64

assert len(S) == len(A['source_actions']) == 12
for action, original in zip(S, A['source_actions']):
    ordinal = original['inventory_ordinal']
    assert action['full_literal_action'] == original
    assert original['literal_action'] == resolve(original['full_action_ref'], A['documents'])
    assert action['GLOBAL_ordinal'] == ordinal
    assert action['automatic_promotions'] == 0 and action['native_ports'] == 0
    assert not action['actual_original_producer_supplied']
    expected_cards = [r for r in reads['original_action_cards'] if r['GLOBAL_ordinal'] == ordinal]
    assert action['full_original_source_cards'] == expected_cards
    for card in expected_cards:
        assert card['full_card'] == resolve(card['source_ref'])
    expected_spans = [j for j, r in enumerate(reads['reads']) if any(u['question_id'] == 'GLOBAL-' + str(ordinal) for u in r['uses'])]
    assert expected_spans == action['actual_primary_span_indices'] and expected_spans
    checks['GLOBAL_actions_verified'] += 1

for role, profile in profiles['profiles'].items():
    assert profile['exact_source_cards'] == [c['full_record'] for c in oldprofiles[role]['source_cards']]
    assert profile['automatic_promotions'] == 0 and profile['no_source_theorem_imported_wholesale']
    expected = []
    for card in profile['exact_source_cards']:
        assert card['automatic_promotions'] == 0
        for anchor in card['anchors']:
            path = verified_file(anchor)
            expected.append((str(path), anchor['start_line'], anchor['end_line'], card['mechanism_id']))
    actual = []
    for read in profiles['actual_primary_reads']:
        if read['role'] != role:
            continue
        path = verified_file(read['source'])
        lines = path.read_text().splitlines()
        assert 1 <= read['start_line'] <= read['end_line'] <= len(lines)
        assert lines[read['start_line']-1:read['end_line']] == read['literal_lines']
        actual.append((str(path), read['start_line'], read['end_line'], read['mechanism_id']))
        checks['profile_primary_spans_verified'] += 1
    assert actual == expected, role
    checks['profile_families_verified'] += 1

for read in reads['reads']:
    path = verified_file(read['source'])
    lines = path.read_text(errors='replace').splitlines()
    assert lines[read['start_line']-1:read['end_line']] == read['literal_lines']
    for use in read['uses']:
        assert not use.get('expected_sha256') or use['expected_sha256'] == pin(path)['sha256']
    checks['general_primary_spans_verified'] += 1

result = {
    'schema': 'Theory376GeometryCoverageSourceStructuralAudit-v1',
    'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(),
    'scope': 'Explicit audit; no historical construction replay; no authority edits.',
    'input_advisory': pin(GEO / 'advisory-v1.json'),
    'input_seal': pin(GEO / 'seal-v2.json'),
    'auditor': pin(__file__),
    'all_assertions_passed': True,
    'checks': dict(checks),
    'guard_alias_occurrences': len(aliases),
    'distinct_guard_alias_targets': len({(a['ref']['manifest']['path'], a['ref']['json_pointer']) for a in aliases}),
    'nonnull_guard_field_occurrences': sum(guard_counts),
    'guard_fields_per_binding_min_max': [min(guard_counts), max(guard_counts)],
    'null_guard_fields_seen': len(null_guard_fields),
    'contexts_with_no_nonnull_guard_named_field': contexts_without_nonnull_guard_keys,
    'interpretation': 'All 1432 full payloads equal their independently resolved pinned-document targets. A context with no guard-named field is still retained in full; every binding retains nonempty original/current guard fields. Counts certify preservation, not semantic discharge.',
    'profile_role_counts': dict(collections.Counter(f['role'] for f in F)),
    'source_profile_import': pin(oldprofiles_path),
    'verified_files': sorted(checked_files.values(), key=lambda p: p['path']),
    'automatic_promotions': 0,
    'parent_closures': 0,
    'native_ports': 0,
}
out = HERE / 'structural-audit-v1.json'
assert not out.exists()
out.write_bytes(canonical(result) + b'\n')
print(json.dumps({k: result[k] for k in ['all_assertions_passed', 'checks', 'guard_alias_occurrences', 'distinct_guard_alias_targets', 'nonnull_guard_field_occurrences', 'guard_fields_per_binding_min_max', 'null_guard_fields_seen', 'contexts_with_no_nonnull_guard_named_field', 'profile_role_counts']}))
