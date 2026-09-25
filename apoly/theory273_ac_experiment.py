"""Freeze first; generate an append-only equal-ceiling alignment experiment.

--freeze performs no native moves. --build requires the installed exact
freeze and never retunes or regenerates it. Outputs are small summaries;
durable evidence is written by the inherited append-only artifact installer.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import time
import tracemalloc

import theory264_ac_receiver as ac
import theory271_ac as previous
import theory272_ac as signed
import theory272_ac_alignment_validation as independent_alignment
import theory273_ac as new
import test_theory270_ac_independent as independent
from theory257_adjudication import install, json_data

ROOT = Path(__file__).resolve().parents[1]
BASELINE = '9818c18f346d2bcf818899c29c0610f5afb654ae'
SALT = 'theory273-paid-endpoint-alignment-prospective-v1:'
CONTROLS = (
    {'id': 'control-calibration', 'source': ((-1,), (1, 2))},
    {'id': 'control-wrong-ordered-source', 'source': ((2,), (1,))},
    {'id': 'control-negative-generators', 'source': ((-1,), (-2,))},
    {'id': 'control-nonunimodular', 'source': ((1, 1), (2, 2))},
)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def signed_key(state):
    return min(signed.action(state, element) for element in new.GROUP)


def freeze():
    excluded = set()

    def collect(value):
        if isinstance(value, dict):
            source = value.get('source')
            if (isinstance(source, list) and len(source) == 2
                    and all(isinstance(w, list) for w in source)
                    and all(type(a) is int and abs(a) in (1, 2) for w in source for a in w)):
                state = tuple(tuple(w) for w in source)
                ac.validate_state(state, ac.ORDINARY)
                excluded.add(signed_key(state))
            for child in value.values():
                collect(child)
        elif isinstance(value, list):
            for child in value:
                collect(child)

    historical = [f'theory{v}-ac-freeze.json' for v in range(265, 273)]
    for relative in historical:
        collect(json.loads((ROOT/relative).read_text()))
    excluded.add(signed_key(CONTROLS[0]['source']))
    candidates, raw = [], 0
    for state in previous.exact_length_states(8):
        exponent = tuple(tuple(sum(1 if a > 0 else -1 for a in word if abs(a) == g)
                               for g in (1, 2)) for word in state)
        if abs(exponent[0][0]*exponent[1][1] - exponent[0][1]*exponent[1][0]) != 1:
            continue
        raw += 1
        key = signed_key(state)
        if key in excluded:
            continue
        hashed = hashlib.sha256((SALT+json.dumps(state, separators=(',', ':'))).encode()).hexdigest()
        candidates.append((hashed, state, key))
    selected, represented = [], set()
    for hashed, state, key in sorted(candidates):
        if key in represented:
            continue
        selected.append({'id': f'fresh-{len(selected):02d}', 'source': state,
                         'selection_hash': hashed, 'signed_orbit_key': key})
        represented.add(key)
        if len(selected) == 12:
            break
    paths = historical + [
        'AGENTS.md', 'theory272-ac.md', 'theory272-ac.json',
        'theory272-ac-alignment-freeze.json', 'theory272-ac-alignment-validation.json',
        'theory273-ac-design.md', 'apoly/theory273_ac.py',
        'apoly/theory273_ac_experiment.py', 'apoly/test_theory273_ac.py',
        'apoly/theory264_ac_receiver.py', 'apoly/presentation_residual_core.py',
        'apoly/theory270_ac.py', 'apoly/theory271_ac.py', 'apoly/theory272_ac.py',
        'apoly/theory272_ac_alignment_validation.py', 'apoly/test_theory270_ac_independent.py',
        'apoly/theory257_adjudication.py',
        'atlas-deltas/theory272/grammar-manifest.json',
    ]
    return {'schema': 'Theory273ACFreeze-v1', 'baseline_commit': BASELINE,
        'chronology': 'design, source data and executable code frozen before new native experiments',
        'salt': SALT, 'raw_unimodular_count': raw,
        'eligible_literal_count': len(candidates),
        'eligible_signed_orbits': len({key for _, _, key in candidates}),
        'excluded_historical_signed_orbits': sorted(excluded),
        'cases': selected, 'controls': CONTROLS, 'target': ac.TARGET,
        'limits': asdict(new.LIMITS), 'total_native_call_ceiling_per_arm': new.NATIVE_ALLOWANCE,
        'arms': new.ARMS, 'signed_worker_actions': new.SIGNED_WORKERS,
        'unsigned_worker_actions': new.UNSIGNED_WORKERS,
        'per_worker_allowance': new.NATIVE_ALLOWANCE//8,
        'plain_repetitions': 2, 'memory_repetitions': 1,
        'arm_order': 'rotate by (case_index+repetition_index) mod 3; memory repetition index 2',
        'all_workers_run_even_after_success': True,
        'quota_scope': 'author native attempts plus every interior and literal-lift replay',
        'independent_audit_scope': 'all interior and literal certificates from retained core outcomes',
        'full_cap_negative_oracle': False, 'preprocessing_native_calls': 0,
        'new_native_calls_before_freeze': 0, 'automatic_promotions': 0,
        'source_atlas_context': 'Theory272 immutable grammar manifest; no atlas queried or mutated',
        'pins': {relative: sha(ROOT/relative) for relative in paths}}


def verify_freeze():
    frozen = json.loads((ROOT/'theory273-ac-freeze.json').read_text())
    for relative, digest in frozen['pins'].items():
        if sha(ROOT/relative) != digest:
            raise ValueError(f'frozen source dependency changed: {relative}')
    if frozen != json.loads(json.dumps(freeze())):
        raise ValueError('frozen data/design differs from deterministic reconstruction')
    return frozen


def measure(source, arm, memory):
    native_calls = 0
    original_apply = ac.apply

    def counted_apply(*args, **kwargs):
        nonlocal native_calls
        native_calls += 1
        return original_apply(*args, **kwargs)

    ac.apply = counted_apply
    if memory:
        tracemalloc.start()
    started = time.perf_counter_ns()
    try:
        result = new.run_arm(source, arm=arm)
    finally:
        elapsed = time.perf_counter_ns() - started
        traced = tracemalloc.get_traced_memory() if memory else None
        if memory:
            tracemalloc.stop()
        ac.apply = original_apply
    assert native_calls == result['native_calls_total']
    return result, {'arm': arm, 'tracemalloc_enabled': memory, 'elapsed_ns': elapsed,
        'traced_current_bytes': traced[0] if traced else None,
        'traced_peak_bytes': traced[1] if traced else None,
        'instrumented_native_calls': native_calls, 'native_calls': result['native_calls'],
        'canonicalizations': result['canonicalizations'],
        'source_action_evaluations': result['source_action_evaluations'],
        'source_action_input_letters': result['source_action_input_letters'],
        'core_result_sha256': ac.digest(result)}


def audit_certificate(source, certificate):
    path = tuple(certificate['moves'])
    trace = independent.independent_trace(source, path)
    assert trace['target'] == ac.TARGET
    assert tuple(tuple(w) for w in certificate['source']) == source
    assert tuple(tuple(w) for w in certificate['target']) == ac.TARGET
    for key in ('atomic_length', 'peak_total_length', 'work'):
        assert trace[key] == certificate[key]
    assert ac.digest(trace['states']) == certificate['states_digest']
    return {'native_calls': len(path), 'path': path, 'full_trace': trace,
            'certificate_sha256': ac.digest(certificate)}


def audit_outcome(source, result):
    rows, calls = [], 0
    for i, worker in enumerate(result['workers']):
        literal = worker['literal_certificate']
        if literal is None:
            continue
        moved = independent_alignment.signed_state(source, worker['element'])
        assert moved == worker['transformed_source']
        original = worker['interior_result']['certificate']
        inner_audit = audit_certificate(moved, original)
        outer_audit = audit_certificate(source, literal)
        # The single arm has the same path on both sides; its second independent
        # replay is deliberate and charged, not claimed as independent evidence.
        calls += inner_audit['native_calls'] + outer_audit['native_calls']
        if result['arm'] != 'C2-single':
            expected = independent_alignment.boundary_path(tuple(original['moves']),
                                                           tuple(tuple(x) for x in worker['inverse_element']))
            assert tuple(literal['moves']) == expected
        rows.append({'worker_index': i, 'interior': inner_audit, 'literal_lift': outer_audit,
            'inverse_action_and_literal_endpoint_verified': True})
    return {'inherited_independent_native_calls': calls, 'worker_certificates': rows,
        'full_histories_retained': True, 'independent_kernel': 'Theory270 inherited reviewer kernel',
        'fresh_independent_mathematical_lineage_claimed': False}


def build():
    started = time.perf_counter_ns()
    frozen = verify_freeze()
    tests = json.loads((ROOT/'theory273-ac-tests.json').read_text())
    assert tests['freeze_sha256'] == sha(ROOT/'theory273-ac-freeze.json')
    assert tests['errors'] == tests['failures'] == 0
    rows = []
    for case_index, case in enumerate(frozen['cases'] + frozen['controls']):
        source = tuple(tuple(w) for w in case['source'])
        outcomes, measurements = {}, []
        for repetition in range(3):
            shift = (case_index + repetition) % len(new.ARMS)
            order = new.ARMS[shift:] + new.ARMS[:shift]
            for arm in order:
                result, measurement = measure(source, arm, repetition == 2)
                measurement['repetition'] = repetition
                measurements.append(measurement)
                if arm in outcomes:
                    assert outcomes[arm] == result
                else:
                    outcomes[arm] = result
        audits = {arm: audit_outcome(source, outcomes[arm]) for arm in new.ARMS}
        rows.append({'id': case['id'], 'source': source,
            'fresh': case['id'].startswith('fresh-'), 'arms': outcomes,
            'measurements': measurements, 'independent_audits': audits})
        print(json.dumps({'completed_case': case['id'],
            'status': {arm: outcomes[arm]['status'] for arm in new.ARMS}}), flush=True)
    totals = {}
    for arm in new.ARMS:
        all_measurements = [m for row in rows for m in row['measurements'] if m['arm'] == arm]
        totals[arm] = {
            'fresh_found': sum(row['arms'][arm]['status'] == 'found' for row in rows if row['fresh']),
            'fresh_cases': 12,
            'controls_found': sum(row['arms'][arm]['status'] == 'found' for row in rows if not row['fresh']),
            'measured_invocations': len(all_measurements),
            'measured_worker_invocations': sum(len(row['arms'][arm]['workers'])*3 for row in rows),
            'all_measured_native_calls': sum(m['instrumented_native_calls'] for m in all_measurements),
            'native_call_categories': {key: sum(m['native_calls'][key] for m in all_measurements)
                for key in ('search', 'interior_replay', 'literal_lift_replay')},
            'all_measured_canonicalizations': sum(m['canonicalizations'] for m in all_measurements),
            'all_measured_source_actions': sum(m['source_action_evaluations'] for m in all_measurements),
            'all_measured_source_action_input_letters': sum(m['source_action_input_letters'] for m in all_measurements),
            'plain_elapsed_ns': sum(m['elapsed_ns'] for m in all_measurements if not m['tracemalloc_enabled']),
            'memory_run_elapsed_ns': sum(m['elapsed_ns'] for m in all_measurements if m['tracemalloc_enabled']),
            'maximum_traced_peak_bytes': max(m['traced_peak_bytes'] or 0 for m in all_measurements),
            'independent_audit_native_calls': sum(row['independent_audits'][arm]['inherited_independent_native_calls']
                                                  for row in rows)}
    pairwise = []
    for i, left in enumerate(new.ARMS):
        for right in new.ARMS[i+1:]:
            left_only, right_only, both, neither = [], [], [], []
            for row in rows:
                if not row['fresh']:
                    continue
                a, b = (row['arms'][arm]['status'] == 'found' for arm in (left, right))
                (both if a and b else left_only if a else right_only if b else neither).append(row['id'])
            pairwise.append({'left': left, 'right': right, 'left_only': left_only,
                             'right_only': right_only, 'both': both, 'neither': neither})
    return {'schema': 'Theory273ACExperiment-v1', 'baseline_commit': BASELINE,
        'freeze_sha256': sha(ROOT/'theory273-ac-freeze.json'),
        'tests_sha256': sha(ROOT/'theory273-ac-tests.json'),
        'successful_build_invocations': 1, 'failed_or_unrecorded_experiment_invocations': 0,
        'all_frozen_pins_match': True, 'selection_reconstructed_without_native_moves': True,
        'total_measured_invocations': sum(t['measured_invocations'] for t in totals.values()),
        'total_measured_worker_invocations': sum(t['measured_worker_invocations'] for t in totals.values()),
        'total_measured_author_native_calls': sum(t['all_measured_native_calls'] for t in totals.values()),
        'total_independent_certificate_audit_native_calls': sum(t['independent_audit_native_calls'] for t in totals.values()),
        'unit_test_author_native_calls': tests['author_native_calls'],
        'unit_test_independent_native_calls': tests['inherited_independent_native_calls'],
        'preprocessing_native_calls': 0, 'cases': rows, 'totals': totals,
        'pairwise_fresh_outcomes': pairwise, 'elapsed_ns': time.perf_counter_ns()-started,
        'equal_ceiling_not_equal_consumption': True, 'all_alternate_literal_paths_retained': True,
        'no_full_cap_infeasibility_or_optimality_claim': True,
        'automatic_promotions': 0,
        'reopening': ['new panel', 'different resource box', 'different fixed worker allocation or ordering',
                      'adaptive portfolio under a new freeze', 'new paid transport or target-fixed symmetry'],
        'nonclaims': ['general AC progress', 'signed native graph automorphism', 'signed quotient',
                      'learned-policy benefit', 'statistical significance', 'automatic native adapter']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--freeze', action='store_true')
    parser.add_argument('--build', action='store_true')
    args = parser.parse_args()
    if args.freeze == args.build:
        parser.error('choose exactly one of --freeze or --build')
    if args.freeze:
        result = freeze()
        path = install('theory273-ac-freeze.json', json_data(result))
        print(json.dumps({'artifact': path.name, 'sha256': sha(path), 'cases': len(result['cases']),
            'raw_unimodular_count': result['raw_unimodular_count'],
            'eligible_signed_orbits': result['eligible_signed_orbits'], 'native_calls': 0}))
    else:
        result = build()
        path = install('theory273-ac.json', json_data(result))
        print(json.dumps({'artifact': path.name, 'sha256': sha(path), 'totals': result['totals'],
            'total_measured_author_native_calls': result['total_measured_author_native_calls'],
            'total_independent_certificate_audit_native_calls': result['total_independent_certificate_audit_native_calls'],
            'elapsed_ns': result['elapsed_ns']}))
