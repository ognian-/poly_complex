"""Post-experiment boundary transport audit using only inherited independent moves.

No search, policy comparison, author move function, or old evidence overwrite.
--freeze commits to the panel before --validate executes any native step.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from pathlib import Path
import time

from test_theory270_ac_independent import independent_states, independent_step

ROOT = Path(__file__).resolve().parents[1]
GROUP = tuple((p, e) for p in ((0, 1), (1, 0)) for e in itertools.product((1, -1), repeat=2))
PATHS = ((),) + tuple((m,) for m in range(14)) + (
    (2, 4, 6, 1), (0, 1, 3, 5, 8, 11), (2, 2, 2, 2, 2),
    (4, 4, 4, 4), (6, 13, 7, 12))
TARGETED = (
    {'id': 'inherited-calibration', 'source': ((-1,), (1, 2)), 'path': (11, 4, 0)},
    {'id': 'frozen-fresh-06', 'source': ((-1, 2, 1), (-1, -2, 1, 1, 2)), 'path': (2, 5, 10, 2, 1)},
    {'id': 'frozen-fresh-08', 'source': ((2, 1, -2, -1, -2), (2, 1, 2)), 'path': (2, 6, 5, 3)},
)


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def signed_state(state, element):
    p, e = element
    images = {p[i] + 1: e[i] * (i + 1) for i in range(2)}
    result = []
    for i in range(2):
        word = tuple(images[abs(a)] * (1 if a > 0 else -1) for a in state[p[i]])
        result.append(word if e[i] == 1 else tuple(-a for a in word[::-1]))
    return tuple(result)


def uncorrected_move(move, element):
    """Only row permutation + ambient substitution: no output row inversions."""
    p, e = element
    if move < 2:
        return p.index(move)
    if move < 6:
        row = (move - 2) // 2
        return 2 + 2 * p.index(row) + move % 2
    row = (move - 6) // 4
    a = (1, -1, 2, -2)[(move - 6) % 4]
    output_generator = p.index(abs(a) - 1)
    transformed_letter = (1 if a > 0 else -1) * e[output_generator] * (output_generator + 1)
    return 6 + 4 * p.index(row) + (1, -1, 2, -2).index(transformed_letter)


def boundary_path(path, element):
    inversions = tuple(i for i in range(2) if element[1][i] == -1)
    return inversions + tuple(uncorrected_move(m, element) for m in path) + inversions


def trace(source, path):
    states = [source]
    for move in path:
        states.append(independent_step(states[-1], move))
    lengths = tuple(sum(map(len, state)) for state in states)
    return {'states': states, 'lengths': lengths, 'target': states[-1],
            'cost': (len(path), max(lengths), sum(lengths))}


def freeze():
    paths = ['theory272-ac.md', 'theory272-ac-freeze.json', 'theory272-ac.json',
             'apoly/test_theory270_ac_independent.py', 'apoly/theory272_ac_alignment_validation.py']
    return {'schema': 'Theory272ACAlignmentFreeze-v1',
        'baseline_commit': 'a436032b688980c514780ae6f0e5e21968ab7c75',
        'chronology': 'new supplemental theorem validation after original policy experiment; no retuning',
        'state_panel': 'all independently enumerated freely reduced rank-two states of total length <=3',
        'group': GROUP, 'paths_at_every_state': PATHS, 'targeted_literal_certificates': TARGETED,
        'expected_exact_cost': '(A+2q, B, W+q*(Lsource+Ltarget)), q=count negative output rows',
        'native_searches': 0, 'performance_claim': False, 'automatic_promotions': 0,
        'pins': {p: sha(ROOT / p) for p in paths}}


def validate():
    start = time.perf_counter_ns()
    frozen = json.loads((ROOT / 'theory272-ac-alignment-freeze.json').read_text())
    assert frozen == json.loads(json.dumps(freeze()))
    old_freeze = json.loads((ROOT / 'theory272-ac-freeze.json').read_text())
    for path, digest in old_freeze['pins'].items():
        assert sha(ROOT / path) == digest, path
    calls = checks = 0
    transcripts = hashlib.sha256()
    def audit(source, path, element):
        nonlocal calls, checks
        original = trace(source, path)
        lifted_path = boundary_path(path, element)
        lifted = trace(signed_state(source, element), lifted_path)
        calls += len(path) + len(lifted_path)
        checks += 1
        q = sum(e == -1 for e in element[1])
        expected = (len(path) + 2*q, original['cost'][1],
                    original['cost'][2] + q*(original['lengths'][0] + original['lengths'][-1]))
        assert lifted['target'] == signed_state(original['target'], element)
        assert lifted['cost'] == expected
        payload = {'source': source, 'path': path, 'element': element,
                   'expanded_native_path': lifted_path, 'original': original, 'lifted': lifted}
        transcripts.update(json.dumps(payload, sort_keys=True, separators=(',', ':')).encode())
        return payload
    states = independent_states(3)
    for source in states:
        for path in PATHS:
            for element in GROUP:
                audit(source, path, element)
    exhaustive_calls, exhaustive_checks = calls, checks
    certificates = []
    for item in TARGETED:
        for element in GROUP:
            payload = audit(item['source'], item['path'], element)
            assert payload['original']['target'] == ((1,), (2,))
            assert payload['lifted']['target'] == ((1,), (2,))
            certificates.append({'id': item['id'], **payload})
    return {'schema': 'Theory272ACAlignmentValidation-v1',
        'freeze_sha256': sha(ROOT / 'theory272-ac-alignment-freeze.json'),
        'all_prior_experiment_dependency_pins_still_match': True,
        'original_freeze_sha256': sha(ROOT / 'theory272-ac-freeze.json'),
        'original_evidence_sha256': sha(ROOT / 'theory272-ac.json'),
        'states': len(states), 'actions': len(GROUP), 'paths_per_state': len(PATHS),
        'exhaustive_small_panel_checks': exhaustive_checks,
        'exhaustive_small_panel_independent_native_calls': exhaustive_calls,
        'targeted_certificate_checks': checks - exhaustive_checks,
        'targeted_independent_native_calls': calls - exhaustive_calls,
        'total_inherited_independent_native_calls': calls,
        'author_native_calls': 0, 'native_searches': 0,
        'all_endpoints_and_exact_cost_formulas_pass': True,
        'transcript_digest': transcripts.hexdigest(), 'targeted_full_certificates': certificates,
        'elapsed_ns': time.perf_counter_ns() - start,
        'successful_validation_invocations': 1, 'unrecorded_or_failed_native_invocations': 0,
        'independent_kernel_lineage': 'inherited Theory270 reviewer move/reduction kernel',
        'new_independent_mathematical_lineage_claimed': False,
        'authority': 'finite supplemental validation of Section7 all-word proof, not a benchmark improvement',
        'automatic_promotions': 0}


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--freeze', action='store_true')
    args = parser.parse_args()
    print(json.dumps(freeze() if args.freeze else validate(), sort_keys=True, separators=(',', ':')))
