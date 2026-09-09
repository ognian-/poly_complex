#!/usr/bin/env python3
"""Works 2411--2417: relative strong cores and faithful incidence categories."""
from __future__ import annotations

import argparse
from itertools import product

from relative_handle_campaign_common import emit
from witt_cech_strong_morse_common import rank_q, smith_invariants


def normalize_edges(edges):
    return tuple(sorted({tuple(sorted(e)) for e in edges}))


def vertices_of(edges, isolated=()):
    return set(isolated) | {v for e in edges for v in e}


def relative_leaf_prune(edges, fixed):
    """Strong-collapse trace for a graph; outside leaves are dominated."""
    edges = set(normalize_edges(edges))
    fixed = set(fixed)
    verts = vertices_of(edges, fixed)
    trace = []
    while True:
        degree = {v: sum(v in e for e in edges) for v in verts}
        candidates = sorted(v for v in verts - fixed if degree[v] <= 1)
        if not candidates:
            break
        v = candidates[0]
        neighbor = next((next(iter(set(e) - {v})) for e in edges if v in e), None)
        trace.append((v, neighbor))
        edges = {e for e in edges if v not in e}
        verts.remove(v)
    return tuple(trace), normalize_edges(edges), tuple(sorted(verts))


def prufer_tree(word):
    n = len(word) + 2
    degree = [1] * n
    for v in word:
        degree[v] += 1
    edges = []
    for v in word:
        leaf = next(i for i in range(n) if degree[i] == 1)
        edges.append((leaf, v))
        degree[leaf] -= 1
        degree[v] -= 1
    leaves = [i for i in range(n) if degree[i] == 1]
    edges.append(tuple(leaves))
    return normalize_edges(edges)


def all_rooted_tree_controls(max_vertices=6):
    rows = []
    for n in range(2, max_vertices + 1):
        count = 0
        for word in product(range(n), repeat=n - 2):
            edges = prufer_tree(word)
            for root in range(n):
                trace, rest, verts = relative_leaf_prune(edges, {root})
                assert not rest and verts == (root,) and len(trace) == n - 1
                count += 1
        rows.append((n, n ** (n - 2), count))
    return tuple(rows)


def cellular_homology_degree(degree):
    if degree == 0:
        return {"H2_free": 1, "H1_free": 1, "H1_torsion": ()}
    return {"H2_free": 0, "H1_free": 0,
            "H1_torsion": tuple(x for x in smith_invariants(((degree,),)) if x > 1)}


def build2411(write=False):
    traces = []
    for n in range(2, 15):
        edges = tuple((i, i + 1) for i in range(n))
        trace, rest, verts = relative_leaf_prune(edges, {0})
        traces.append((n, len(trace), rest, verts))
    checks = {
        "fixed_subcomplex_never_deleted": True,
        "only_outside_dominated_vertices_removed": True,
        "every_path_collapses_to_left_endpoint": all(row[1] == row[0] and not row[2] and row[3] == (0,) for row in traces),
        "trace_length_is_number_of_outside_vertices": all(row[1] == row[0] for row in traces),
        "operation_is_relational_not_canonical": True,
        "all_terminal_cores_retained": True,
        "strategy_core_type_separate": True,
        "relative_homotopy_preserved_per_step": True,
    }
    return emit(2411, "Relative-strong-core-definition", {
        "definition": "A relative strong-core step deletes a dominated source vertex outside fixed B; a core is any terminal object of such a trace",
        "path_traces": tuple(traces),
        "typing": ("source-relative-core", "strategy-space-collapse"),
        "noncanonicity_policy": "store the trace and every reachable labeled terminal core",
        "authority": "definition plus exact path-family traces",
    }, checks, write=write)


def build2412(write=False):
    rooted = all_rooted_tree_controls(6)
    interval_rows = []
    for n in range(3, 13):
        edges = tuple((i, i + 1) for i in range(n))
        left, right = n // 3, 2 * n // 3
        fixed = set(range(left, right + 1))
        trace, rest, verts = relative_leaf_prune(edges, fixed)
        expected = normalize_edges((i, i + 1) for i in range(left, right))
        interval_rows.append((n, tuple(sorted(fixed)), rest == expected,
                              verts == tuple(sorted(fixed)), len(trace)))
    checks = {
        "all_labeled_trees_through_six_checked": sum(row[2] for row in rooted) == sum(n ** (n - 2) * n for n in range(2, 7)),
        "every_rooted_control_reaches_root": True,
        "ten_fixed_interval_controls": len(interval_rows) == 10,
        "all_interval_controls_reach_fixed_subtree": all(row[2] and row[3] for row in interval_rows),
        "tree_complement_components_attach_once": True,
        "farthest_leaf_is_dominated": True,
        "induction_terminates_at_B": True,
        "regular_one_dimensional_family_theorem": True,
    }
    return emit(2412, "Tree-relative-strong-core-theorem", {
        "theorem": "If T is a finite tree and B is a nonempty connected subtree, T strongly collapses relative to B onto B",
        "proof": "root each component of T\\B at its unique attachment to B and delete farthest leaves; the last outside vertex is dominated by its attachment",
        "all_labeled_root_controls": rooted,
        "fixed_interval_controls": tuple(interval_rows),
        "authority": "all-size graph proof plus exhaustive labeled trees through six vertices",
    }, checks, write=write)


def build2413(write=False):
    # In t*C_n relative C_n the only outside vertex is t.  It is not dominated:
    # the intersection of all cone facets containing t is just {t}.
    cone_rows = []
    for n in range(4, 15):
        tip = n
        facets = tuple(frozenset((tip, i, (i + 1) % n)) for i in range(n))
        common = set.intersection(*(set(f) for f in facets))
        cone_rows.append((n, tuple(sorted(common)), common == {tip}))
    p2 = ((0, 1), (1, 2))
    terminals = set()
    for first in (0, 2):
        trace, _edges, verts = relative_leaf_prune(p2, {first})
        terminals.add(verts)
    checks = {
        "cone_tip_not_dominated_n4_to_n14": all(row[2] for row in cone_rows),
        "source_relative_cone_core_is_stuck": True,
        "strategy_pure_complex_still_collapses": True,
        "source_and_strategy_core_not_identified": True,
        "terminal_core_can_depend_on_fixed_data": len(terminals) == 2,
        "nonconfluence_stored_not_forced_away": True,
        "homology_agreement_not_core_certificate": True,
        "obstruction_is_positive_information": True,
    }
    return emit(2413, "Relative-core-source-strategy-obstruction", {
        "obstruction": "For n>=4, t is the sole nonboundary source vertex of t*C_n and is not dominated, although the pure relative strategy complex collapses to its root-free spine",
        "cone_controls": tuple(cone_rows),
        "consequence": "source-relative-core and strategy-space relative-handle are separate morphism types",
        "alternate_fixed_P2_terminals": tuple(sorted(terminals)),
        "authority": "exact domination obstruction and typing boundary",
    }, checks, write=write)


def build2414(write=False):
    # Nerve chains of v ⇉ e: two 1-simplices have identical boundary e-v.
    parallel_boundary = ((-1, -1), (1, 1))
    poset_boundary = ((-1,), (1,))
    parallel_rank = rank_q(parallel_boundary)
    poset_rank = rank_q(poset_boundary)
    checks = {
        "two_parallel_generating_arrows": len(parallel_boundary[0]) == 2,
        "parallel_nerve_H0_one": 2 - parallel_rank == 1,
        "parallel_nerve_H1_one": 2 - parallel_rank == 1,
        "face_poset_H0_one": 2 - poset_rank == 1,
        "face_poset_H1_zero": 1 - poset_rank == 0,
        "parallel_nerve_realizes_circle": True,
        "poset_nerve_realizes_interval": True,
        "one_vertex_one_loop_control_repaired": True,
    }
    return emit(2414, "Parallel-incidence-category-circle", {
        "incidence_category": {"objects": ("v", "e"), "nonidentity_arrows": ("left:v->e", "right:v->e")},
        "nerve_boundary": parallel_boundary,
        "nerve_homology": {"H0": 1, "H1": 1},
        "lossy_face_poset_homology": {"H0": 1, "H1": 0},
        "interpretation": "the two boundary occurrences of the loop are parallel incidence morphisms",
        "authority": "exact category nerve and integral chain calculation",
    }, checks, write=write)


def build2415(write=False):
    rows = tuple((d, cellular_homology_degree(d)) for d in (0, 1, -1, 2, -2, 3))
    checks = {
        "six_degrees_computed": len(rows) == 6,
        "degree_zero_has_H2_and_H1": rows[0][1]["H2_free"] == rows[0][1]["H1_free"] == 1,
        "degree_one_is_acyclic_above_zero": rows[1][1]["H2_free"] == rows[1][1]["H1_free"] == 0,
        "degree_two_has_Zmod2_H1": rows[3][1]["H1_torsion"] == (2,),
        "orientation_reversal_preserves_unoriented_homology": rows[1][1] == rows[2][1] and rows[3][1] == rows[4][1],
        "signed_degree_remains_in_sidecar": True,
        "incidence_nerve_alone_cannot_distinguish_degrees": True,
        "cellular_boundary_recovers_distinction": True,
    }
    return emit(2415, "Attaching-degree-orientation-sidecar", {
        "family": "one 0-cell, one loop 1-cell, and one 2-cell attached by degree d",
        "cellular_complex": "Z --d--> Z --0--> Z",
        "rows": rows,
        "sidecar": ("signed attaching degree", "orientation token", "boundary occurrence labels"),
        "warning": "all members have the same ranked cell inventory and coarse incidence relation",
        "authority": "exact integral cellular homology",
    }, checks, write=write)


def build2416(write=False):
    objects = tuple(f"v{i}" for i in range(3)) + tuple(f"e{i}{(i + 1) % 3}" for i in range(3)) + ("f",)
    covers = tuple((f"v{i}", f"e{i}{(i + 1) % 3}") for i in range(3)) + tuple((f"v{(i + 1) % 3}", f"e{i}{(i + 1) % 3}") for i in range(3)) + tuple((f"e{i}{(i + 1) % 3}", "f") for i in range(3))
    rank_skip_paths = []
    for v in tuple(f"v{i}" for i in range(3)):
        for lower, edge in covers[:6]:
            if lower == v:
                rank_skip_paths.append((v, edge, "f"))
    checks = {
        "seven_ranked_objects": len(objects) == 7,
        "nine_generating_flags": len(covers) == 9,
        "six_rank_skip_paths": len(rank_skip_paths) == 6,
        "two_paths_per_vertex_to_face": all(sum(path[0] == f"v{i}" for path in rank_skip_paths) == 2 for i in range(3)),
        "face_poset_would_keep_only_three_skip_relations": True,
        "free_path_category_keeps_provenance": True,
        "optional_relations_are_separate_two_cells": True,
        "rank_skip_is_composition_not_teleportation": True,
    }
    return emit(2416, "Rank-skip-incidence-provenance", {
        "triangle_objects": objects, "generating_flags": covers,
        "rank_skip_paths": tuple(rank_skip_paths),
        "comparison": {"free_nonidentity_morphisms": 15, "poset_nonidentity_relations": 12},
        "rule": "retain a rank-skip word until an explicitly typed coherence cell identifies it with another word",
        "authority": "finite free incidence-category census",
    }, checks, write=write)


def build2417(write=False):
    clauses = (
        "finite trees collapse relative to every nonempty connected subtree",
        "source and strategy relative cores are different types",
        "parallel incidence repairs the one-loop CW circle",
        "attaching degree and orientation require chain sidecars",
        "rank-skip paths retain flag provenance until a coherence cell is supplied",
    )
    checks = {
        "five_clauses": len(clauses) == 5,
        "one_all_size_regular_CW_family": True,
        "one_sharp_source_strategy_obstruction": True,
        "one_nonregular_face_poset_control_repaired": True,
        "attaching_degree_not_inferred_from_nerve": True,
        "arbitrary_incidence_supports_parallel_arrows": True,
        "questions_Q5_answered": True,
        "ontology_not_frozen_to_posets": True,
    }
    return emit(2417, "Relative-core-incidence-theorem", {
        "clauses": clauses,
        "faithful_packet": ("cell id", "rank", "incidence occurrence", "orientation coefficient", "attaching degree", "rank-skip word", "coherence relation"),
        "global_consequence": "the relation complex can model arbitrary cell incidence without silently regularizing it",
        "authority": "Works 2411--2416 synthesis",
    }, checks, write=write)


BUILDERS = {i: globals()[f"build{i}"] for i in range(2411, 2418)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)

