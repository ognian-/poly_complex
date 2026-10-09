"""Prepare a finite typed runtime closure after root mathematical publication.

This writes a staged dependency manifest.  It never activates the backend,
mutates current routing, or interprets arbitrary historical documentary paths.
"""
import argparse
import json
from hashlib import sha256
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'apoly'))


def sha(path):
    return sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--extra-root-pin', action='append', default=[])
    args = p.parse_args()
    from theory361_services import pins as parent_pins, verify as verify_parent
    from theory362_live_search_current import verify_revision as verify362
    from continuation_search_extension import extension_pins
    verify_parent()
    verify362()
    inherited = parent_pins()
    for path, expected in extension_pins(
            'theory362-search-revision-dependencies.json',
            'apoly/theory362_live_search_current.py').items():
        if path in inherited and inherited[path] != expected:
            raise ValueError('conflicting inherited Theory362 source pin: ' + path)
        inherited[path] = expected
    for path, expected in extension_pins('theory363-search-revision-dependencies-v2.json', 'apoly/theory363_live_search_current_v2.py').items():
        if path in inherited and inherited[path] != expected:
            raise ValueError('conflicting retained Theory363 source pin: ' + path)
        inherited[path] = expected
    pins = {}

    def add(path, expected=None):
        resolved = (ROOT / path).resolve()
        external_roots = [ROOT.parent / 'poly-assist', ROOT.parent / 'openai/math']
        if not resolved.is_relative_to(ROOT):
            if expected is None or not any(resolved.is_relative_to(p) for p in external_roots):
                raise ValueError('external evidence requires an explicit pinned authorized source: ' + path)
        actual = sha(resolved)
        if expected is not None and actual != expected:
            raise ValueError('changed extension evidence: ' + path)
        if path in inherited and inherited[path] != actual:
            raise ValueError('conflicting inherited evidence: ' + path)
        if path in pins and pins[path] != actual:
            raise ValueError('conflicting current evidence: ' + path)
        pins[path] = actual
        return {'path': path, 'sha256': actual}

    def read(path):
        add(path)
        return json.loads((ROOT / path).read_text())

    def literal_refs(value):
        # Called only on schema-selected live reader fields below.  Prose,
        # old archives and arbitrary documentary objects are not traversed.
        if type(value) is dict:
            if type(value.get('path')) is str and type(value.get('sha256')) is str:
                add(value['path'], value['sha256'])
            for child in value.values():
                literal_refs(child)
        elif type(value) is list:
            for child in value:
                literal_refs(child)

    backend = 'apoly/theory364_live_search_current.py'
    required = [
        'apoly/continuation_search_extension.py', 'apoly/theory364_search.py',
        'apoly/verified_pin_snapshot.py',
        'theory364-main-integration.md', 'theory364-publication-spec.json',
        'theory364-publication.json', 'theory364-question-context-v1.json',
        'theory364-commitment-adjudication-v1.json',
        'theory364-external-sourcecards-v1.json',
        'theory364-source-context-manifest-v1.json',
        'campaign-code/theory364/search-prep/operational-contract-v1.json',
        'campaign-code/theory364/search-prep/filesystem-guard.md',
        'campaign-code/theory364/root/graph_pair_guard.py',
        'campaign-code/theory364/root/graph-pair-guard-receipt-v1.json',
    ]
    for path in required + args.extra_root_pin:
        add(path)
    publication = read('theory364-publication.json')
    data = publication['current']
    if set(data) != {'atlas', 'grammar', 'coordinates', 'registry'}:
        raise ValueError('exact configured current data required')
    atlas = read(data['atlas'])
    for ref in atlas['deltas'].values():
        add(ref['path'], ref['file_sha256'])
    add(atlas['parent_manifest'], atlas['parent_manifest_sha256'])
    grammar = read(data['grammar'])
    add(grammar['delta_path'], grammar['delta_sha256'])
    add(grammar['parent_manifest'], grammar['parent_manifest_sha256'])
    coordinate = read(data['coordinates'])
    add(coordinate['jsonl'], coordinate['jsonl_sha256'])
    add(data['registry'])
    literal_refs(coordinate.get('parent_manifest'))
    for field in ('specification', 'publisher'):
        literal_refs(publication[field])
    specification = read('theory364-publication-spec.json')
    literal_refs(specification['main_review'])
    for family in ('components', 'schemas', 'coordinates', 'works'):
        for row in specification[family]:
            add(row['proof'])
    context = read('theory364-question-context-v1.json')
    literal_refs(context['scope'])
    literal_refs(context['complete_contexts'])
    for row in context['rows']:
        literal_refs(row['full_opening_record']['scope'])
    scope = read('campaign-code/theory364/execution-scope-v1.json')
    expected = {row['question'] for row in scope['questions']}
    if len(context['rows']) != 63 or {row['question'] for row in context['rows']} != expected:
        raise ValueError('complete original 63-question context required')
    adjudication = read('theory364-commitment-adjudication-v1.json')
    if adjudication.get('adjudicated_by') != 'root' or adjudication.get('automatic_promotions') != 0:
        raise ValueError('root zero-promotion adjudication required')
    source_context = read('theory364-source-context-manifest-v1.json')
    literal_refs(source_context['parent_manifest'])
    for current_source in source_context['new_sources']:
        literal_refs(current_source)
    cards = read('theory364-external-sourcecards-v1.json')
    if cards.get('activation_review_pending') is not False:
        raise ValueError('root advisory external-card review required before freezing')
    for field in ('selected_source_manifest', 'source_reader_packet'):
        literal_refs(cards[field])
    for card in cards['cards']:
        literal_refs(card['source_ref'])
        for span in card['selected_passages']:
            add(span['physical_primary'], span['primary_sha256'])
            add(span['path'], span['sha256'])
            full = (ROOT / span['physical_primary']).read_bytes().splitlines(keepends=True)
            raw = b''.join(full[span['line_first']-1:span['line_last']])
            if raw != (ROOT / span['path']).read_bytes():
                raise ValueError('external source passage does not match exact primary lines')
    source = (ROOT / backend).read_text()
    if source.count("EXTENSION_SHA='PENDING'") != 1:
        raise ValueError('draft backend must have exactly one unactivated digest')
    parents = [add('theory363-search-revision-dependencies-v2.json')]
    fresh = {**extension_pins('theory363-search-revision-dependencies-v2.json', 'apoly/theory363_live_search_current_v2.py'), **{path: digest for path, digest in pins.items() if path not in inherited}}
    manifest = {
        'schema': 'Theory364AdvisorySearchExtension-v1',
        'parent_manifests': parents,
        'pins': [{'path': path, 'sha256': fresh[path]} for path in sorted(fresh)],
        'reviewed_unactivated_backend': {'path': backend, 'sha256': sha256(source.encode()).hexdigest()},
        'inherited_strict_pins_referenced': len(inherited),
        'dependency_authority_boundary': {
            'current_source_pin_mismatches_fatal': True,
            'historical_parent_runtime_verifiers_preserved': True,
            'typed_current_data_segments_and_schema_selected_digest_references_only': True,
            'arbitrary_historical_documentary_nested_references_interpreted': False,
            'full_initial_parent362_and_extension_verification': True,
            'eager_current_source_pins_sealed_before_metadata_use': True,
            'selected_source_expansion_uses_exact_inherited_new_reference_guards': True,
            'authorized_external_prefix_pins_retained_and_fully_hashed': True,
        },
        'verification_profile': {
            'contract': 'campaign-code/theory364/search-prep/operational-contract-v1.json',
            'filesystem_guard': 'campaign-code/theory364/search-prep/filesystem-guard.md',
            'metadata_shortcut_conditional_on_explicit_filesystem_assumptions': True,
            'arbitrary_filesystem_cryptographic_equivalence_claimed': False,
            'every_changed_signature_requires_stable_expected_sha256': True,
            'snapshot_failure_is_fail_stop': True,
            'selected_source_expansion': 'explicit permanent strict-full-SHA instance mode; no automatic reseal',
            'native_verifier_accelerated': False,
            'native_rules': 420, 'native_interfaces': 432,
        },
        'activation_boundary': 'Root replaces the sole EXTENSION_SHA PENDING literal after reviewing this packet; no other source byte changes',
        'current': data, 'full_original_question_count': 63,
        'new_native_rules': 0, 'new_native_interfaces': 0,
        'external_source_cards_are_native_inputs': False,
        'mirrored_corpus_counts_changed': False, 'automatic_promotions': 0,
    }
    staged = ROOT / 'campaign-code/theory364/search-prep/theory364-search-revision-dependencies.staged.json'
    if staged.exists():
        raise ValueError('staged freeze already exists; append a separately reviewed version instead of overwriting')
    staged.write_text(json.dumps(manifest, indent=2, sort_keys=True) + '\n')
    print(json.dumps({'staged': str(staged.relative_to(ROOT)), 'sha256': sha(staged),
                      'new_pins': len(fresh), 'inherited_strict_pins': len(inherited),
                      'activated': False, 'automatic_promotions': 0}, sort_keys=True))


if __name__ == '__main__':
    main()
