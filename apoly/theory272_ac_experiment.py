"""Stdout-only prospective paid-signed-macro comparison; --freeze does no search."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import platform
import statistics
import sys
import time
import tracemalloc

import theory264_ac_receiver as ac
import theory270_ac as previous
import theory271_ac as old
import theory272_ac as new
from test_theory270_ac_independent import independent_trace

ROOT = Path(__file__).resolve().parents[1]
BASELINE = 'a436032b688980c514780ae6f0e5e21968ab7c75'
SALT = 'theory272-paid-signed-macro-prospective-v1:'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def signed_key(state):
    return min(new.action(state, g) for g in new.GROUP)


def freeze():
    predecessors = [f'theory{n}-ac-freeze.json' for n in range(265, 272)]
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
                    excluded.add(signed_key(state))
            for child in value.values():
                collect(child)
        elif isinstance(value, list):
            for child in value:
                collect(child)
    for name in predecessors:
        collect(json.loads((ROOT / name).read_text()))
    excluded.add(signed_key(((-1,), (1, 2))))
    reservoir, raw = [], 0
    for state in old.exact_length_states(8):
        exponents = [[sum((1 if a > 0 else -1) for a in w if abs(a) == g)
                      for g in (1, 2)] for w in state]
        if abs(exponents[0][0] * exponents[1][1] - exponents[0][1] * exponents[1][0]) != 1:
            continue
        raw += 1
        key = signed_key(state)
        if key in excluded:
            continue
        hashed = hashlib.sha256((SALT + json.dumps(state, separators=(',', ':'))).encode()).hexdigest()
        reservoir.append((hashed, state, key))
    chosen, seen = [], set()
    for hashed, state, key in sorted(reservoir):
        if key in seen:
            continue
        chosen.append({'id': f'fresh-{len(chosen):02d}', 'source': state, 'selection_hash': hashed})
        seen.add(key)
        if len(chosen) == 12:
            break
    paths = predecessors + ['apoly/theory264_ac_receiver.py', 'apoly/presentation_residual_core.py',
        'apoly/theory270_ac.py', 'apoly/theory271_ac.py', 'apoly/test_theory270_ac_independent.py',
        'apoly/theory272_ac.py', 'apoly/theory272_ac_experiment.py', 'apoly/test_theory272_ac.py',
        'theory271-ac.md', 'atlas-deltas/theory271/atlas/manifest.json',
        'atlas-deltas/theory271/grammar-manifest.json']
    return {'schema': 'Theory272PaidSignedACFreeze-v1', 'baseline_commit': BASELINE, 'salt': SALT,
        'selection': '12 least salted raw length-eight determinant +/-1 inputs, one per signed orbit; exclude all predecessor signed orbits; no native search or success filter',
        'signed_orbits_for_input_exclusion_only_not_search': True,
        'raw_unimodular_count': raw, 'eligible_literals': len(reservoir),
        'eligible_signed_orbits': len({key for _, _, key in reservoir}),
        'excluded_historical_signed_orbits': sorted(excluded), 'cases': chosen,
        'controls': [{'id': 'wrong-order', 'source': ac.TARGET[::-1]},
                     {'id': 'nonunimodular', 'source': ((1, 1), (2, 2))},
                     {'id': 'negative-target', 'source': ((-1,), (-2,))},
                     {'id': 'left-counteredge', 'source': ((-2, 1), (2,))}],
        'target': ac.TARGET, 'limits': asdict(ac.Limits(5, 10, 42)),
        'arms': new.ARMS, 'online_native_quota': 2048,
        'proposals': {'literal_and_C2': [[m] for m in range(14)],
                      'C2-paid-left': new.LEFT_MACROS + tuple((m,) for m in range(14))},
        'priority': 'total endpoint length then FIFO; unchanged native move order after four paid left macros',
        'macro_charge': 'all native applications attempted, including partial rejection/quota; atom and work caps check actual expanded path; peak checked at every intermediate state',
        'measurements': {'online_plain_repeats': 2, 'exhaustive_plain_repeats': 1,
            'memory_repeats_each_phase': 1, 'warmup': False,
            'order': 'case, online then exhaustive, repeat; rotate arm start by case and repeat',
            'wall_scope': 'whole search call including native final replay, event digest and in-memory logs',
            'memory_scope': 'separate tracemalloc search peak, Python allocations not RSS; per-case sums not simultaneous peak',
            'every_repeat_charged': True},
        'oracle': 'inherited independent native kernel exact-depth literal minimum-work DP; no orbit keys',
        'transport_claim': 'Anew=A+2b; Bnew=B; Wnew=W+sum_bad(Lprev+Lnext)',
        'coherence': 'group action on path words modulo adjacent identical inversion deletion, not a cost-preserving action on native paths',
        'nonclaims': ['signed quotient or same-cap signed dominance', 'globally optimal macros',
                      'general AC', 'nonreachability outside frozen caps', 'learned performance'],
        'holdout': 'new signed-orbit inputs inside one existing mathematical lineage, not temporal or whole-lineage holdout',
        'automatic_promotions': 0, 'training': False, 'transition_cache': False,
        'preparation_native_calls': 0, 'pins': {p: sha(ROOT / p) for p in paths}}


def measure(source, arm, budget, limits, memory):
    if memory:
        tracemalloc.start()
    start = time.perf_counter_ns()
    try:
        outcome = new.search(source, arm=arm, budget=budget, limits=limits)
        wall = time.perf_counter_ns() - start
        peak = tracemalloc.get_traced_memory()[1] if memory else None
    finally:
        if memory:
            tracemalloc.stop()
    return outcome, {'mode': 'memory' if memory else 'plain', 'wall_ns': wall,
        'python_peak_bytes': peak, 'native_calls': outcome['native_calls'],
        'final_replay_native_calls': outcome['final_replay_native_calls'],
        'canonicalizations': outcome['canonicalizations'], 'event_digest': outcome['event_digest'],
        'certificate_digest': ac.digest(outcome['certificate']) if outcome['certificate'] else None}


def build():
    start = time.perf_counter_ns()
    frozen = json.loads((ROOT / 'theory272-ac-freeze.json').read_text())
    for p, digest in frozen['pins'].items():
        assert sha(ROOT / p) == digest, p
    assert json.loads(json.dumps(freeze())) == frozen
    limits = ac.Limits(**frozen['limits'])
    rows = []
    transport_receipts = []
    for g in new.GROUP:
        transport_receipts.append(new.transport_certificate(ac.TARGET, (2, 4, 6, 1), g))
    for index, item in enumerate(frozen['cases'] + frozen['controls']):
        print('Theory272 AC ' + item['id'], file=sys.stderr, flush=True)
        source = tuple(tuple(w) for w in item['source'])
        outcomes, measurements = {}, {}
        for phase, quota in (('online', frozen['online_native_quota']), ('exhaustive', None)):
            modes = [False] * (2 if phase == 'online' else 1) + [True]
            for repeat, memory in enumerate(modes):
                rotation = (index + repeat) % len(new.ARMS)
                for arm in new.ARMS[rotation:] + new.ARMS[:rotation]:
                    name = arm + '-' + phase
                    out, measured = measure(source, arm, quota, limits, memory)
                    if name in outcomes:
                        assert out == outcomes[name], 'nondeterministic search'
                    else:
                        outcomes[name], measurements[name] = out, []
                    measurements[name].append(measured)
        oracle = old.independent_layer_oracle(source, limits)
        certificates = {}
        for name, outcome in outcomes.items():
            if name.endswith('exhaustive'):
                assert outcome['status'] != 'budget_stop'
                assert (outcome['status'] == 'found') == oracle['found']
            cert = outcome['certificate']
            if cert:
                trace = independent_trace(source, cert['moves'])
                assert trace['target'] == ac.TARGET
                assert all(trace[k] == cert[k] for k in ('work', 'atomic_length', 'peak_total_length'))
                assert ac.digest(trace['states']) == cert['states_digest']
                certificates[name] = {'independent_native_calls': len(cert['moves']), 'trace': trace}
        rows.append({**item, 'role': 'fresh' if item['id'].startswith('fresh') else 'control',
            'outcomes': outcomes, 'measurements': measurements, 'independent_oracle': oracle,
            'independent_certificate_replays': certificates})
    def summary(cases):
        output = {}
        for name in rows[0]['outcomes']:
            out = [r['outcomes'][name] for r in cases]
            ms = [m for r in cases for m in r['measurements'][name]]
            output[name] = {'found': sum(o['status'] == 'found' for o in out),
                'capped_infeasible': sum(o['status'] == 'capped_infeasible' for o in out),
                'budget_stop': sum(o['status'] == 'budget_stop' for o in out),
                'one_pass_native_calls': sum(o['native_calls'] for o in out),
                'retained_keys_sum': sum(o['retained_keys'] for o in out),
                'macro_started': sum(o['macros_started'] for o in out),
                'macro_completed': sum(o['macros_completed'] for o in out),
                'plain_per_case_median_wall_ns_sum': sum(statistics.median(m['wall_ns'] for m in r['measurements'][name] if m['mode'] == 'plain') for r in cases),
                'python_peak_bytes_sum': sum(m['python_peak_bytes'] or 0 for m in ms),
                'python_peak_bytes_max': max(m['python_peak_bytes'] or 0 for m in ms)}
        return output
    all_ms = [m for r in rows for ms in r['measurements'].values() for m in ms]
    return {'schema': 'Theory272PaidSignedACEvidence-v1', 'baseline_commit': BASELINE,
        'freeze_sha256': sha(ROOT / 'theory272-ac-freeze.json'), 'cases': rows,
        'transport_receipts': transport_receipts,
        'fresh_summary': summary(rows[:len(frozen['cases'])]), 'all_summary': summary(rows),
        'accounting': {'measured_search_invocations': len(all_ms),
            'native_search_calls_all_repeats': sum(m['native_calls'] for m in all_ms),
            'final_replay_native_calls_all_repeats': sum(m['final_replay_native_calls'] for m in all_ms),
            'canonicalizations_all_repeats': sum(m['canonicalizations'] for m in all_ms),
            'independent_oracle_native_calls': sum(r['independent_oracle']['native_calls'] for r in rows),
            'independent_certificate_native_calls': sum(a['independent_native_calls'] for r in rows for a in r['independent_certificate_replays'].values()),
            'transport_native_validation_calls': sum(t['native_validation_calls'] for t in transport_receipts),
            'measurement_wall_ns': sum(m['wall_ns'] for m in all_ms),
            'whole_build_wall_ns_before_serialization': time.perf_counter_ns() - start,
            'preprocessing_native_calls': 0, 'unit_suite_and_review_accounted_separately': True},
        'environment': {'python': sys.version, 'platform': platform.platform(),
            'warning': 'shared host, no CPU isolation; descriptive local timing only'},
        'effective_independent_mathematical_families_at_most': 1,
        'automatic_promotions': 0, 'training': False, 'sibling_writes_or_submissions': 0}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--freeze', action='store_true')
    args = parser.parse_args()
    print(json.dumps(freeze() if args.freeze else build(), sort_keys=True, separators=(',', ':')))
