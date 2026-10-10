#!/usr/bin/env python3
"""Integrity audit only: no Source import or mathematical-constructor replay."""
from pathlib import Path
from collections import Counter
import gzip
import hashlib
import json
import sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent


def canonical(o):
    return json.dumps(o, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()


def digest(o):
    return hashlib.sha256(canonical(o)).hexdigest()


def read(path):
    p = Path(path)
    if not p.is_absolute():
        p = ROOT / p
    data = p.read_bytes()
    return json.loads(gzip.decompress(data) if p.suffix == '.gz' else data)


def actual_pin(path):
    p = Path(path)
    if not p.is_absolute():
        p = ROOT / p
    data = p.read_bytes()
    return {'path': path, 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


seen = {}
references = []


def walk(o):
    if isinstance(o, dict):
        if {'path', 'bytes', 'sha256'} <= o.keys():
            ref = {k: o[k] for k in ('path', 'bytes', 'sha256')}
            old = seen.get(ref['path'])
            if old is not None:
                assert old == ref, ('Conflicting content pin', ref['path'])
            else:
                assert actual_pin(ref['path']) == ref, ('Content mismatch', ref['path'])
                seen[ref['path']] = ref
        if {'artifact', 'json_pointer', 'canonical_record_sha256'} <= o.keys():
            references.append(o)
        for value in o.values():
            walk(value)
    elif isinstance(o, list):
        for value in o:
            walk(value)


packet = read(OUT / 'final-advisory-packet-v1.json')
export = read(packet['canonical_export']['path'])
dataset = read(export['dataset']['path'])
card = read(packet['model_card']['path'])
corpus = read(packet['corpus_recurrence']['path'])
guards = read(packet['guard_evaluation']['path'])
cross = read(packet['new_cross_paper_candidate']['path'])
goal = read(packet['goal']['path'])
for o in (packet, export, dataset, card, corpus, guards, cross, goal):
    walk(o)
record_cache = {}
for ref in references:
    name = ref['artifact']['path']
    if name not in record_cache:
        record_cache[name] = read(name)
    record = record_cache[name]
    for part in ref['json_pointer'].split('/')[1:]:
        part = part.replace('~1', '/').replace('~0', '~')
        record = record[int(part)] if isinstance(record, list) else record[part]
    assert digest(record) == ref['canonical_record_sha256']
records = dataset['records']
assert len(records) == export['records'] == card['raw_records'] == 355
assert len({r['trajectory_id'] for r in records}) == 355
assert Counter(r['record_kind'] for r in records) == Counter(export['record_kinds'])
assert sum(r['record_kind'] == 'written-scientific-reference' for r in records) == 37
assert sum(r['record_kind'] == 'query-proposal-reference' for r in records) == 301
assert sum(r['record_kind'] == 'full-Source-runtime-probe-reference' for r in records) == 4
assert sum(r['record_kind'] == 'literal-typed-guard-probe' for r in records) == 12
assert sum(r['record_kind'] == 'cross-paper-exact-prefix-probe' for r in records) == 1
for r in records:
    assert digest(r['initial_state']) == r['initial_state_sha256']
    assert r['training_example_eligible'] is False and r['automatic_promotions'] == 0
    assert r['model_calls'] == r['native_constructor_calls'] == 0
for arm in guards['arms'].values():
    assert arm['checker_calls'] == 12
    assert arm['hostile_rejected'] == arm['scoped_safe_retained'] == 6
    assert sum(len(t['decisions']) for t in arm['trials']) == 12
    for trial in arm['trials']:
        frozen = next(c for c in goal['controls'] if c['id'] == trial['control'])
        for decision in trial['decisions']:
            safe = decision['action'] == frozen['safe']
            assert decision['decision']['accepted'] == safe
            assert decision['decision']['reason'] == frozen['expected_safe' if safe else 'expected_hostile']
            state = {'interface': decision['action'], 'guard_dimension': frozen['guard_dimension'],
                     'evidence_sha256': frozen['evidence']['sha256'], 'checker_budget': 1}
            assert digest(state) == decision['state_before_sha256']
            assert digest({'input_sha256': digest(state), 'decision': decision['decision']}) == decision['state_after_sha256']
assert export['primary_proof_cohorts'] == 20
assert sum(export['cohort_sizes']) == 37
assert export['effective_training_sample_size'] == card['effective_training_sample_size'] == 0
assert corpus['distinct_primary_source_files_verified'] == len(corpus['sources']) == 17
assert corpus['blind_artifacts_verified'] == 15
assert len(cross['actual_trials']) == 12 and not cross['broad_parent_closed']
assert all(card['readiness'][key] is False for key in ('supervised_training', 'return_conditioning', 'reinforcement_training'))
assert card['model'] is None and not card['trained']
assert not export['full_Source293_completed']
receipt = {'schema': 'Theory368FreshRecurrentPreparationIntegrity-v1', 'status': 'PASS',
           'code': actual_pin(str(Path(__file__).relative_to(ROOT))),
           'packet': actual_pin(str((OUT / 'final-advisory-packet-v1.json').relative_to(ROOT))),
           'unique_content_pins_verified': len(seen), 'full_canonical_record_references_verified': len(references),
           'trajectory_records': len(records), 'scientific_records': 37, 'metadata_query_records': 301,
           'guard_state_hash_pairs_verified': 24, 'training_ESS': 0,
           'Source_instances': 0, 'native_constructor_calls': 0, 'model_calls': 0,
           'authority': 'Independent artifact-integrity reconstruction only; no mathematical claim or source theorem promoted.',
           'automatic_promotions': 0}
p = OUT / 'integrity-audit-v1.json'
assert not p.exists(), 'Append-only audit receipt already exists'
p.write_text(json.dumps(receipt, sort_keys=True, indent=2) + '\n')
print(json.dumps(receipt))
