"""Paid signed path transport and a literal-native macro scheduling experiment.

The eight target-fixed signed transformations are not native graph symmetries.
Only the inherited C2 action is allowed to merge search states.
"""
from __future__ import annotations

from dataclasses import asdict
import heapq
import itertools

import theory264_ac_receiver as ac
import theory270_ac as c2
from theory271_ac import signed_action

IDENTITY = ((0, 1), (1, 1))
GROUP = tuple((p, s) for p in ((0, 1), (1, 0))
              for s in itertools.product((1, -1), repeat=2))
LEFT_MACROS = ((0, 3, 0), (0, 2, 0), (1, 5, 1), (1, 4, 1))
ARMS = ('literal', 'C2', 'C2-paid-left')


def action(state, element):
    if element not in GROUP or any(type(a) is not int for part in element for a in part):
        raise ac.GuardError('literal signed action required')
    return signed_action(state, *element)


def compose(g, h):
    """Element for action(g, action(h, state)); g is applied last."""
    action(ac.TARGET, g)
    action(ac.TARGET, h)
    p, e = g
    q, d = h
    return tuple(q[p[i]] for i in range(2)), tuple(e[i] * d[p[i]] for i in range(2))


def transport_move(element, move_id):
    action(ac.TARGET, element)
    p, e = element
    m = ac.decode(move_id, ac.ORDINARY)
    i = p.index(m.i)
    table = ac.move_table(ac.ORDINARY)
    if m.kind == 'invert':
        return (i,)
    if m.kind == 'conjugate':
        k = p.index(abs(m.letter) - 1)
        letter = (1 if m.letter > 0 else -1) * e[k] * (k + 1)
        return (table.index(ac.Move('conjugate', i, letter=letter)),)
    j = p.index(m.j)
    middle = table.index(ac.Move('multiply', i, j, m.sign * e[j]))
    return (middle,) if e[i] == 1 else (i, middle, i)


def transport_path(element, path):
    return tuple(atom for m in path for atom in transport_move(element, m))


def cancel_inversion_backtracks(path):
    """Endpoint equivalence only: each erased ii costs two native atoms."""
    stack = []
    for atom in path:
        if atom in (0, 1) and stack and stack[-1] == atom:
            stack.pop()
        else:
            stack.append(atom)
    return tuple(stack)


def transport_certificate(source, path, element):
    """Return both full histories and the exact additive transport defect."""
    original = [source]
    bad = []
    for index, move in enumerate(path):
        original.append(ac.apply(original[-1], move))
        if len(transport_move(element, move)) == 3:
            bad.append(index)
    moved = transport_path(element, path)
    transported = [action(source, element)]
    for atom in moved:
        transported.append(ac.apply(transported[-1], atom))
    lengths = [sum(map(len, s)) for s in original]
    new_lengths = [sum(map(len, s)) for s in transported]
    defect = sum(lengths[i] + lengths[i + 1] for i in bad)
    assert transported[-1] == action(original[-1], element)
    assert len(moved) == len(path) + 2 * len(bad)
    assert max(new_lengths) == max(lengths)
    assert sum(new_lengths) == sum(lengths) + defect
    return {'source': source, 'original_path': tuple(path), 'element': element,
            'original_states': original, 'transported_states': transported,
            'transported_path': moved, 'bad_edge_indices': bad,
            'original_cost': (len(path), max(lengths), sum(lengths)),
            'transported_cost': (len(moved), max(new_lengths), sum(new_lengths)),
            'atom_defect': 2 * len(bad), 'work_defect': defect,
            'native_validation_calls': len(path) + len(moved)}


def search(source, *, arm='literal', budget=2048, limits=ac.Limits(5, 10, 42), target=ac.TARGET):
    """Fixed-cap exact search with optional paid macro proposals.

    Macro intermediate calls, failed partial macros and final replays are
    counted. Exhaustive completeness is inherited from retaining every native
    singleton proposal, not from treating signed orbits as native states.
    """
    if arm not in ARMS:
        raise ac.GuardError('unknown arm')
    if budget is not None and (type(budget) is not int or budget < 0):
        raise ac.GuardError('literal nonnegative budget or None required')
    ac.replay(source, (), limits=limits)
    ac.validate_state(target, ac.ORDINARY)
    if arm != 'literal' and c2.rho(target) != target:
        raise ac.GuardError('C2 requires exact target fixedness')
    proposals = (LEFT_MACROS if arm == 'C2-paid-left' else ()) + tuple((m,) for m in range(14))
    canonicalizations = 0
    def key(state):
        nonlocal canonicalizations
        if arm == 'literal':
            return state
        canonicalizations += 1
        return c2.orbit_key(state)
    initial = sum(map(len, source))
    serial = itertools.count()
    queue = [(initial, next(serial), source, (), initial, initial)]
    best = {key(source): {(0, initial)}}
    calls = rejected = skips = duplicate = expanded = macro_started = macro_completed = 0
    exhausted, found = True, None
    events = []
    while queue:
        _, _, state, path, work, peak = heapq.heappop(queue)
        if (len(path), work) not in best[key(state)]:
            continue
        if state == target:
            found = path
            break
        if len(path) == limits.max_path_length:
            continue
        expanded += 1
        for proposal in proposals:
            if len(path) + len(proposal) > limits.max_path_length:
                skips += 1
                continue
            if budget is not None and calls >= budget:
                exhausted = False
                break
            macro_started += len(proposal) > 1
            nxt, nw, np = state, work, peak
            completed = True
            for atom in proposal:
                if budget is not None and calls >= budget:
                    exhausted = completed = False
                    break
                calls += 1
                nxt = ac.apply(nxt, atom)
                length = sum(map(len, nxt))
                nw, np = nw + length, max(np, length)
                if nw > limits.max_work or np > limits.max_total_relator_length:
                    rejected += 1
                    completed = False
                    break
            if not exhausted:
                break
            if not completed:
                continue
            macro_completed += len(proposal) > 1
            newpath = path + proposal
            cost = (len(newpath), nw)
            k = key(nxt)
            old = best.get(k, set())
            dominated = any(c2.dominates(c, cost) for c in old)
            events.append((state, proposal, nxt, cost, np, dominated))
            if dominated:
                duplicate += 1
                continue
            best[k] = {c for c in old if not c2.dominates(cost, c)} | {cost}
            heapq.heappush(queue, (sum(map(len, nxt)), next(serial), nxt, newpath, nw, np))
        if not exhausted:
            break
    cert = ac.replay(source, found, target=target, limits=limits) if found is not None else None
    return {'arm': arm, 'status': 'found' if cert else ('capped_infeasible' if exhausted else 'budget_stop'),
            'certificate': asdict(cert) if cert else None, 'limits': asdict(limits),
            'online_budget': budget, 'native_calls': calls,
            'final_replay_native_calls': len(found) if found is not None else 0,
            'canonicalizations': canonicalizations, 'expanded': expanded,
            'cost_rejections': rejected, 'atom_cap_proposal_skips': skips,
            'dominated': duplicate, 'retained_keys': len(best),
            'retained_labels': sum(map(len, best.values())),
            'macros_started': macro_started, 'macros_completed': macro_completed,
            'event_digest': ac.digest(events), 'event_count': len(events),
            'signed_orbit_merging': False, 'preprocessing_native_calls': 0,
            'automatic_promotions': 0,
            'reopening': [] if cert else ['atom/peak/work caps', 'receiver/exact target'] +
                         ([] if exhausted else ['online quota or proposal order'])}
