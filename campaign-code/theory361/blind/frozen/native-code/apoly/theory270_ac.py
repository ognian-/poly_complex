"""A genuine target-stabilizer quotient of the ordinary rank-two AC graph.

rho swaps BOTH rows and ambient generator names.  It fixes (x,y), unlike
row swap alone.  Search prefixes remain literal native paths.  rho is never
inserted as a native atom; it transports hypothetical continuations in the
dominance proof.  No transition cache, guide or offline graph is required.
"""
from __future__ import annotations

from dataclasses import asdict
import heapq
import itertools

import theory264_ac_receiver as ac


def rename_letter(letter):
    if type(letter) is not int or abs(letter) not in (1, 2):
        raise ac.GuardError('rank-two signed generator required')
    return (3 - abs(letter)) * (1 if letter > 0 else -1)


def rho(state):
    ac.validate_state(state, ac.ORDINARY)
    return tuple(tuple(rename_letter(a) for a in word) for word in state[::-1])


def conjugate_move(move):
    native = ac.decode(move, ac.ORDINARY)
    transformed = ac.Move(native.kind, 1 - native.i,
        None if native.j is None else 1 - native.j, native.sign,
        None if native.letter is None else rename_letter(native.letter))
    return ac.move_table(ac.ORDINARY).index(transformed)


def orbit_key(state):
    return min(state, rho(state))


def transport_path(path):
    return tuple(conjugate_move(move) for move in path)


def dominates(left, right):
    return left[0] <= right[0] and left[1] <= right[1]


def search(source, *, target=ac.TARGET, arm='literal', budget=768,
           limits=ac.Limits(4, 8, 32)):
    """Finite resource-capped search, literal keys or rho-orbit keys.

    budget counts every attempted native apply, even rejected endpoints and
    loops. None explicitly disables this quota, not finite atom/peak/work caps.
    A folded target must be fixed by rho.  No source-fixedness is required.
    """
    if arm not in ('literal', 'target-stabilizer-fold'):
        raise ac.GuardError('unknown search arm')
    if budget is not None and (type(budget) is not int or budget < 0):
        raise ac.GuardError('literal nonnegative budget or None required')
    ac.replay(source, (), limits=limits)
    ac.validate_state(target, ac.ORDINARY)
    if arm == 'target-stabilizer-fold' and rho(target) != target:
        raise ac.GuardError('fold requires exact target fixed by rho')
    canonicalizations = 0
    def key(state):
        nonlocal canonicalizations
        if arm == 'literal':
            return state
        canonicalizations += 1
        return orbit_key(state)
    serial = itertools.count()
    initial = sum(map(len, source))
    queue = [(initial, next(serial), source, (), initial, initial)]
    best = {key(source): {(0, initial): (source, (), initial)}}
    calls = expanded = rejected = duplicate = stale = cross_prunes = 0
    popped, arcs, prunings = [], [], []
    found = None
    reason = 'finite native resource-capped queue exhausted'
    while queue:
        _, _, state, path, work, peak = heapq.heappop(queue)
        label = (len(path), work)
        if label not in best[key(state)]:
            stale += 1
            continue
        popped.append((state, path, work, peak))
        if state == target:
            found = path
            break
        if len(path) == limits.max_path_length:
            continue
        if budget is not None and calls >= budget:
            reason = 'online native quota; live expansion remains'
            break
        expanded += 1
        for move in range(14):
            if budget is not None and calls >= budget:
                reason = 'online native quota; partial expansion remains'
                break
            calls += 1
            nxt = ac.apply(state, move)
            total = sum(map(len, nxt))
            nw, np = work + total, max(peak, total)
            if np > limits.max_total_relator_length or nw > limits.max_work:
                rejected += 1
                continue
            newpath, cost = path + (move,), (len(path) + 1, nw)
            k = key(nxt)
            old = best.get(k, {})
            arcs.append((state, move, nxt, cost, np))
            witnesses = sorted(c for c in old if dominates(c, cost))
            if witnesses:
                duplicate += 1
                dominating_cost = witnesses[0]
                kept, kept_path, kept_peak = old[dominating_cost]
                cross = kept != nxt
                if cross:
                    assert arm == 'target-stabilizer-fold' and kept == rho(nxt)
                    cross_prunes += 1
                prunings.append({'discarded_state': nxt, 'discarded_path': newpath,
                    'discarded_atoms_work': cost, 'discarded_peak': np,
                    'retained_state': kept, 'retained_path': kept_path,
                    'retained_atoms_work': dominating_cost, 'retained_peak': kept_peak,
                    'continuation_transport': 'rho' if cross else 'identity',
                    'fixed_peak_cap': limits.max_total_relator_length})
                continue
            best[k] = {c: entry for c, entry in old.items() if not dominates(cost, c)}
            best[k][cost] = (nxt, newpath, np)
            heapq.heappush(queue, (total, next(serial), nxt, newpath, nw, np))
        if reason == 'online native quota; partial expansion remains':
            break
    cert = ac.replay(source, found, target=target, limits=limits) if found is not None else None
    exhausted = cert is None and reason == 'finite native resource-capped queue exhausted'
    return {'arm': arm, 'status': 'found' if cert else ('capped_infeasible' if exhausted else 'budget_stop'),
            'reason': None if cert else reason, 'certificate': asdict(cert) if cert else None,
            'limits': asdict(limits), 'online_native_budget': budget,
            'online_budget_disabled': budget is None, 'online_native_calls': calls,
            'expanded': expanded, 'cost_rejections': rejected, 'dominated_or_duplicate': duplicate,
            'stale_queue_entries': stale, 'cross_literal_orbit_prunes': cross_prunes,
            'retained_keys': len(best), 'retained_cost_labels': sum(map(len, best.values())),
            'queue_remaining': len(queue), 'canonicalization_calls': canonicalizations,
            'additional_rho_pruning_checks': cross_prunes,
            'initial_target_fixedness_checks': int(arm == 'target-stabilizer-fold'),
            'initial_preprocessing_native_calls': 0,
            'final_replay_native_calls': len(found) if found is not None else 0,
            'event_counts': {'popped': len(popped), 'accepted_arcs': len(arcs), 'prunings': len(prunings)},
            'event_digest': ac.digest({'popped': popped, 'accepted_arcs': arcs, 'prunings': prunings}),
            'cross_orbit_pruning_samples': [p for p in prunings if p['continuation_transport'] == 'rho'][:8],
            'target_orbit_is_literal_singleton': arm == 'target-stabilizer-fold',
            'native_paths_not_quotiented': True, 'automatic_promotions': 0,
            'reopening': [] if cert else ['finite atom/peak/work caps', 'receiver or exact target'] +
                         ([] if exhausted else ['online quota or proposal order'])}
