"""Exact obstruction to enlarging T270 by signed row/ambient permutations.

This does not classify arbitrary automorphisms of the native move graph.
The only search engine used by the experiment remains the frozen T270 engine.
"""
from __future__ import annotations

from dataclasses import asdict
import itertools

import theory264_ac_receiver as ac
import theory270_ac as previous


def signed_action(state, permutation=(0, 1), signs=(1, 1)):
    """One of eight exact-T-fixing signed row/ambient transformations.

    Output row i is alpha(input row permutation[i]) ** signs[i], with
    alpha(x_permutation[i]) = x_i ** signs[i].  Exponent -1 means the
    full group-word inverse, not letterwise sign change.
    """
    ac.validate_state(state, ac.ORDINARY)
    if (type(permutation) is not tuple or permutation not in ((0, 1), (1, 0))
            or any(type(i) is not int for i in permutation)):
        raise ac.GuardError('literal two-row permutation required')
    if (type(signs) is not tuple or len(signs) != 2
            or any(type(s) is not int or s not in (-1, 1) for s in signs)):
        raise ac.GuardError('literal two-row signs required')
    images = {permutation[i] + 1: signs[i] * (i + 1) for i in range(2)}
    result = []
    for i in range(2):
        word = tuple(images[abs(a)] * (1 if a > 0 else -1) for a in state[permutation[i]])
        result.append(word if signs[i] == 1 else ac.inverse(word))
    return tuple(result)


def signed_stabilizer_audit():
    """Store all eight transformations and a native adjacency falsifier for six."""
    neighbors = tuple(ac.apply(ac.TARGET, move) for move in range(14))
    rows = []
    native_calls = 14
    for permutation in ((0, 1), (1, 0)):
        for signs in itertools.product((1, -1), repeat=2):
            assert signed_action(ac.TARGET, permutation, signs) == ac.TARGET
            row = {'permutation': permutation, 'signs': signs,
                   'exact_target_fixed': True, 'native_graph_automorphism': signs == (1, 1)}
            if signs == (1, 1):
                row['action'] = 'identity' if permutation == (0, 1) else 'rho'
            else:
                i = next(i for i in range(2) if signs[i] == -1)
                j = 1 - i
                move = 2 + 2 * permutation[i]
                original = ac.replay(ac.TARGET, (move,))
                native_calls += 1
                transformed = signed_action(original.target, permutation, signs)
                k = -signs[j]
                assert transformed[i] == (k * (j + 1), i + 1)
                assert transformed not in neighbors
                multiply = ac.move_table(ac.ORDINARY).index(ac.Move('multiply', i, j, k))
                conjugate = ac.move_table(ac.ORDINARY).index(ac.Move('conjugate', i, letter=k*(j+1)))
                repair = ac.replay(ac.TARGET, (multiply, conjugate), target=transformed)
                native_calls += 2
                assert (repair.atomic_length, repair.peak_total_length, repair.work) == (2, 3, 8)
                row['hostile'] = {'original_native_certificate': asdict(original),
                    'transformed_endpoint': transformed,
                    'transformed_endpoint_not_a_native_neighbor': True,
                    'shortest_native_repair_certificate': asdict(repair),
                    'minimum_atoms': 2,
                    'rejected_free_transport_caps': asdict(ac.Limits(1, 3, 5))}
            rows.append(row)
    return {'family_size_before_target_fixedness': 64, 'target_stabilizer_size': 8,
            'native_graph_automorphism_stabilizer_size': 2,
            'transforms': rows, 'literal_target_neighbors': neighbors,
            'native_validation_calls': native_calls,
            'classification_scope': 'signed ambient permutations, row permutations and independent row inversions only',
            'arbitrary_graph_automorphisms_classified': False, 'automatic_promotions': 0}


def exact_length_states(length):
    """Avoid the quadratic all-words-at-cap cross product of the old helper."""
    words = [[()]]
    for n in range(1, length + 1):
        words.append([w + (a,) for w in words[n - 1] for a in (1, -1, 2, -2)
                      if not w or w[-1] != -a])
    for n in range(length + 1):
        for left in words[n]:
            for right in words[length - n]:
                yield left, right


def independent_layer_oracle(source, limits, goal=ac.TARGET):
    """Literal exact-depth/minimum-work DP using the T270 independent kernel.

    This is a separately implemented bounded-feasibility oracle. It merges
    only identical literal states at identical depth, never signed orbits.
    Its inherited kernel is not a fresh independent mathematical lineage.
    """
    from test_theory270_ac_independent import independent_step
    initial = sum(map(len, source))
    frontier = {source: initial}
    calls = 0
    minima, sizes = {}, [1]
    for depth in range(limits.max_path_length + 1):
        if goal in frontier:
            minima[depth] = frontier[goal]
        if depth == limits.max_path_length:
            break
        following = {}
        for state, work in frontier.items():
            for move in range(14):
                calls += 1
                target = independent_step(state, move)
                length = sum(map(len, target))
                cost = work + length
                if length <= limits.max_total_relator_length and cost <= limits.max_work:
                    following[target] = min(following.get(target, cost), cost)
        frontier = following
        sizes.append(len(frontier))
    return {'found': bool(minima), 'minimum_work_by_exact_depth': minima,
            'states_by_exact_depth': sizes, 'native_calls': calls,
            'merging': 'identical literal state at identical atom depth, minimum work only',
            'orbit_merging': False}
