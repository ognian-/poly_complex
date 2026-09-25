"""Prospectively frozen larger T270 literal/C2 comparison and actual overhead.

stdout-only generator; --freeze selects raw inputs without any search.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
import gc
import hashlib
import json
import platform
from pathlib import Path
import statistics
import sys
import time
import tracemalloc

import theory264_ac_receiver as ac
import theory270_ac as previous
import theory271_ac as new
from test_theory270_ac_independent import independent_trace

ROOT = Path(__file__).resolve().parents[1]
BASELINE = '5ae54e5242d25db93bb6edf98750a9483f1044e6'
SALT = 'theory271-signed-stabilizer-obstruction-length8-v1:'
ARMS = ('literal', 'target-stabilizer-fold')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def freeze():
    predecessors = [f'theory{v}-ac-freeze.json' for v in range(265, 271)]
    excluded = set()

    def collect(value):
        if isinstance(value, dict):
            source = value.get('source')
            if isinstance(source, list) and len(source) == 2 and all(isinstance(w, list) for w in source):
                state = tuple(tuple(w) for w in source)
                try:
                    ac.validate_state(state, ac.ORDINARY)
                except ac.GuardError:
                    pass
                else:
                    excluded.add(previous.orbit_key(state))
            for child in value.values():
                collect(child)
        elif isinstance(value, list):
            for child in value:
                collect(child)

    for name in predecessors:
        collect(json.loads((ROOT / name).read_text()))
    excluded.add(previous.orbit_key(((-1,), (1, 2))))
    reservoir, raw = [], 0
    for source in new.exact_length_states(8):
        exponents = [[sum((1 if a > 0 else -1) for a in w if abs(a) == g)
                      for g in (1, 2)] for w in source]
        if abs(exponents[0][0]*exponents[1][1] - exponents[0][1]*exponents[1][0]) != 1:
            continue
        raw += 1
        if previous.orbit_key(source) in excluded:
            continue
        hashed = hashlib.sha256((SALT + json.dumps(source, separators=(',', ':'))).encode()).hexdigest()
        reservoir.append((hashed, source))
    chosen, represented = [], set()
    for hashed, source in sorted(reservoir):
        key = previous.orbit_key(source)
        if key in represented:
            continue
        chosen.append({'id': f'fresh-{len(chosen):02d}', 'source': source, 'selection_hash': hashed})
        represented.add(key)
        if len(chosen) == 24:
            break
    paths = [*predecessors, 'apoly/theory264_ac_receiver.py', 'apoly/presentation_residual_core.py',
             'apoly/theory270_ac.py', 'apoly/test_theory270_ac_independent.py',
             'theory270-ac.md', 'theory270-ac-independent-review.md',
             'apoly/theory271_ac.py', 'apoly/theory271_ac_experiment.py',
             'apoly/test_theory271_ac.py', 'atlas-deltas/theory270/atlas/manifest.json',
             'atlas-deltas/theory270/grammar-manifest.json']
    return {'schema': 'Theory271SignedStabilizerACFreeze-v1', 'baseline_commit': BASELINE,
            'salt': SALT, 'raw_unimodular_count': raw, 'eligible_raw_count': len(reservoir),
            'eligible_rho_orbits': len({previous.orbit_key(s) for _, s in reservoir}),
            'excluded_historical_rho_orbits': sorted(excluded), 'cases': chosen,
            'selection': '24 least salted raw freely reduced ordered length-eight determinant +/-1 sources, excluding predecessor rho-orbits and later duplicates; no reachability/success filter',
            'goal': ac.TARGET, 'arms': ARMS, 'limits': asdict(ac.Limits(5, 10, 42)),
            'native_budget_per_case': 2048,
            'controls': [{'id': 'wrong-ordered-target', 'source': ac.TARGET[::-1]},
                         {'id': 'nonunimodular', 'source': ((1, 1), (2, 2))},
                         {'id': 'rho-fixed-nonterminal', 'source': ((-1,), (-2,))}],
            'priority': 'unchanged pinned T270 total length/FIFO and move IDs 0..13',
            'measurement_protocol': {
                'online_plain_repeats': 3, 'exhaustive_plain_repeats': 1,
                'canonicalization_profile_repeats_each_phase': 1,
                'tracemalloc_profile_repeats_each_phase': 1,
                'order': 'case order, phase online then exhaustive; alternate first arm by case and pass index',
                'wall_scope': 'search call including certificate replay, in-memory event logs and event digest; excluding pre-run gc, raw selection, oracle, external trace replay and result serialization',
                'canonicalization_scope': 'separate timed wrapper around unchanged T270 orbit_key including rho state validation; wrapper overhead remains in separate all-in wall time',
                'memory_scope': 'separate tracemalloc peak allocated Python bytes during search; no timing wrapper; not RSS and not retained-key proxy',
                'no_warmup': True,
                'every_repeat_charged_in_all_in_accounting': True},
            'oracle': 'independent inherited native kernel, exact-depth literal minimum-work DP through same caps; no orbit merging',
            'holdout': 'new literal/rho-orbit inputs, same mathematical AC lineage; no whole-lineage or temporal holdout',
            'preparation_native_calls': 0, 'transition_cache': False, 'training': False,
            'signed_search_arm': False, 'automatic_promotions': 0,
            'pins': {p: sha(ROOT / p) for p in paths}}


def measured_search(source, arm, quota, limits, mode):
    gc.collect()
    original_key = previous.orbit_key
    canonical_ns = canonical_calls = 0

    def timed_key(state):
        nonlocal canonical_ns, canonical_calls
        start = time.perf_counter_ns()
        result = original_key(state)
        canonical_ns += time.perf_counter_ns() - start
        canonical_calls += 1
        return result

    if mode == 'canonicalization':
        previous.orbit_key = timed_key
    if mode == 'memory':
        tracemalloc.start()
    try:
        start = time.perf_counter_ns()
        result = previous.search(source, arm=arm, budget=quota, limits=limits)
        wall = time.perf_counter_ns() - start
        allocated, peak = tracemalloc.get_traced_memory() if mode == 'memory' else (None, None)
    finally:
        previous.orbit_key = original_key
        if mode == 'memory':
            tracemalloc.stop()
    if mode == 'canonicalization':
        assert canonical_calls == result['canonicalization_calls']
    measurement = {'mode': mode, 'wall_ns': wall,
        'native_search_calls': result['online_native_calls'],
        'native_final_replay_calls': result['final_replay_native_calls'],
        'canonicalization_calls': result['canonicalization_calls'],
        'timed_canonicalization_calls': canonical_calls if mode == 'canonicalization' else None,
        'canonicalization_ns': canonical_ns if mode == 'canonicalization' else None,
        'traced_python_allocated_bytes_at_return': allocated,
        'traced_python_peak_bytes': peak,
        'certificate_digest': ac.digest(result['certificate']) if result['certificate'] else None,
        'event_digest': result['event_digest']}
    return result, measurement


def audit_certificate(cert):
    source = tuple(tuple(w) for w in cert['source'])
    trace = independent_trace(source, cert['moves'])
    assert trace['target'] == ac.TARGET
    for k in ('atomic_length', 'peak_total_length', 'work'):
        assert trace[k] == cert[k]
    assert ac.digest(trace['states']) == cert['states_digest']
    return {'trace': trace['states'], 'independent_native_calls': len(cert['moves']),
            'all_ordered_endpoints_and_costs_match': True}


def build():
    build_start = time.perf_counter_ns()
    frozen = json.loads((ROOT / 'theory271-ac-freeze.json').read_text())
    for path, digest in frozen['pins'].items():
        assert sha(ROOT / path) == digest, path
    assert json.loads(json.dumps(freeze())) == frozen
    classification = new.signed_stabilizer_audit()
    cases = []
    for index, item in enumerate(frozen['cases'] + frozen['controls']):
        print('Theory271 AC case ' + item['id'], file=sys.stderr, flush=True)
        source = tuple(tuple(w) for w in item['source'])
        limits = ac.Limits(**frozen['limits'])
        outcomes, measurements = {}, {}
        for phase, quota in (('online', frozen['native_budget_per_case']), ('exhaustive', None)):
            modes = ['plain'] * (3 if phase == 'online' else 1) + ['canonicalization', 'memory']
            for repeat, mode in enumerate(modes):
                for arm in (ARMS if (index + repeat) % 2 == 0 else ARMS[::-1]):
                    name = arm + '-' + phase
                    result, measured = measured_search(source, arm, quota, limits, mode)
                    if name in outcomes:
                        assert result == outcomes[name], (item['id'], name, 'nondeterminism')
                    else:
                        outcomes[name] = result
                        measurements[name] = []
                    measurements[name].append(measured)
        oracle = new.independent_layer_oracle(source, limits)
        for arm in ARMS:
            result = outcomes[arm + '-exhaustive']
            assert result['status'] != 'budget_stop'
            assert (result['status'] == 'found') == oracle['found']
        certificates = {name: audit_certificate(r['certificate'])
                        for name, r in outcomes.items() if r['certificate']}
        cases.append({'id': item['id'], 'source': source,
            'role': 'fresh' if item['id'].startswith('fresh-') else 'control',
            'limits': asdict(limits), 'arms': outcomes, 'measurements': measurements,
            'independent_oracle': oracle, 'independent_certificate_replays': certificates})

    def summary(rows):
        result = {}
        for name in cases[0]['arms']:
            outcomes = [c['arms'][name] for c in rows]
            measurements = [m for c in rows for m in c['measurements'][name]]
            medians = [statistics.median(m['wall_ns'] for m in c['measurements'][name]
                                        if m['mode'] == 'plain') for c in rows]
            result[name] = {
                'found': sum(r['status'] == 'found' for r in outcomes),
                'capped_infeasible': sum(r['status'] == 'capped_infeasible' for r in outcomes),
                'budget_stop': sum(r['status'] == 'budget_stop' for r in outcomes),
                'native_calls_one_pass': sum(r['online_native_calls'] for r in outcomes),
                'retained_keys_sum': sum(r['retained_keys'] for r in outcomes),
                'retained_cost_labels_sum': sum(r['retained_cost_labels'] for r in outcomes),
                'cross_literal_orbit_prunes': sum(r['cross_literal_orbit_prunes'] for r in outcomes),
                'canonicalizations_one_pass': sum(r['canonicalization_calls'] for r in outcomes),
                'plain_per_case_median_wall_ns_sum': sum(medians),
                'canonicalization_profile_wall_ns_sum': sum(m['wall_ns'] for m in measurements if m['mode'] == 'canonicalization'),
                'canonicalization_ns_sum': sum(m['canonicalization_ns'] or 0 for m in measurements),
                'traced_python_peak_bytes_sum': sum(m['traced_python_peak_bytes'] or 0 for m in measurements),
                'traced_python_peak_bytes_max': max(m['traced_python_peak_bytes'] or 0 for m in measurements),
                'all_measurement_wall_ns': sum(m['wall_ns'] for m in measurements),
                'all_measurement_native_search_calls': sum(m['native_search_calls'] for m in measurements),
                'all_measurement_final_replay_calls': sum(m['native_final_replay_calls'] for m in measurements)}
        return result

    measurements = [m for c in cases for ms in c['measurements'].values() for m in ms]
    audits = [a for c in cases for a in c['independent_certificate_replays'].values()]
    return {'schema': 'Theory271SignedStabilizerACEvidence-v1', 'baseline_commit': BASELINE,
        'freeze_sha256': sha(ROOT / 'theory271-ac-freeze.json'), 'classification': classification,
        'cases': cases, 'fresh_summary': summary([c for c in cases if c['role'] == 'fresh']),
        'all_case_summary': summary(cases),
        'environment': {'python': sys.version, 'platform': platform.platform(),
                        'clock': str(time.get_clock_info('perf_counter')),
                        'timing_warning': 'one shared host, no isolated CPU or frequency control; descriptive measured costs, not a stable cross-machine speedup'},
        'accounting': {'native_search_calls_all_repeats': sum(m['native_search_calls'] for m in measurements),
            'native_final_replay_calls_all_repeats': sum(m['native_final_replay_calls'] for m in measurements),
            'classification_native_validation_calls': classification['native_validation_calls'],
            'independent_oracle_native_calls': sum(c['independent_oracle']['native_calls'] for c in cases),
            'independent_certificate_native_calls': sum(a['independent_native_calls'] for a in audits),
            'canonicalizations_all_repeats': sum(m['canonicalization_calls'] for m in measurements),
            'measurement_search_invocations': len(measurements),
            'all_measurement_wall_ns': sum(m['wall_ns'] for m in measurements),
            'whole_build_wall_ns_before_serialization': time.perf_counter_ns() - build_start,
            'preprocessing_native_calls': 0,
            'pre_run_gc_and_raw_selection_in_whole_build_not_search_measurements': True,
            'memory_is_python_allocation_peak_not_rss': True,
            'sums_of_per_case_peaks_are_not_simultaneous_peak_memory': True},
        'native_certificates_retained_in_full': True,
        'duplicate_repeat_certificates_reference_identical_stored_outcome_by_digest': True,
        'effective_independent_mathematical_families_at_most': 1,
        'automatic_promotions': 0, 'sibling_writes_or_submissions': 0, 'training': False,
        'main_adjudication': 'pending; advisory lane only'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--freeze', action='store_true')
    args = parser.parse_args()
    print(json.dumps(freeze() if args.freeze else build(), sort_keys=True, separators=(',', ':')))
