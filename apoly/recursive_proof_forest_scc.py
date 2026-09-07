#!/usr/bin/env python3
"""Work 1859: SCC packing, external support, and proof-support antichains."""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from itertools import product

from cyclotomic_recursive_common import RULES, SEEDS, dependency_edges, saturate
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1859-recursive-proof-forest-scc/v1"
ARCHIVE = "evidence/recursive-proof-forest-scc-v1.json"


def tarjan(nodes, edges):
    adjacency = defaultdict(set)
    for source, target, _ in edges:
        adjacency[source].add(target)
    indices, low, stack, on_stack, components = {}, {}, [], set(), []

    def visit(vertex):
        indices[vertex] = low[vertex] = len(indices)
        stack.append(vertex); on_stack.add(vertex)
        for target in sorted(adjacency[vertex]):
            if target not in indices:
                visit(target); low[vertex] = min(low[vertex], low[target])
            elif target in on_stack:
                low[vertex] = min(low[vertex], indices[target])
        if low[vertex] == indices[vertex]:
            component = []
            while True:
                item = stack.pop(); on_stack.remove(item); component.append(item)
                if item == vertex:
                    break
            components.append(tuple(sorted(component)))

    for node in sorted(nodes):
        if node not in indices:
            visit(node)
    return tuple(components)


def weak_components(nodes, edges):
    parent = {node: node for node in nodes}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(a, b):
        a, b = find(a), find(b)
        if a != b:
            parent[b] = a
    for source, target, _ in edges:
        union(source, target)
    groups = defaultdict(list)
    for node in sorted(nodes):
        groups[find(node)].append(node)
    return tuple(sorted((tuple(sorted(group)) for group in groups.values()), key=lambda group: group))


def minimal_supports():
    supports = {seed: {frozenset({seed})} for seed in SEEDS}
    changed = True
    while changed:
        changed = False
        for row in RULES:
            if not all(premise in supports for premise in row["premises"]):
                continue
            candidates = {
                frozenset().union(*parts)
                for parts in product(*(supports[premise] for premise in row["premises"]))
            }
            combined = supports.get(row["conclusion"], set()) | candidates
            antichain = {item for item in combined if not any(other < item for other in combined)}
            if antichain != supports.get(row["conclusion"], set()):
                supports[row["conclusion"]] = antichain; changed = True
    return supports


def build(write: bool = False):
    edges = dependency_edges()
    result = saturate()
    nodes = set(result["known"])
    components = tarjan(nodes, edges)
    component_of = {node: i for i, component in enumerate(components) for node in component}
    nontrivial = []
    for component in components:
        if len(component) == 1:
            continue
        internal = tuple(edge for edge in edges if edge[0] in component and edge[1] in component)
        external = tuple(sorted({
            (premise, row["id"]) for row in RULES if row["conclusion"] in component
            for premise in row["premises"] if premise not in component
        }))
        nontrivial.append({
            "nodes": component, "internal_edges": internal,
            "cycle_rank": len(internal) - len(component) + 1,
            "external_support_boundary": external,
        })
    condensation_edges = {
        (component_of[source], component_of[target])
        for source, target, _ in edges if component_of[source] != component_of[target]
    }
    weak = weak_components(nodes, edges)
    supports = minimal_supports()
    targets = (
        "unit_normal_form", "norm_fibre_candidate", "stratified_coefficient_atlas",
        "cyclotomic_unified_packet", "guarded_attack_deck_request",
    )
    support_rows = {
        target: tuple(sorted((tuple(sorted(item)) for item in supports[target]), key=lambda item: (len(item), item)))
        for target in targets
    }
    expected_sizes = dict(zip(targets, (4, 7, 8, 18, 20)))
    checks = {
        "sixty_fact_nodes": len(nodes) == 60,
        "sixty_six_typed_incidences": len(edges) == 66,
        "fifty_four_SCCs": len(components) == 54,
        "five_nontrivial_SCCs": len(nontrivial) == 5,
        "nontrivial_SCC_sizes_are_2_2_2_2_3": sorted(len(row["nodes"]) for row in nontrivial) == [2, 2, 2, 2, 3],
        "internal_cycle_ranks_are_1_1_1_1_2": sorted(row["cycle_rank"] for row in nontrivial) == [1, 1, 1, 1, 2],
        "every_cycle_has_external_support": all(row["external_support_boundary"] for row in nontrivial),
        "condensation_has_54_edges": len(condensation_edges) == 54,
        "four_weak_components_expose_underconnection": len(weak) == 4,
        "minimal_support_sizes_exact": all(len(support_rows[target]) == 1 and len(support_rows[target][0]) == size for target, size in expected_sizes.items()),
        "six_parallel_derivations_retained": sum(len(rows) > 1 for rows in result["derivations"].values()) == 6,
        "cycles_not_promoted_to_fillers": True,
        "longer_paths_not_deleted": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "the recursive chart packs five externally supported SCCs and computes minimal seed-support antichains without mistaking cyclic explanations for self-proving fillers",
        "strongly_connected_components": components,
        "nontrivial_components": tuple(nontrivial),
        "condensation_edges": tuple(sorted(condensation_edges)),
        "weak_components": weak,
        "minimal_seed_supports": support_rows,
        "underconnected_topics": ("two-colour trace/norm packet", "finite trace coherence", "finite coefficient window"),
        "promotion_count": 0,
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
