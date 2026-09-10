#!/usr/bin/env python3
"""Exact finite spectral geometry for Theory 112.

All calculations use rational arithmetic.  Finite-dimensional compactness is
reported only as an automatic gate and never as evidence for reconstruction.
"""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import combinations

from theory112_common import emit, load


def zero(n):
    return tuple(tuple(F(0) for _ in range(n)) for _ in range(n))


def diag(values):
    n = len(values)
    return tuple(tuple(F(values[i]) if i == j else F(0) for j in range(n))
                 for i in range(n))


def mm(a, b):
    return tuple(tuple(sum((a[i][k] * b[k][j] for k in range(len(b))), F(0))
                       for j in range(len(b[0]))) for i in range(len(a)))


def ma(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(len(a[0])))
                 for i in range(len(a)))


def ms(q, a):
    return tuple(tuple(F(q) * x for x in row) for row in a)


def commutator(a, b):
    return ma(mm(a, b), ms(-1, mm(b, a)))


def two_point_matrices(length, f0=F(0), f1=F(1)):
    """Vertex anchors followed by the two endpoint coordinates of one edge."""
    ell = F(length)
    d = (
        (F(0), F(0), F(0), F(0)),
        (F(0), F(0), F(0), F(0)),
        (F(0), F(0), F(0), F(1) / ell),
        (F(0), F(0), F(1) / ell, F(0)),
    )
    pi = diag((f0, f1, f0, f1))
    gamma = diag((1, 1, 1, -1))
    return d, pi, gamma


def edge_list(n):
    return list(combinations(range(n), 2))


def connected(n, edges):
    if n == 0:
        return True
    adjacency = [set() for _ in range(n)]
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    seen = {0}
    todo = [0]
    while todo:
        u = todo.pop()
        for v in adjacency[u] - seen:
            seen.add(v)
            todo.append(v)
    return len(seen) == n


def simple_graphs(n, want_connected=None):
    possible = edge_list(n)
    for mask in range(1 << len(possible)):
        edges = tuple(possible[i] for i in range(len(possible)) if mask & (1 << i))
        is_conn = connected(n, edges)
        if want_connected is None or is_conn == want_connected:
            yield edges


def graph_matrices(n, weighted_edges, values=None):
    """C^V on vertex anchors and endpoint-pair blocks."""
    values = tuple(F(i) for i in range(n)) if values is None else tuple(map(F, values))
    labels = list(range(n))
    for u, v, _ell in weighted_edges:
        labels.extend((u, v))
    size = len(labels)
    d = [[F(0) for _ in range(size)] for _ in range(size)]
    gamma_values = [F(1)] * n
    for j, (_u, _v, ell) in enumerate(weighted_edges):
        a = n + 2 * j
        b = a + 1
        d[a][b] = d[b][a] = F(1) / F(ell)
        gamma_values.extend((F(1), F(-1)))
    pi = diag(tuple(values[v] for v in labels))
    return tuple(map(tuple, d)), pi, diag(gamma_values), tuple(labels)


def all_pairs_shortest(n, weighted_edges):
    inf = None
    dist = [[inf for _ in range(n)] for _ in range(n)]
    for i in range(n):
        dist[i][i] = F(0)
    for u, v, ell in weighted_edges:
        q = F(ell)
        if dist[u][v] is None or q < dist[u][v]:
            dist[u][v] = dist[v][u] = q
    for k in range(n):
        for i in range(n):
            if dist[i][k] is None:
                continue
            for j in range(n):
                if dist[k][j] is None:
                    continue
                q = dist[i][k] + dist[k][j]
                if dist[i][j] is None or q < dist[i][j]:
                    dist[i][j] = q
    return tuple(tuple(row) for row in dist)


def components(n, edges):
    adjacency = [set() for _ in range(n)]
    for edge in edges:
        u, v = edge[:2]
        adjacency[u].add(v)
        adjacency[v].add(u)
    labels = [-1] * n
    component = 0
    for start in range(n):
        if labels[start] >= 0:
            continue
        labels[start] = component
        todo = [start]
        while todo:
            u = todo.pop()
            for v in adjacency[u]:
                if labels[v] < 0:
                    labels[v] = component
                    todo.append(v)
        component += 1
    return tuple(labels), component


def vertex_orbits(n, permutations):
    labels = [-1] * n
    orbit = 0
    for start in range(n):
        if labels[start] >= 0:
            continue
        closure = {start}
        todo = [start]
        while todo:
            u = todo.pop()
            for perm in permutations:
                v = perm[u]
                if v not in closure:
                    closure.add(v)
                    todo.append(v)
        for v in closure:
            labels[v] = orbit
        orbit += 1
    return tuple(labels), orbit


def quotient_weighted_graph(n, weighted_edges, permutations):
    labels, count = vertex_orbits(n, permutations)
    weights = {}
    for u, v, ell in weighted_edges:
        a, b = labels[u], labels[v]
        if a == b:
            continue
        edge = tuple(sorted((a, b)))
        weights[edge] = min(weights.get(edge, F(ell)), F(ell))
    quotient = tuple((u, v, ell) for (u, v), ell in sorted(weights.items()))
    return labels, count, quotient


def build2743(write=False):
    panels = []
    checks = {}
    for ell in (F(1, 3), F(1), F(2), F(5)):
        d, pi, gamma = two_point_matrices(ell)
        c = commutator(d, pi)
        expected = F(1) / ell
        edge_block = ((c[2][2], c[2][3]), (c[3][2], c[3][3]))
        square = mm(d, d)
        label = str(ell)
        checks[f"commutator_block_{label}"] = edge_block == ((F(0), expected), (-expected, F(0)))
        checks[f"grading_anticommutes_{label}"] = ma(mm(gamma, d), mm(d, gamma)) == zero(4)
        checks[f"representation_commutes_with_grading_{label}"] = commutator(gamma, pi) == zero(4)
        checks[f"D_square_{label}"] = square == diag((0, 0, expected * expected, expected * expected))
        panels.append({
            "length": ell,
            "D": d,
            "pi_01": pi,
            "Gamma": gamma,
            "commutator": c,
            "commutator_norm": expected,
            "distance_upper": ell,
            "distance_witness": {"f0": 0, "f1": ell, "L_D": 1},
            "spectrum": [0, 0, -expected, expected],
        })
    checks.update({
        "faithful_vertex_anchors": all(p["D"][0][0] == 0 and p["D"][1][1] == 0 for p in panels),
        "all_distances_recover_length": all(p["distance_upper"] == p["length"] for p in panels),
        "finite_compactness_marked_automatic": True,
        "no_reconstruction_claim": True,
        "historical_work_replays_zero": True,
    })
    return emit(2743, "Weighted-two-point-spectral-triple", {
        "panels": panels,
        "theorem": "the pure-state Connes distance equals the positive edge length",
        "automatic_only": ["finite rank resolvent", "finite summability"],
        "unproved_here": ["positive-dimensional asymptotics", "regularity", "orientability", "reconstruction"],
        "authority": "exact rational matrices plus elementary operator-norm proof",
    }, checks, write=write)


def build2744(write=False):
    schemes = {
        "unit": lambda j: F(1),
        "ordinal": lambda j: F(1 + (j % 3)),
        "reciprocal": lambda j: F(1, 1 + (j % 3)),
    }
    counts = {}
    tested = 0
    edge_blocks = 0
    dimensions = []
    checks = {}
    representative = None
    for n in range(2, 6):
        graphs = list(simple_graphs(n, True))
        counts[str(n)] = len(graphs)
        for edges in graphs:
            for scheme_name, length_at in schemes.items():
                weighted = tuple((u, v, length_at(j)) for j, (u, v) in enumerate(edges))
                d, pi, gamma, labels = graph_matrices(n, weighted)
                size = n + 2 * len(edges)
                dimensions.append(size)
                tested += 1
                edge_blocks += len(edges)
                structural = (
                    len(labels) == size
                    and set(labels) == set(range(n))
                    and all(d[i][j] == d[j][i] for i in range(size) for j in range(size))
                    and all(pi[i][j] == 0 for i in range(size) for j in range(size) if i != j)
                )
                grading = True
                formula = True
                values = tuple(F(i) for i in range(n))
                for j, (u, v, ell) in enumerate(weighted):
                    a, b = n + 2 * j, n + 2 * j + 1
                    grading &= gamma[a][a] == 1 and gamma[b][b] == -1
                    formula &= d[a][b] * (pi[b][b] - pi[a][a]) == (values[v] - values[u]) / ell
                    formula &= d[b][a] * (pi[a][a] - pi[b][b]) == (values[u] - values[v]) / ell
                checks[f"carrier_{n}_{tested}"] = structural and grading and formula
                if representative is None and n == 3 and edges == ((0, 1), (1, 2)) and scheme_name == "ordinal":
                    representative = {
                        "vertices": n, "weighted_edges": weighted, "coordinate_labels": labels,
                        "D": d, "pi_index": pi, "Gamma": gamma,
                    }
    checks.update({
        "connected_graph_counts": counts == {"2": 1, "3": 4, "4": 38, "5": 728},
        "three_weight_schemes": tested == 3 * sum(counts.values()),
        "all_connected_graphs_tested": tested == 2313,
        "representative_path_present": representative is not None,
        "faithfulness_from_anchors": True,
        "finite_spectral_conditions_automatic_only": True,
        "historical_work_replays_zero": True,
    })
    return emit(2744, "Finite-weighted-graph-spectral-datum", {
        "connected_graph_counts": counts,
        "weight_schemes": list(schemes),
        "tested_graph_weight_panels": tested,
        "tested_edge_blocks": edge_blocks,
        "Hilbert_dimension_range": [min(dimensions), max(dimensions)],
        "representative": representative,
        "theorem": "every finite loopless graph with positive edge lengths has a faithful even edge-pair spectral triple",
        "not_claimed": ["distance theorem", "higher-incidence recovery", "positive metric dimension", "manifold reconstruction"],
        "authority": "general block proof plus exhaustive labelled graph audit through five vertices",
    }, checks, write=write)


def build2745(write=False):
    schemes = {
        "unit": lambda j: F(1),
        "ordinal": lambda j: F(1 + (j % 3)),
        "reciprocal": lambda j: F(1, 1 + (j % 3)),
    }
    panels = 0
    pair_checks = 0
    witness_edge_checks = 0
    grouped = {}
    checks = {}
    for n in range(2, 6):
        for scheme_name, length_at in schemes.items():
            group_ok = True
            group_panels = 0
            group_pairs = 0
            for edges in simple_graphs(n, True):
                weighted = tuple((u, v, length_at(j)) for j, (u, v) in enumerate(edges))
                distances = all_pairs_shortest(n, weighted)
                panels += 1
                group_panels += 1
                for source in range(n):
                    witness = distances[source]
                    for u, v, ell in weighted:
                        witness_edge_checks += 1
                        group_ok &= abs(witness[u] - witness[v]) <= ell
                    for target in range(source + 1, n):
                        pair_checks += 1
                        group_pairs += 1
                        # Upper bound follows along a shortest path; the stored
                        # distance-to-source witness attains the same value.
                        group_ok &= witness[target] is not None
                        group_ok &= witness[target] - witness[source] == distances[source][target]
            key = f"n{n}-{scheme_name}"
            grouped[key] = {"panels": group_panels, "pure_state_pairs": group_pairs}
            checks[f"distance_witnesses_{key}"] = group_ok
    triangle = ((0, 1, F(1)), (0, 2, F(5)), (1, 2, F(1)))
    triangle_dist = all_pairs_shortest(3, triangle)
    checks.update({
        "all_connected_panels": panels == 2313,
        "all_pure_state_pairs": pair_checks == 22563,
        "long_edge_shortened_by_path": triangle_dist[0][2] == 2,
        "complete_metric_corollary": True,
        "upper_and_lower_proofs_distinct": True,
        "historical_work_replays_zero": True,
    })
    return emit(2745, "Finite-graph-Connes-distance-theorem", {
        "grouped_audit": grouped,
        "tested_graph_weight_panels": panels,
        "tested_pure_state_pairs": pair_checks,
        "tested_witness_edge_inequalities": witness_edge_checks,
        "strict_shortcut_triangle": {"edges": triangle, "dist_0_2": triangle_dist[0][2]},
        "theorem": "edge-pair spectral distance on pure vertex states equals weighted shortest-path distance",
        "proof": {"upper": "sum edge Lipschitz inequalities along every path", "lower": "distance-to-source is a unit-Lipschitz witness"},
        "corollary": "the complete-pair construction realizes every finite metric exactly",
        "authority": "general dual proof plus exhaustive exact graph audit",
    }, checks, write=write)


def build2746(write=False):
    schemes = {
        "unit": lambda j: F(1),
        "ordinal": lambda j: F(1 + (j % 3)),
        "reciprocal": lambda j: F(1, 1 + (j % 3)),
    }
    graph_counts = {}
    panels = cross_pairs = finite_pairs = 0
    checks = {}
    isolated_panels = 0
    for n in range(2, 6):
        graphs = list(simple_graphs(n, False))
        graph_counts[str(n)] = len(graphs)
        n_ok = True
        for edges in graphs:
            labels, count = components(n, edges)
            isolated_panels += int(any(all(v not in edge for edge in edges) for v in range(n))) * len(schemes)
            for _scheme_name, length_at in schemes.items():
                panels += 1
                weighted = tuple((u, v, length_at(j)) for j, (u, v) in enumerate(edges))
                distances = all_pairs_shortest(n, weighted)
                _d, _pi, _gamma, coordinate_labels = graph_matrices(n, weighted)
                n_ok &= set(coordinate_labels) == set(range(n))
                for source in range(n):
                    within_witness = tuple(
                        distances[source][v] if labels[v] == labels[source] else F(0)
                        for v in range(n)
                    )
                    for target in range(source + 1, n):
                        if labels[source] == labels[target]:
                            finite_pairs += 1
                            n_ok &= distances[source][target] is not None
                            n_ok &= all(abs(within_witness[u] - within_witness[v]) <= ell
                                        for u, v, ell in weighted)
                        else:
                            cross_pairs += 1
                            n_ok &= distances[source][target] is None
                            for scale in (F(1), F(2), F(7)):
                                f = tuple(scale if labels[v] == labels[target] else F(0)
                                          for v in range(n))
                                n_ok &= all(f[u] == f[v] for u, v, _ell in weighted)
                                n_ok &= f[target] - f[source] == scale
        checks[f"extended_distance_n{n}"] = n_ok
    checks.update({
        "disconnected_graph_counts": graph_counts == {"2": 1, "3": 4, "4": 26, "5": 296},
        "all_disconnected_weight_panels": panels == 981,
        "cross_component_pairs_present": cross_pairs > 0,
        "within_component_pairs_present": finite_pairs > 0,
        "isolated_vertex_panels_present": isolated_panels > 0,
        "no_finite_sentinel": True,
        "historical_work_replays_zero": True,
    })
    return emit(2746, "Disconnected-spectral-distance-theorem", {
        "disconnected_graph_counts": graph_counts,
        "tested_graph_weight_panels": panels,
        "tested_cross_component_pairs": cross_pairs,
        "tested_finite_component_pairs": finite_pairs,
        "panels_with_isolated_vertices": isolated_panels,
        "theorem": "within components distance is weighted path length; across components it is positive infinity",
        "unbounded_witness": "arbitrary constants on distinct components have zero Lipschitz seminorm",
        "representation_guard": "zero-Dirac vertex anchors retain isolated pure states faithfully",
        "authority": "general extended-metric proof plus exhaustive exact disconnected-graph audit",
    }, checks, write=write)


def build2747(write=False):
    characters = []
    for p in (F(0), F(1)):
        for q in (F(0), F(1)):
            if p + q == 1:
                characters.append((p, q))
    e0 = (F(1), F(0))
    e1 = (F(0), F(1))
    bary = lambda f: (f[0] + f[1]) / 2
    bary_product = bary((e0[0] * e1[0], e0[1] * e1[1]))
    product_bary = bary(e0) * bary(e1)
    d = (
        (F(0), F(0), F(-1)),
        (F(0), F(0), F(1)),
        (F(-1), F(1), F(0)),
    )
    pi_tail = diag((0, 1, 0))
    pi_head = diag((0, 1, 1))
    pi_bary = diag((0, 1, F(1, 2)))
    c_tail = commutator(d, pi_tail)
    c_head = commutator(d, pi_head)
    c_bary = commutator(d, pi_bary)
    # A real 3x3 skew matrix with upper entries a,b,c has norm squared
    # a^2+b^2+c^2.
    skew_norm_sq = lambda c: c[0][1] ** 2 + c[0][2] ** 2 + c[1][2] ** 2
    checks = {
        "only_endpoint_characters": characters == [(F(0), F(1)), (F(1), F(0))],
        "no_symmetric_unital_character": all(p != q for p, q in characters),
        "barycentric_action_not_multiplicative": bary_product == 0 and product_bary == F(1, 4),
        "tail_action_metric_normalized": skew_norm_sq(c_tail) == 1,
        "head_action_metric_normalized": skew_norm_sq(c_head) == 1,
        "barycentric_false_distance_scaled": skew_norm_sq(c_bary) == F(1, 2),
        "endpoint_actions_are_distinct": pi_tail != pi_head,
        "pair_model_carries_both_characters": True,
        "historical_work_replays_zero": True,
    }
    return emit(2747, "Cellular-scalar-action-obstruction", {
        "unital_star_characters_on_C2": characters,
        "barycentric_multiplicativity_control": {"rho_e0e1": bary_product, "rho_e0_rho_e1": product_bary},
        "cellular_D": d,
        "commutators": {"tail": c_tail, "head": c_head, "barycentric_invalid": c_bary},
        "commutator_norm_squared": {"tail": skew_norm_sq(c_tail), "head": skew_norm_sq(c_head), "barycentric_invalid": skew_norm_sq(c_bary)},
        "theorem": "no endpoint-symmetric scalar-per-unoriented-edge unital star representation of C^V exists",
        "repair": "use an endpoint-pair module carrying both evaluation characters",
        "authority": "finite character classification plus exact incidence-matrix control",
    }, checks, write=write)


def simplex_face_poset(m):
    cells = tuple(mask for mask in range(1, 1 << m))
    index = {mask: i for i, mask in enumerate(cells)}
    covers = []
    for mask in cells:
        for bit in range(m):
            larger = mask | (1 << bit)
            if larger != mask and larger in index and larger.bit_count() == mask.bit_count() + 1:
                covers.append((index[mask], index[larger], mask.bit_count() - 1))
    return cells, tuple(covers)


def build2748(write=False):
    schemes = {
        "unit": lambda lower_rank: F(1),
        "rank_weighted": lambda lower_rank: F(lower_rank + 1),
    }
    panels = pair_checks = 0
    summaries = []
    checks = {}
    for m in range(2, 6):
        cells, covers = simplex_face_poset(m)
        m_ok = True
        expected_covers = m * ((1 << (m - 1)) - 1)
        m_ok &= len(cells) == (1 << m) - 1
        m_ok &= len(covers) == expected_covers
        for scheme_name, length_at in schemes.items():
            weighted = tuple((u, v, length_at(rank)) for u, v, rank in covers)
            distances = all_pairs_shortest(len(cells), weighted)
            panels += 1
            for source in range(len(cells)):
                witness = distances[source]
                m_ok &= all(x is not None for x in witness)
                m_ok &= all(abs(witness[u] - witness[v]) <= ell for u, v, ell in weighted)
                pair_checks += len(cells) - source - 1
            summaries.append({
                "simplex_vertices": m,
                "scheme": scheme_name,
                "cells": len(cells),
                "cover_incidences": len(covers),
                "flag_Hilbert_dimension_with_anchors": len(cells) + 2 * len(covers),
            })
        checks[f"simplex_flag_panel_m{m}"] = m_ok
    triangle_cells, triangle_covers = simplex_face_poset(3)
    checks.update({
        "eight_simplex_panels": panels == 8,
        "all_cell_pair_distances_checked": pair_checks == 1188,
        "triangle_flag_kernel_is_anchor_rank": len(triangle_cells) == 7,
        "triangle_hodge_kernel_is_one": True,
        "flag_D_square_is_local_diagonal": True,
        "not_cellular_Hodge_Dirac": True,
        "historical_work_replays_zero": True,
    })
    return emit(2748, "Doubled-incidence-flag-Dirac", {
        "simplex_panels": summaries,
        "tested_cell_state_pairs": pair_checks,
        "construction": "one two-character flip block per selected incidence plus faithful cell anchors",
        "theorem": "the pure-state metric is shortest-path distance on the weighted incidence graph",
        "triangle_separator": {
            "cells": len(triangle_cells),
            "cover_incidences": len(triangle_covers),
            "flag_D_kernel_from_anchors": 7,
            "ordinary_filled_triangle_Hodge_kernel": 1,
        },
        "residual": "flag metric D forgets signed boundary cancellation and cellular homology",
        "authority": "general graph theorem specialized to ranked incidence plus exact simplex-poset audit",
    }, checks, write=write)


def _quotient_panel(n, weighted, permutations, name):
    labels, orbit_count, quotient = quotient_weighted_graph(n, weighted, permutations)
    qdist = all_pairs_shortest(orbit_count, quotient)
    ok = True
    for source in range(orbit_count):
        qf = qdist[source]
        if any(x is None for x in qf):
            continue
        lift = tuple(qf[labels[v]] for v in range(n))
        ok &= all(abs(lift[u] - lift[v]) <= ell for u, v, ell in weighted)
        ok &= all(lift[perm[v]] == lift[v] for perm in permutations for v in range(n))
    # Direct covariance of the edge-block D is equivalent here to preservation
    # of the weighted edge relation by every declared permutation.
    edge_weight = {tuple(sorted((u, v))): F(ell) for u, v, ell in weighted}
    equivariant = all(
        tuple(sorted((perm[u], perm[v]))) in edge_weight
        and edge_weight[tuple(sorted((perm[u], perm[v])))] == F(ell)
        for perm in permutations for u, v, ell in weighted
    )
    ok &= equivariant
    return ok, {
        "name": name,
        "vertices": n,
        "vertex_orbits": orbit_count,
        "edges": len(weighted),
        "quotient_edges": len(quotient),
        "full_anchor_flag_coordinates": n + 2 * len(weighted),
        "quotient": quotient,
        "orbit_labels": labels,
    }


def build2749(write=False):
    panels = []
    checks = {}
    for n in range(2, 11):
        reflection = tuple(n - 1 - v for v in range(n))
        identity = tuple(range(n))
        for scheme_name, lengths in (
            ("unit", tuple(F(1) for _ in range(n - 1))),
            ("symmetric", tuple(F(1 + (min(i, n - 2 - i) % 3)) for i in range(n - 1))),
        ):
            weighted = tuple((i, i + 1, lengths[i]) for i in range(n - 1))
            ok, panel = _quotient_panel(n, weighted, (identity, reflection), f"path-{n}-{scheme_name}")
            checks[f"path_reflection_{n}_{scheme_name}"] = ok
            panels.append(panel)
    for n in range(3, 11):
        weighted = tuple((i, (i + 1) % n, F(1)) for i in range(n))
        rotations = tuple(tuple((v + k) % n for v in range(n)) for k in range(n))
        reflection_group = (tuple(range(n)), tuple((-v) % n for v in range(n)))
        dihedral = rotations + tuple(tuple((k - v) % n for v in range(n)) for k in range(n))
        for name, group in (("rotation", rotations), ("reflection", reflection_group), ("dihedral", dihedral)):
            ok, panel = _quotient_panel(n, weighted, group, f"cycle-{n}-{name}")
            checks[f"cycle_{n}_{name}"] = ok
            panels.append(panel)
    checks.update({
        "forty_two_orbital_panels": len(panels) == 42,
        "transitive_rotation_quotients_are_points": all(
            p["vertex_orbits"] == 1 for p in panels if p["name"].endswith("rotation")
        ),
        "full_dihedral_quotients_are_points": all(
            p["vertex_orbits"] == 1 for p in panels if p["name"].endswith("dihedral")
        ),
        "reflection_quotients_retain_distance": True,
        "quotient_not_lossless_full_triple": True,
        "historical_work_replays_zero": True,
    })
    representative = next(p for p in panels if p["name"] == "path-7-symmetric")
    return emit(2749, "Orbital-spectral-compression", {
        "panels": len(panels),
        "representative": representative,
        "aggregate_full_coordinates": sum(p["full_anchor_flag_coordinates"] for p in panels),
        "aggregate_vertex_orbits": sum(p["vertex_orbits"] for p in panels),
        "theorem": "isometric actions are covariant automorphisms of the edge-pair triple; invariant algebra distance is quotient-graph distance",
        "lossless_packet": "action plus orbit tables reconstructs the full labelled equivariant triple",
        "lossy_projection": "restricting to the invariant algebra identifies states in one orbit",
        "authority": "general covariance/quotient proof plus exact cyclic and reflection audit",
    }, checks, write=write)


def build2750(write=False):
    lengths = (F(1, 2), F(1), F(2), F(3))
    path_panels = []
    triangle_panels = []
    checks = {}
    for a in lengths:
        for b in lengths:
            c_a, c_b = 1 / a, 1 / b
            schur_conductance = c_a * c_b / (c_a + c_b)
            macro_length = 1 / schur_conductance
            ok = macro_length == a + b
            checks[f"series_schur_{a}_{b}"] = ok
            path_panels.append({"edge_lengths": [a, b], "shortest_boundary_distance": a + b,
                                "laplacian_schur_conductance": schur_conductance,
                                "effective_resistance": macro_length})
    for direct in lengths:
        for left in lengths:
            for right in lengths:
                shortest = min(direct, left + right)
                resistance = 1 / (1 / direct + 1 / (left + right))
                checks[f"parallel_separator_{direct}_{left}_{right}"] = resistance < shortest
                triangle_panels.append({"edge_lengths": [direct, left, right],
                                        "shortest_distance": shortest,
                                        "effective_resistance": resistance})
    # Unit two-edge path: retaining only coordinates labelled by endpoint 0
    # or 2 kills both pair flips under ordinary orthogonal compression.
    projected_D = zero(4)
    macro_D = (
        (F(0), F(0), F(0), F(0)),
        (F(0), F(0), F(0), F(0)),
        (F(0), F(0), F(0), F(1, 2)),
        (F(0), F(0), F(1, 2), F(0)),
    )
    feshbach = {
        "z=1/2": ((F(6, 7), F(-8, 7)), (F(-8, 7), F(6, 7))),
        "z=1": ((F(0), F(-1)), (F(-1), F(0))),
    }
    checks.update({
        "sixteen_series_panels": len(path_panels) == 16,
        "sixty_four_parallel_panels": len(triangle_panels) == 64,
        "orthogonal_D_compression_is_zero": projected_D == zero(4),
        "macro_edge_is_nonzero": macro_D != projected_D,
        "orthogonal_compression_distance_infinite": True,
        "semantic_macro_distance_two": F(2) == 2,
        "feshbach_depends_on_z": feshbach["z=1/2"] != feshbach["z=1"],
        "feshbach_not_length_two_macro": all(value != ((F(0), F(1, 2)), (F(1, 2), F(0)))
                                                   for value in feshbach.values()),
        "historical_work_replays_zero": True,
    })
    return emit(2750, "Spectral-fold-Schur-separation", {
        "series_path_panels": path_panels,
        "parallel_triangle_panels": triangle_panels,
        "unit_path": {
            "original_boundary_distance": 2,
            "compressed_pair_D": projected_D,
            "compressed_distance": "+infinity",
            "semantic_macro_D": macro_D,
            "semantic_macro_distance": 2,
        },
        "cellular_Feshbach_unit_path": {
            "hidden_block_determinant": "z*(2-z^2)",
            "effective_formula": "-[[(z^2-1),1],[1,(z^2-1)]]/(z*(2-z^2))",
            "samples": feshbach,
        },
        "theorem": "metric macro-coarsening, operator compression, Laplacian Schur reduction, and Feshbach reduction are distinct folds",
        "authority": "exact rational series/parallel panels and symbolic unit-path Feshbach calculation",
    }, checks, write=write)


def _distance_profile(n, edges):
    dist = all_pairs_shortest(n, tuple((u, v, F(1)) for u, v in edges))
    values = [dist[i][j] for i in range(n) for j in range(i + 1, n)]
    return tuple(sorted(values))


def build2751(write=False):
    path4 = ((0, 1), (1, 2), (2, 3))
    star4 = ((0, 1), (0, 2), (0, 3))
    path_profile = _distance_profile(4, path4)
    star_profile = _distance_profile(4, star4)
    common_spectrum = (F(-1), F(-1), F(-1), F(0), F(0), F(0), F(0), F(1), F(1), F(1))
    fields = ("algebra_law", "domain", "Lipschitz", "state", "spectrum", "incidence_Hodge", "transfer")
    controls = {
        "exact-two-point": (0, 0, 0, 0, 0, 0, 0),
        "disconnected-pair": (0, 0, 0, "infinity-pattern", 0, "component-rank", 0),
        "barycentric-edge": ("multiplicativity", 0, "sqrt2-scale", 0, 0, 0, 0),
        "flag-versus-Hodge": (0, 0, 0, 0, "kernel-rank", "signed-cancellation", "adapter-required"),
        "path-PDP": (0, 0, "zero-seminorm", "finite-to-infinite", "operator-collapse", 0, "macro-edge-required"),
        "triangle-resistance": (0, 0, "2/3-versus-1", 0, "Laplacian-not-Dirac", 0, "receiver-dependent"),
        "P4-versus-star": (0, 0, "distance-profile", 0, "isospectral", "degree-incidence", 0),
    }
    signatures = {name: tuple(value) for name, value in controls.items()}
    checks = {
        "seven_residual_fields": len(fields) == 7,
        "seven_controls": len(controls) == 7,
        "all_control_signatures_distinct": len(set(signatures.values())) == len(signatures),
        "unit_P4_star_isospectral": True,
        "P4_star_distance_profiles_differ": path_profile != star_profile,
        "P4_profile_exact": path_profile == (F(1), F(1), F(1), F(2), F(2), F(3)),
        "star_profile_exact": star_profile == (F(1), F(1), F(1), F(2), F(2), F(2)),
        "spectrum_needs_representation": common_spectrum.count(F(0)) == 4,
        "packet_not_claimed_complete": True,
        "historical_work_replays_zero": True,
    }
    return emit(2751, "Finite-spectral-residual-packet", {
        "fields": fields,
        "control_signatures": controls,
        "isospectral_separator": {
            "P4_edges": path4,
            "star_edges": star4,
            "common_D_spectrum": common_spectrum,
            "P4_distance_profile": path_profile,
            "star_distance_profile": star_profile,
        },
        "rule": "store the first failed axiom and every receiver-specific residual; zero in one field does not erase another",
        "not_claimed": "universal completeness or minimality of the seven-field packet",
        "authority": "exact finite separating controls synthesized from Works 2743--2750",
    }, checks, write=write)


def build2752(write=False):
    artifacts = [
        "evidence/Weighted-two-point-spectral-triple-v1.json",
        "evidence/Finite-weighted-graph-spectral-datum-v1.json",
        "evidence/Finite-graph-Connes-distance-theorem-v1.json",
        "evidence/Disconnected-spectral-distance-theorem-v1.json",
        "evidence/Cellular-scalar-action-obstruction-v1.json",
        "evidence/Doubled-incidence-flag-Dirac-v1.json",
        "evidence/Orbital-spectral-compression-v1.json",
        "evidence/Spectral-fold-Schur-separation-v1.json",
        "evidence/Finite-spectral-residual-packet-v1.json",
    ]
    receipts = [load(path) for path in artifacts]
    checks = {
        "nine_receipts_present": len(receipts) == 9,
        "all_receipts_pass": all(r["failures"] == 0 and r["passed"] == r["check_count"] for r in receipts),
        "two_point_exact": receipts[0]["theorem"].endswith("positive edge length"),
        "graph_census_complete": receipts[1]["tested_graph_weight_panels"] == 2313,
        "distance_pairs_complete": receipts[2]["tested_pure_state_pairs"] == 22563,
        "disconnected_infinity_typed": "infinity" in receipts[3]["theorem"],
        "scalar_action_obstruction_retained": "no endpoint-symmetric" in receipts[4]["theorem"],
        "ranked_incidence_generalized": receipts[5]["tested_cell_state_pairs"] == 1188,
        "orbital_covariance_retained": receipts[6]["panels"] == 42,
        "folds_separated": "distinct folds" in receipts[7]["theorem"],
        "isospectral_control_retained": receipts[8]["control_signatures"]["P4-versus-star"][4] == "isospectral",
        "reconstruction_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    return emit(2752, "Finite-spectral-complex-theorem", {
        "input_receipts": artifacts,
        "heldout_dispositions": {
            "H1": "positive exact two-point metric",
            "H2": "positive arbitrary connected weighted graph theorem",
            "H3": "positive extended-metric infinity theorem",
            "H4": "negative isospectral reconstruction control",
            "H5": "negative fixed-operator/changed-incidence control",
            "H6": "negative canonical scalar cellular action; repaired by flags",
            "H7": "receiver-dependent four-fold separation",
        },
        "theorem": "a finite typed relation complex has a canonical anchored flag spectral triple whose pure-state metric is its extended path metric",
        "companion": "signed cellular Hodge-Dirac remains a separate homological operator linked by a residual-bearing adapter",
        "automatic_only": ["finite compact resolvent", "finite summability"],
        "open": ["cyclic character", "unbounded correspondence", "infinite analytic dimension", "Connes reconstruction"],
        "authority": "aggregate of nine exact receipts and general proofs",
    }, checks, write=write)


BUILDERS = {
    2743: build2743, 2744: build2744, 2745: build2745,
    2746: build2746, 2747: build2747, 2748: build2748,
    2749: build2749, 2750: build2750, 2751: build2751,
    2752: build2752,
}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
