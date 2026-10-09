"""Orientation-faithful ordinary AC search, with fixed-cap feasibility labels.

This module is not a general AC decision procedure.  An exhausted *finite
resource-capped* queue is complete for those caps; an online stop is not.
The orientation key is a bijective encoding of literal states, not a quotient
compression.  Historical peak is retained, with one fixed cap per invocation.
"""
from __future__ import annotations

from dataclasses import asdict
import heapq
import itertools

import theory264_ac_receiver as ac
import theory268_ac_transport as transport


def oriented_key(state):
    """Fixed points have orientation zero; no free-action hypothesis."""
    return transport.representative(state), transport.fibre(state)


def decode_key(key):
    if type(key) is not tuple or len(key) != 2:
        raise ac.GuardError('representative/orientation pair required')
    rep, orientation = key
    if (type(orientation) is not int or orientation not in (0, 1)
            or rep != transport.representative(rep)):
        raise ac.GuardError('canonical representative and literal orientation required')
    if orientation and rep == rep[::-1]:
        raise ac.GuardError('fixed point must use normalized orientation zero')
    return rep[::-1] if orientation else rep


def dominates(left, right):
    """Atom/work dominance ONLY after equal literal-key and fixed-peak gates."""
    return left[0] <= right[0] and left[1] <= right[1]


def search(source, *, target=ac.TARGET, heat=None, policy='oriented',
           budget=384, limits=ac.Limits(3, 5, 20)):
    """Every attempted native move, including loops/rejections, costs one call.

    budget=None explicitly disables the online quota, but never the finite
    native resource caps.  No goal-orbit alignment shortcut is installed.
    policy='literal' is the same algorithm with an unencoded literal key.
    """
    if policy not in ('oriented', 'literal'):
        raise ac.GuardError('unknown key policy')
    if budget is not None and (type(budget) is not int or budget < 0):
        raise ac.GuardError('nonnegative literal online budget or None required')
    ac.replay(source, (), limits=limits)
    ac.validate_state(target, ac.ORDINARY)
    heat = {} if heat is None else heat
    if any(type(value) is not int for value in heat.values()):
        raise ac.GuardError('exact integer guide required')
    key = oriented_key if policy == 'oriented' else lambda state: state
    def priority(state):
        return (-heat.get(transport.representative(state), 0), sum(map(len, state)))
    serial = itertools.count()
    initial = sum(map(len, source))
    queue = [(priority(source), next(serial), source, (), initial, initial)]
    best = {key(source): {(0, initial)}}
    calls = expanded = rejected = dominated = stale = 0
    popped, arcs, pruning = [], [], []
    found = None
    reason = 'finite native resource-capped queue exhausted'
    while queue:
        _, _, state, path, work, peak = heapq.heappop(queue)
        label = (len(path), work)
        if label not in best[key(state)]:
            stale += 1
            continue
        popped.append({'state': state, 'path': path, 'atoms': len(path),
                       'work': work, 'peak': peak, 'orientation': transport.fibre(state)})
        if state == target:
            found = path
            break
        if len(path) == limits.max_path_length:
            continue
        if budget is not None and calls >= budget:
            reason = 'online native quota; unexpanded live label remains'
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
            newpath = path + (move,)
            newlabel = (len(newpath), nw)
            arcs.append((state, nxt, move, newlabel, np))
            old = best.get(key(nxt), set())
            witnesses = sorted(cost for cost in old if dominates(cost, newlabel))
            if witnesses:
                dominated += 1
                pruning.append({'state': nxt, 'discarded_atoms_work': newlabel,
                                'retained_atoms_work': witnesses[0],
                                'discarded_peak': np, 'fixed_peak_cap': limits.max_total_relator_length})
                continue
            best[key(nxt)] = {cost for cost in old if not dominates(newlabel, cost)} | {newlabel}
            heapq.heappush(queue, (priority(nxt), next(serial), nxt, newpath, nw, np))
        if reason.startswith('online native quota; partial'):
            break
    cert = ac.replay(source, found, target=target, limits=limits) if found is not None else None
    exhausted = cert is None and reason == 'finite native resource-capped queue exhausted'
    return {'policy': policy, 'status': 'found' if cert else ('capped_infeasible' if exhausted else 'budget_stop'),
            'certificate': asdict(cert) if cert else None, 'reason': None if cert else reason,
            'limits': asdict(limits), 'online_native_budget': budget,
            'online_budget_disabled': budget is None, 'online_native_calls': calls,
            'expanded': expanded, 'rejected_cost_endpoints': rejected,
            'dominated_or_duplicate_labels': dominated, 'stale_queue_entries': stale,
            'seen_keys': len(best), 'queue_remaining': len(queue),
            'popped': popped, 'accepted_arcs': arcs, 'pruning_witnesses': pruning,
            'fixed_peak_cap': True, 'exact_ordered_goal_only': True,
            'search_preprocessing_native_calls': 0,
            'final_local_replay_native_calls_outside_online_quota': len(found) if found is not None else 0,
            'automatic_promotions': 0,
            'reopening': [] if cert else ['change finite atom/peak/work caps',
                'change receiver or target'] + ([] if exhausted else ['increase online quota or change ordering'])}


def literal_oracle(source, *, target=ac.TARGET, limits=ac.Limits(3, 5, 20)):
    """Independent scheduling reference: exact-depth layers, minimum work/state.

    Uses the shared native kernel but neither orbit keys nor cross-depth
    dominance.  It explores every retained layer through the fixed atom cap,
    even after finding a target.  All calls are charged explicitly.
    """
    ac.replay(source, (), limits=limits)
    ac.validate_state(target, ac.ORDINARY)
    initial = sum(map(len, source))
    layer = {source: (initial, ())}
    calls = rejected = 0
    hits, layer_sizes, layer_digests = [], [], []
    for depth in range(limits.max_path_length + 1):
        layer_sizes.append(len(layer))
        layer_digests.append(ac.digest(sorted((s, w, p) for s, (w, p) in layer.items())))
        if target in layer:
            work, path = layer[target]
            hits.append({'atoms': depth, 'work': work, 'moves': path})
        if depth == limits.max_path_length:
            break
        nxt_layer = {}
        for state, (work, path) in sorted(layer.items()):
            for move in range(14):
                calls += 1
                nxt = ac.apply(state, move)
                total = sum(map(len, nxt))
                nw = work + total
                if total > limits.max_total_relator_length or nw > limits.max_work:
                    rejected += 1
                    continue
                if nxt not in nxt_layer or nw < nxt_layer[nxt][0]:
                    nxt_layer[nxt] = (nw, path + (move,))
        layer = nxt_layer
    cert = ac.replay(source, hits[0]['moves'], target=target, limits=limits) if hits else None
    return {'status': 'found' if cert else 'capped_infeasible',
            'certificate': asdict(cert) if cert else None,
            'native_calls': calls, 'cost_rejections': rejected, 'target_labels': hits,
            'layer_sizes': layer_sizes, 'layer_digests': layer_digests,
            'online_budget_disabled': True,
            'final_local_replay_native_calls': len(cert.moves) if cert else 0,
            'authority': 'finite exact-depth dynamic check, shared native kernel; not a general AC decision'}
