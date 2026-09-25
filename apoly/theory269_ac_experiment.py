"""Prospective, bounded orientation-vs-orbit search comparison.

--freeze prints prospective inputs without calling a search or graph builder.
Default execution checks that freeze and prints evidence; it writes no files.
"""
from __future__ import annotations

from dataclasses import asdict
import argparse
import hashlib
import json
from pathlib import Path
import sys

import theory264_ac_receiver as ac
import theory267_ac_graph as graph
import theory268_ac_experiment as old
import theory269_ac as corrected

ROOT = Path(__file__).resolve().parents[1]
BASELINE = '33ab367f6ba307a31ec868f85157ea780819ee3c'
SALT = 'theory269-oriented-caps-v1:'


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def freeze():
    files = ['apoly/theory264_ac_receiver.py', 'apoly/presentation_residual_core.py',
             'apoly/theory267_ac_graph.py', 'apoly/theory267_ac_masks.py',
             'apoly/theory268_ac_transport.py', 'apoly/theory268_ac_experiment.py',
             'apoly/theory269_ac.py', 'apoly/theory269_ac_experiment.py',
             'apoly/test_theory269_ac.py', 'theory268-ac-independent-review.md',
             'theory268-ac-freeze.json', 'theory267-ac-freeze.json',
             'theory266-ac-freeze.json', 'atlas-deltas/theory268/atlas/manifest.json',
             'atlas-deltas/theory268/grammar-manifest.json']
    excluded = set()
    def collect(value):
        if isinstance(value, dict):
            source = value.get('source')
            if isinstance(source, list) and len(source) == 2 and all(isinstance(w, list) for w in source):
                excluded.add(tuple(tuple(w) for w in source))
            for v in value.values():
                collect(v)
        elif isinstance(value, list):
            for v in value:
                collect(v)
    for name in ('theory266-ac-freeze.json', 'theory267-ac-freeze.json', 'theory268-ac-freeze.json'):
        collect(json.loads((ROOT / name).read_text()))
    calibration = ((-1,), (1, 2))
    excluded.add(calibration)
    exponent = lambda w, g: sum(1 if a > 0 else -1 for a in w if abs(a) == g)
    reservoir, before_exclusion = [], 0
    for source in graph.states_at_cap(4):
        r, s = source
        det = exponent(r, 1) * exponent(s, 2) - exponent(r, 2) * exponent(s, 1)
        if len(r) + len(s) != 4 or abs(det) != 1:
            continue
        before_exclusion += 1
        if source in excluded:
            continue
        raw = json.dumps(source, separators=(',', ':'))
        key = hashlib.sha256((SALT + raw).encode()).hexdigest()
        reservoir.append((key, source))
    reservoir.sort()
    sibling = ROOT.parent / 'Andrews-Curtis/competition/tools/verifier'
    external = [sibling / 'core.py', sibling / 'canon.py', sibling / '__init__.py',
                sibling / 'data/move_spec.json']
    return {'schema': 'Theory269OrientationCappedSearchFreeze-v1', 'baseline_commit': BASELINE,
            'selection': '16 least salted SHA256 raw freely reduced ordered rank-two length-four determinant +/-1 tuples, excluding all literal source fields in pinned T266/T267/T268 freezes; no search, primitive-word or success filter',
            'salt': SALT, 'unimodular_reservoir_before_exclusion': before_exclusion,
            'reservoir_size': len(reservoir), 'excluded_literal_sources': sorted(excluded),
            'cases': [{'id': f'fresh-{i:02d}', 'selection_hash': key, 'source': s}
                      for i, (key, s) in enumerate(reservoir[:16])],
            'fresh_limits': asdict(ac.Limits(3, 5, 20)), 'fresh_online_budget': 384,
            'calibration': {'id': 'inherited-T268-orientation-hostile', 'source': calibration,
                            'limits': asdict(ac.Limits(3, 5, 600)), 'online_budget': 2000,
                            'role': 'known counterexample, never a fresh or independent holdout'},
            'controls': [{'id': 'nonunimodular', 'source': ((1, 1), (2, 2))},
                         {'id': 'wrong-ordered-target', 'source': ((2,), (1,))},
                         {'id': 'fixed-stabilizer', 'source': ((1,), (1,))}],
            'goal': ac.TARGET, 'graph': {'length_cap': 3, 'heat_steps': 8},
            'arms': ['original-heat-fold', 'corrected-oriented', 'corrected-literal'],
            'exhaustive_checks': 'corrected-oriented budget=None and literal exact-depth minimum-work oracle; all native calls separately counted; finite native caps remain',
            'priority': 'all arms descending same exact orbit heat, total length, FIFO; native moves 0..13; atoms/work Pareto labels',
            'difference': 'original inherited orbit keys and early paid-alignment rule unchanged; both corrected policies only exact goal, differ solely by bijective key encoding',
            'budget_scope': 'online attempted native applies, noops and rejected endpoints; graph preparation, final replay, sibling audit and exhaustive oracle charged separately; no wall-clock equality',
            'preprocessing_cap': {'graph_native_calls': 4000, 'integer_terms': 20000},
            'pins': {p: sha(ROOT / p) for p in files},
            'read_only_sibling_pins': {str(p): sha(p) for p in external},
            'holdout': 'fresh literal inputs within same native AC lineage; no whole-lineage, temporal or training holdout',
            'nonclaims': ['general AC', 'global nonreachability', 'finite-online capped completeness',
                          'optimal proof cost', 'orientation key reduces state count', 'search speedup'],
            'automatic_promotions': 0}


def audit(raw):
    """Read-only sibling kernel reconstructs trace and every cost independently."""
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(ROOT.parent / 'Andrews-Curtis/competition/tools'))
    from verifier import core
    state = tuple(tuple(w) for w in raw['source'])
    trace = [state]
    for move in raw['moves']:
        state = core.apply_move(state, move)
        trace.append(state)
    lengths = [sum(map(len, s)) for s in trace]
    assert state == tuple(tuple(w) for w in raw['target'])
    assert (len(raw['moves']), max(lengths), sum(lengths), ac.digest(trace)) == (
        raw['atomic_length'], raw['peak_total_length'], raw['work'], raw['states_digest'])
    return {'independent_sibling_native_calls': len(raw['moves']),
            'ordered_endpoint_peak_work_history_equal': True, 'state_trace': trace}


def compact(result):
    """Keep certificates, useful terminal histories and deterministic log pins.

    Full local search logs remain returned by the frozen API and exactly
    reproducible; the published receipt avoids repeating identical records.
    """
    terminal = {ac.TARGET, ac.TARGET[::-1]}
    names = ('popped', 'accepted_arcs', 'pruning_witnesses', 'paid_alignment_attempts')
    logs = {name: result[name] for name in names if name in result}
    out = {name: value for name, value in result.items() if name not in names}
    out['search_log_digest'] = ac.digest(logs)
    out['search_log_sizes'] = {name: len(value) for name, value in logs.items()}
    out['terminal_orientations_popped'] = [row for row in logs.get('popped', []) if row['state'] in terminal]
    out['terminal_arcs'] = [row for row in logs.get('accepted_arcs', []) if row[1] in terminal]
    out['terminal_pruning_witnesses'] = [row for row in logs.get('pruning_witnesses', []) if row['state'] in terminal]
    out['log_reconstruction'] = 'frozen source/limits/heat/policy/budget reproduce full API logs; digest covers all omitted finite search events'
    return out


def build():
    path = ROOT / 'theory269-ac-freeze.json'
    frozen = json.loads(path.read_text())
    for name, expected in {**frozen['pins'], **frozen['read_only_sibling_pins']}.items():
        actual_path = Path(name) if name.startswith('/') else ROOT / name
        assert sha(actual_path) == expected, 'frozen dependency changed: ' + name
    assert json.loads(json.dumps(freeze())) == frozen
    heat, model = old.guide(frozen['graph']['length_cap'], frozen['graph']['heat_steps'])
    assert model['native_graph_apply_calls'] <= frozen['preprocessing_cap']['graph_native_calls']
    assert model['fold_heat_integer_terms'] <= frozen['preprocessing_cap']['integer_terms']
    cases = []
    calibration = frozen['calibration']
    for item in frozen['cases'] + frozen['controls'] + [calibration]:
        is_calibration = item['id'] == calibration['id']
        limits = ac.Limits(**(item['limits'] if is_calibration else frozen['fresh_limits']))
        budget = item['online_budget'] if is_calibration else frozen['fresh_online_budget']
        source = tuple(tuple(w) for w in item['source'])
        inherited = old.search(source, 'heat-fold', heat, budget=budget, limits=limits)
        oriented = corrected.search(source, heat=heat, budget=budget, limits=limits)
        literal = corrected.search(source, heat=heat, policy='literal', budget=budget, limits=limits)
        assert {k: v for k, v in oriented.items() if k != 'policy'} == {k: v for k, v in literal.items() if k != 'policy'}
        exhaustive = corrected.search(source, heat=heat, budget=None, limits=limits)
        oracle = corrected.literal_oracle(source, limits=limits)
        assert exhaustive['status'] == oracle['status']
        arms = {'original-heat-fold': inherited, 'corrected-oriented': oriented,
                'corrected-literal': literal, 'corrected-exhaustive': exhaustive,
                'literal-layer-oracle': oracle}
        for result in arms.values():
            if result['certificate']:
                result['independent_audit'] = audit(result['certificate'])
        arms = {name: compact(result) for name, result in arms.items()}
        cases.append({'id': item['id'], 'source': source,
                      'role': 'inherited-calibration' if is_calibration else ('fresh' if item['id'].startswith('fresh-') else 'hostile-control'),
                      'limits': asdict(limits), 'arms': arms,
                      'corrected_literal_identical_except_key_name': True,
                      'exhaustive_oracle_feasibility_equal': True})
    def totals(rows, arm):
        results = [row['arms'][arm] for row in rows]
        return {'found': sum(r['status'] == 'found' for r in results),
                'online_native_calls': sum(r.get('online_native_calls', 0) for r in results),
                'oracle_native_calls': sum(r.get('native_calls', 0) for r in results),
                'returned_atoms': sum(r['certificate']['atomic_length'] for r in results if r['certificate']),
                'returned_work': sum(r['certificate']['work'] for r in results if r['certificate']),
                'sibling_native_calls': sum(r.get('independent_audit', {}).get('independent_sibling_native_calls', 0) for r in results)}
    native_new_replays = sum(r.get('final_local_replay_native_calls_outside_online_quota',
                                  r.get('final_local_replay_native_calls', 0))
                             for c in cases for a, r in c['arms'].items() if a != 'original-heat-fold')
    old_atoms = sum(c['arms']['original-heat-fold']['certificate']['atomic_length']
                    for c in cases if c['arms']['original-heat-fold']['certificate'])
    sibling_atoms = sum(r.get('independent_audit', {}).get('independent_sibling_native_calls', 0)
                        for c in cases for r in c['arms'].values())
    return {'schema': 'Theory269OrientationCappedSearchEvidence-v1', 'baseline_commit': BASELINE,
            'freeze_sha256': sha(path), 'model': model, 'cases': cases,
            'fresh_summary': {a: totals([c for c in cases if c['role'] == 'fresh'], a)
                              for a in cases[0]['arms']},
            'all_case_summary': {a: totals(cases, a) for a in cases[0]['arms']},
            'accounting': {'shared_graph_native_calls': model['native_graph_apply_calls'],
                           'new_final_local_replay_native_calls': native_new_replays,
                           'original_final_local_replay_native_calls': old_atoms,
                           'original_quotient_reencoding_and_lift_extra_native_calls': 6 * old_atoms,
                           'independent_sibling_native_calls': sibling_atoms,
                           'old_extra_call_derivation': 'representative_edges uses 2 applies/atom; lift uses 2 applies/edge plus prefix and final replay, total 6 extras beyond search final replay',
                           'validation_scope': 'source shape checks and word validation, state/key costs, heap, hashing and integer arithmetic are not priced by native-call count; graph heat/audit terms recorded in model'},
            'automatic_promotions': 0, 'training': False,
            'effective_independent_new_families_at_most': 1,
            'main_adjudication': 'pending; no atlas or grammar mutation by this lane',
            'sibling_writes_or_submissions': 0,
            'historical_replays': 'only inherited hostile and current dependencies required to compare the corrected algorithm; no whole historical campaign replay'}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--freeze', action='store_true')
    args = parser.parse_args()
    print(json.dumps(freeze() if args.freeze else build(), sort_keys=True, indent=2))
