"""Frozen literal versus target-fixing quotient experiment; stdout only.

--freeze selects raw inputs without searches. Default execution verifies all
pins and prints compact JSON to keep complete native evidence capturable.
"""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import sys

import theory264_ac_receiver as ac
import theory267_ac_graph as graph
import theory270_ac as new
from test_theory269_ac_independent import full_path_tree

ROOT = Path(__file__).resolve().parents[1]
BASELINE = '7aec3ae1f505b951c3fca1d8a63b52b3f71a7b2b'
SALT = 'theory270-target-stabilizer-v1:'
ARMS = ('literal', 'target-stabilizer-fold')


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def freeze():
    previous = [f'theory{i}-ac-freeze.json' for i in range(265, 270)]
    excluded = set()
    def collect(value):
        if isinstance(value, dict):
            s = value.get('source')
            if isinstance(s, list) and len(s) == 2 and all(isinstance(w, list) for w in s):
                state = tuple(tuple(w) for w in s)
                try:
                    ac.validate_state(state, ac.ORDINARY)
                except ac.GuardError:
                    pass
                else:
                    excluded.add(new.orbit_key(state))
            for child in value.values():
                collect(child)
        elif isinstance(value, list):
            for child in value:
                collect(child)
    for name in previous:
        collect(json.loads((ROOT / name).read_text()))
    excluded.add(new.orbit_key(((-1,), (1, 2))))
    exp = lambda word, g: sum(1 if a > 0 else -1 for a in word if abs(a) == g)
    reservoir, raw_count = [], 0
    for source in graph.states_at_cap(6):
        r, s = source
        if len(r) + len(s) != 6 or abs(exp(r, 1)*exp(s, 2) - exp(r, 2)*exp(s, 1)) != 1:
            continue
        raw_count += 1
        if new.orbit_key(source) in excluded:
            continue
        salted = SALT + json.dumps(source, separators=(',', ':'))
        reservoir.append((hashlib.sha256(salted.encode()).hexdigest(), source))
    reservoir.sort()
    chosen, represented = [], set()
    for h, source in reservoir:
        key = new.orbit_key(source)
        if key not in represented:
            chosen.append({'id': f'fresh-{len(chosen):02d}', 'source': source, 'selection_hash': h})
            represented.add(key)
        if len(chosen) == 16:
            break
    paths = [*previous, 'apoly/theory270_ac.py', 'apoly/theory270_ac_experiment.py',
             'apoly/test_theory270_ac.py', 'apoly/theory264_ac_receiver.py',
             'apoly/presentation_residual_core.py', 'apoly/theory267_ac_graph.py',
             'apoly/theory267_ac_masks.py', 'apoly/test_theory269_ac_independent.py',
             'theory269-ac.md', 'theory269-ac-independent-review.md',
             'theory268-ac-independent-review.md', 'atlas-deltas/theory269/atlas/manifest.json',
             'atlas-deltas/theory269/grammar-manifest.json']
    sibling = ROOT.parent / 'Andrews-Curtis/competition/tools/verifier'
    return {'schema': 'Theory270TargetStabilizerACFreeze-v1', 'baseline_commit': BASELINE,
            'selection': '16 least salted raw freely reduced ordered rank-two length-six determinant +/-1 sources after excluding historical rho-orbits; skip subsequent candidates in an already selected rho-orbit. No reachability or solver-success filter.',
            'salt': SALT, 'raw_unimodular_count': raw_count, 'eligible_raw_count': len(reservoir),
            'eligible_rho_orbits': len({new.orbit_key(s) for _, s in reservoir}),
            'excluded_historical_rho_orbits': sorted(excluded), 'cases': chosen,
            'goal': ac.TARGET, 'arms': ARMS, 'native_budget_per_case': 768,
            'limits': asdict(ac.Limits(4, 8, 32)),
            'priority': 'total relator length then FIFO; native move IDs0..13; atoms/work Pareto labels under a fixed peak cap',
            'controls': [{'id': 'wrong-ordered-target', 'source': ac.TARGET[::-1]},
                         {'id': 'nonunimodular', 'source': ((1, 1), (2, 2))},
                         {'id': 'rho-fixed-nonterminal', 'source': ((-1,), (-2,))}],
            'calibration': {'id': 'inherited-row-swap-hostile', 'source': ((-1,), (1, 2)),
                            'limits': asdict(ac.Limits(3, 5, 600)), 'native_budget': 2000},
            'exhaustive_checks': 'both arms rerun with online budget=None, same finite native caps; independent literal unpruned path-tree oracle through same atom/peak/work caps',
            'finite_symmetry_audit_total_length_cap': 4,
            'preparation': 'no guide, training, transition cache or native graph preparation used by either search arm; finite symmetry audit is separate validation cost',
            'budget_scope': 'all attempted native applications including loops/rejections; final local and sibling certificate replay and independent oracle calls separately charged; symbolic rho/key/heap work not equated to kernel calls',
            'role_freshness': 'AC attacker slot reused from T269 because orchestration thread limit prevented another fresh slot; fresh blind and source lanes separately staffed by main',
            'holdout': 'new raw literals and rho-orbits relative to five pinned predecessor panels; same AC lineage, no whole-lineage/temporal independence claim',
            'pins': {p: sha(ROOT / p) for p in paths},
            'read_only_sibling_pins': {str(p): sha(p) for p in (sibling/'core.py', sibling/'canon.py', sibling/'__init__.py', sibling/'data/move_spec.json')},
            'automatic_promotions': 0,
            'nonclaims': ['free row swap or generator renaming as a native atom', 'rank-changing transport',
                          'global AC completeness', 'finite-online completeness', 'optimal certificate',
                          'runtime speedup', 'default whole-atlas policy']}


def symmetry_audit(cap):
    states = graph.states_at_cap(cap)
    transformed_moves = [new.conjugate_move(m) for m in range(14)]
    calls = checks = 0
    for source in states:
        assert new.rho(new.rho(source)) == source
        assert sum(map(len, new.rho(source))) == sum(map(len, source))
        for move in range(14):
            left = ac.apply(source, move)
            right = ac.apply(new.rho(source), transformed_moves[move])
            calls += 2
            assert new.rho(left) == right
            checks += 1
    keys = {new.orbit_key(s) for s in states}
    fixed = sum(new.rho(s) == s for s in states)
    assert 2*len(keys) == len(states) + fixed
    return {'total_length_cap': cap, 'literal_states': len(states),
            'rho_orbits': len(keys), 'fixed_states': fixed,
            'state_count_reduction': len(states) - len(keys),
            'native_equivariance_checks': checks, 'local_native_calls': calls,
            'move_involution': transformed_moves,
            'exact_goal_fixed': new.rho(ac.TARGET) == ac.TARGET,
            'wrong_ordered_goal_in_different_orbit': new.orbit_key(ac.TARGET) != new.orbit_key(ac.TARGET[::-1]),
            'orbit_census_digest': ac.digest(sorted(keys)),
            'scope': 'separate finite validation; not search preprocessing or an infinite-graph census'}


def audit(raw):
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(ROOT.parent / 'Andrews-Curtis/competition/tools'))
    from verifier import core
    state = raw['source']
    states = [state]
    for move in raw['moves']:
        state = core.apply_move(state, move)
        states.append(state)
    lengths = [sum(map(len, s)) for s in states]
    assert (state, len(raw['moves']), max(lengths), sum(lengths), ac.digest(states)) == (
        raw['target'], raw['atomic_length'], raw['peak_total_length'], raw['work'], raw['states_digest'])
    return {'independent_sibling_native_calls': len(raw['moves']),
            'literal_endpoint_peak_work_history_match': True, 'state_trace': states}


def build():
    f = json.loads((ROOT / 'theory270-ac-freeze.json').read_text())
    assert json.loads(json.dumps(freeze())) == f
    for p, h in {**f['pins'], **f['read_only_sibling_pins']}.items():
        assert sha(Path(p) if p.startswith('/') else ROOT/p) == h, p
    validation = symmetry_audit(f['finite_symmetry_audit_total_length_cap'])
    cases = []
    for item in f['cases'] + f['controls'] + [f['calibration']]:
        source = tuple(tuple(w) for w in item['source'])
        is_calibration = item['id'] == f['calibration']['id']
        limits = ac.Limits(**(item['limits'] if is_calibration else f['limits']))
        budget = item['native_budget'] if is_calibration else f['native_budget_per_case']
        outcomes = {}
        for arm in ARMS:
            for phase, quota in (('online', budget), ('exhaustive', None)):
                row = new.search(source, arm=arm, budget=quota, limits=limits)
                if row['certificate']:
                    row['independent_audit'] = audit(row['certificate'])
                outcomes[arm+'-'+phase] = row
        oracle = full_path_tree(source, asdict(limits))
        assert all((outcomes[arm+'-exhaustive']['status'] == 'found') == oracle['found'] for arm in ARMS)
        assert all(outcomes[arm+'-exhaustive']['status'] != 'budget_stop' for arm in ARMS)
        cases.append({'id': item['id'], 'source': source, 'limits': asdict(limits),
            'role': 'fresh' if item['id'].startswith('fresh-') else ('inherited-calibration' if is_calibration else 'control'),
            'arms': outcomes, 'independent_path_tree_oracle': oracle,
            'exhaustive_feasibility_agrees_with_unpruned_independent_oracle': True})
    def summarize(rows):
        out = {}
        for name in cases[0]['arms']:
            results = [c['arms'][name] for c in rows]
            out[name] = {'found': sum(r['status'] == 'found' for r in results),
                'capped_infeasible': sum(r['status'] == 'capped_infeasible' for r in results),
                'budget_stop': sum(r['status'] == 'budget_stop' for r in results),
                'online_native_calls': sum(r['online_native_calls'] for r in results),
                'retained_keys_sum': sum(r['retained_keys'] for r in results),
                'retained_cost_labels_sum': sum(r['retained_cost_labels'] for r in results),
                'cross_literal_orbit_prunes': sum(r['cross_literal_orbit_prunes'] for r in results),
                'canonicalization_calls': sum(r['canonicalization_calls'] for r in results),
                'returned_atoms': sum(r['certificate']['atomic_length'] for r in results if r['certificate']),
                'returned_work': sum(r['certificate']['work'] for r in results if r['certificate'])}
        return out
    all_results = [r for c in cases for r in c['arms'].values()]
    final_atoms = sum(r['final_replay_native_calls'] for r in all_results)
    local_search = sum(r['online_native_calls'] for r in all_results)
    return {'schema': 'Theory270TargetStabilizerACEvidence-v1', 'baseline_commit': BASELINE,
            'freeze_sha256': sha(ROOT / 'theory270-ac-freeze.json'), 'symmetry_validation': validation,
            'cases': cases, 'fresh_summary': summarize([c for c in cases if c['role'] == 'fresh']),
            'all_case_summary': summarize(cases),
            'accounting': {'search_preprocessing_native_calls': 0,
                'local_search_native_calls': local_search,
                'separate_symmetry_audit_native_calls': validation['local_native_calls'],
                'final_local_certificate_native_calls': final_atoms,
                'total_local_native_calls': local_search + validation['local_native_calls'] + final_atoms,
                'independent_sibling_native_calls': sum(r.get('independent_audit', {}).get('independent_sibling_native_calls', 0) for r in all_results),
                'independent_unpruned_oracle_native_calls': sum(c['independent_path_tree_oracle']['native_calls'] for c in cases),
                'symbolic_rho_pruning_checks': sum(r['additional_rho_pruning_checks'] for r in all_results),
                'symbolic_canonicalizations': sum(r['canonicalization_calls'] for r in all_results),
                'wall_clock_or_heap_memory_equated': False},
            'native_paths_remain_literal': True, 'automatic_promotions': 0,
            'sibling_writes_or_submissions': 0, 'training': False,
            'effective_independent_mathematical_families_at_most': 1,
            'main_adjudication': 'pending; advisory lane only'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--freeze', action='store_true')
    args = parser.parse_args()
    print(json.dumps(freeze() if args.freeze else build(), sort_keys=True, separators=(',', ':')))
