"""Exact finite native move graph and fixed-rank path coherence pilots."""
from __future__ import annotations

from fractions import Fraction
import itertools

import theory264_ac_receiver as ac
from theory267_ac_masks import independent


def reduced_words(max_length, rank=2):
    yield ()
    alphabet = tuple(a for g in range(1, rank + 1) for a in (g, -g))
    for n in range(1, max_length + 1):
        for word in itertools.product(alphabet, repeat=n):
            if all(a != -b for a, b in zip(word, word[1:])):
                yield word


def states_at_cap(cap=3):
    words = list(reduced_words(cap))
    return tuple((r, s) for r in words for s in words if len(r) + len(s) <= cap)


def full_trace(source, path, spec=ac.ORDINARY):
    trace = [source]
    for move in path:
        trace.append(ac.apply(trace[-1], move, spec))
    return trace


def coherence(cap=3):
    pairs = [(a, b) for a in range(14) for b in range(14) if independent(a, b)]
    count = 0
    for state in states_at_cap(cap):
        for a, b in pairs:
            assert full_trace(state, (a, b))[-1] == full_trace(state, (b, a))[-1]
            count += 1
    table = ac.move_table(ac.ORDINARY)
    plus = table.index(ac.Move("multiply", 0, 1, 1))
    minus = table.index(ac.Move("multiply", 0, 1, -1))
    inv = table.index(ac.Move("invert", 1))
    source = ac.TARGET
    bad_left = full_trace(source, (plus, inv))
    bad_right = full_trace(source, (inv, plus))
    repair = full_trace(source, (inv, minus))
    assert bad_left[-1] != bad_right[-1]
    assert bad_left[-1] == repair[-1]
    # A rank-three independent square shares a READ row, never a write row.
    stable = ac.move_table(ac.STABLE)
    a = stable.index(ac.Move("multiply", 0, 2, 1))
    b = stable.index(ac.Move("multiply", 1, 2, -1))
    s3 = ((1, 3), (2, -3), (3, 1))
    assert independent(a, b, ac.STABLE)
    shared_left, shared_right = full_trace(s3, (a, b), ac.STABLE), full_trace(s3, (b, a), ac.STABLE)
    assert shared_left[-1] == shared_right[-1]
    cost_source = ((1, 2), (2,))
    unary_a, unary_b = table.index(ac.Move("invert", 0)), table.index(ac.Move("conjugate", 1, letter=1))
    cost_left = ac.replay(cost_source, (unary_a, unary_b))
    cost_right = ac.replay(cost_source, (unary_b, unary_a))
    assert cost_left.target == cost_right.target and cost_left.work != cost_right.work
    return {"schema": "fixed-row-independent-and-critical-squares-v1",
            "finite_rank_two_checks": count, "states": len(states_at_cap(cap)),
            "ordered_independent_move_pairs": pairs,
            "independence_guard": "W(a) intersect R(b) = W(b) intersect R(a) = empty; fixed rank only",
            "shared_read_square": {"source": s3, "left_moves": [a, b], "right_moves": [b, a],
                                   "left_trace": shared_left, "right_trace": shared_right},
            "same_endpoint_unequal_work_square": {
                "source": cost_source, "left_moves": [unary_a, unary_b], "right_moves": [unary_b, unary_a],
                "left_trace": full_trace(cost_source, (unary_a, unary_b)),
                "right_trace": full_trace(cost_source, (unary_b, unary_a)),
                "left_work": cost_left.work, "right_work": cost_right.work,
                "warning": "path 2-cell is endpoint equality, not permission to erase native cost labels"},
            "critical_overlap": {"source": source, "left_moves": [plus, inv], "right_moves": [inv, plus],
                                 "left_trace": bad_left, "right_trace": bad_right,
                                 "commutes": False, "repaired_right_moves": [inv, minus], "repaired_trace": repair},
            "authority": "written frame/signed-overlap equations and exact native endpoint checks; not global confluence or a complete coherence presentation"}


def graph_pilot(cap=3):
    vertices = states_at_cap(cap)
    index = {state: i for i, state in enumerate(vertices)}
    arcs, edges = [], set()
    for i, state in enumerate(vertices):
        for move in range(14):
            target = ac.apply(state, move, ac.ORDINARY)
            if target in index:
                j = index[target]
                arcs.append((i, j, move))
                if i != j:
                    edges.add(tuple(sorted((i, j))))
    edges = sorted(edges)
    adjacency = [set() for _ in vertices]
    witnesses = {}
    for i, j, move in arcs:
        if i != j:
            witnesses.setdefault((i, j), move)
    for i, j in edges:
        assert (i, j) in witnesses and (j, i) in witnesses
        adjacency[i].add(j)
        adjacency[j].add(i)
    seen, components, forests = set(), [], []
    for root in range(len(vertices)):
        if root in seen:
            continue
        stack, comp, tree = [root], [], []
        seen.add(root)
        while stack:
            i = stack.pop()
            comp.append(i)
            for j in sorted(adjacency[i]):
                if j not in seen:
                    seen.add(j)
                    tree.append((i, j, witnesses[i, j]))
                    stack.append(j)
        components.append(sorted(comp))
        forests.append(tree)
    def laplace(f):
        return [len(adjacency[i]) * f[i] - sum(f[j] for j in adjacency[i]) for i in range(len(vertices))]
    for comp in components:
        indicator = [int(i in comp) for i in range(len(vertices))]
        assert not any(laplace(indicator))
    orbit_of, orbits = {}, []
    swap = [index[(state[1], state[0])] for state in vertices]
    assert all(tuple(sorted((swap[i], swap[j]))) in edges for i, j in edges)
    for i in range(len(vertices)):
        if i not in orbit_of:
            orbit = sorted({i, swap[i]})
            for j in orbit:
                orbit_of[j] = len(orbits)
            orbits.append(orbit)
    # Q is defined by L P = P Q; it is generally not symmetric in counting measure.
    q = []
    for k, orbit in enumerate(orbits):
        rows = []
        for i in orbit:
            row = [0] * len(orbits)
            row[k] = len(adjacency[i])
            for j in adjacency[i]:
                row[orbit_of[j]] -= 1
            rows.append(row)
        assert all(row == rows[0] for row in rows)
        q.append(rows[0])
    d = [len(o) for o in orbits]
    assert all(d[i] * q[i][j] == d[j] * q[j][i]
               for i in range(len(orbits)) for j in range(len(orbits)))
    z = [i % 7 - 3 for i in range(len(orbits))]
    f = [z[orbit_of[i]] for i in range(len(vertices))]
    lf = laplace(f)
    numerator = sum(f[i] * lf[i] for i in range(len(vertices)))
    energy = sum((f[i] - f[j]) ** 2 for i, j in edges)
    folded = sum(d[i] * z[i] * sum(q[i][j] * z[j] for j in range(len(orbits))) for i in range(len(orbits)))
    denominator = sum(a * a for a in f)
    assert numerator == energy == folded
    assert denominator == sum(d[i] * z[i] ** 2 for i in range(len(orbits)))
    degrees = [len(a) for a in adjacency]
    return {"schema": "native-induced-simple-graph-exact-fold-v1", "receiver": ac.ORDINARY,
            "total_length_cap": cap, "vertices": vertices, "native_arcs_including_loops": arcs,
            "edges": edges, "components": components, "spanning_forest_native_witnesses": forests,
            "laplacian": {"coefficient_field": "Q (also R)", "definition": "L=D-A=B B^T; edges oriented lower vertex index to higher",
                          "vertices": len(vertices), "edges": len(edges), "kernel_dimension": len(components),
                          "rank": len(vertices) - len(components), "kernel_basis": "one component indicator per listed component",
                          "trace": sum(degrees), "trace_square": sum(v * v for v in degrees) + 2 * len(edges),
                          "kernel_check": "all indicators killed exactly; spanning forest gives rank >= |V|-components; incidence gives opposite bound"},
            "fold": {"orbits": orbits, "sizes_D": d, "Q": q, "identities": ["L P = P Q", "D Q = Q^T D", "P^T P = D"],
                     "claim": "row-swap orbit partition is equitable on this swap-invariant induced graph; quotient spectral inclusion, not native row-swap authority"},
            "rayleigh": {"quotient_vector": z, "energy": numerator, "squared_norm": denominator,
                         "quotient": str(Fraction(numerator, denominator)),
                         "identity": "(Pz)^T L(Pz)=sum_edges(f_i-f_j)^2=z^T DQz"},
            "nonclaims": ["full infinite native graph spectrum", "nonreachability across length cap", "unweighted quotient symmetry", "free row permutation", "Ricci flow", "spectral heuristic improves search"]}
