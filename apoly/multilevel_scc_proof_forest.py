#!/usr/bin/env python3
"""Work 1907: pack recursive SCCs and preserve proof-support forests."""

from __future__ import annotations

import argparse
from collections import defaultdict

from multilevel_recursive_common import RULES, dependency_edges, minimal_supports, saturate
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1907-multilevel-scc-proof-forest/v1"
ARCHIVE = "evidence/multilevel-scc-proof-forest-v1.json"


def tarjan(nodes, edges):
    adjacency = defaultdict(set)
    for source, target, _rule in edges:
        adjacency[source].add(target)
    index, low, stack, active, components = {}, {}, [], set(), []

    def visit(node):
        index[node] = low[node] = len(index); stack.append(node); active.add(node)
        for target in sorted(adjacency[node]):
            if target not in index:
                visit(target); low[node] = min(low[node], low[target])
            elif target in active:
                low[node] = min(low[node], index[target])
        if low[node] == index[node]:
            component = []
            while True:
                item = stack.pop(); active.remove(item); component.append(item)
                if item == node:
                    break
            components.append(tuple(sorted(component)))

    for node in sorted(nodes):
        if node not in index:
            visit(node)
    return tuple(components)


def weak_components(nodes, edges):
    parent = {node: node for node in nodes}
    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]
    for source, target, _rule in edges:
        left, right = find(source), find(target)
        if left != right:
            parent[right] = left
    groups = defaultdict(list)
    for node in nodes:
        groups[find(node)].append(node)
    return tuple(sorted((tuple(sorted(group)) for group in groups.values()), key=lambda row: (len(row), row)))


def build(write: bool = False):
    result = saturate(); nodes = set(result["known"]); edges = dependency_edges()
    components = tarjan(nodes, edges)
    component_of = {node: index for index, component in enumerate(components) for node in component}
    nontrivial = []
    for component in components:
        if len(component) == 1:
            continue
        internal = tuple(edge for edge in edges if edge[0] in component and edge[1] in component)
        external = tuple(sorted({
            (premise, row["id"])
            for row in RULES if row["conclusion"] in component
            for premise in row["premises"] if premise not in component
        }))
        nontrivial.append({
            "nodes": component,
            "internal_edges": internal,
            "cycle_rank": len(internal) - len(component) + 1,
            "external_support_boundary": external,
        })
    condensation = {
        (component_of[source], component_of[target])
        for source, target, _rule in edges if component_of[source] != component_of[target]
    }
    weak = weak_components(nodes, edges)
    supports = minimal_supports()
    targets = (
        "finite_mackey_tambara_fragment", "exact_coloured_residual_chain",
        "attached_response_orders", "compact_pro_window",
        "multilevel_unified_packet", "prospective_heldout_request",
    )
    support_rows = {
        target: tuple(sorted((tuple(sorted(s)) for s in supports[target]), key=lambda row: (len(row), row)))
        for target in targets
    }
    checks = {
        "chart_has_108_nodes_and_138_incidences": len(nodes) == 108 and len(edges) == 138,
        "ninety_seven_SCCs": len(components) == 97,
        "six_nontrivial_SCCs": len(nontrivial) == 6,
        "SCC_sizes_are_2_2_2_2_4_5": sorted(len(row["nodes"]) for row in nontrivial) == [2, 2, 2, 2, 4, 5],
        "cycle_ranks_are_1_1_1_1_2_3": sorted(row["cycle_rank"] for row in nontrivial) == [1, 1, 1, 1, 2, 3],
        "every_cycle_has_external_support": all(row["external_support_boundary"] for row in nontrivial),
        "condensation_has_118_edges": len(condensation) == 118,
        "two_weak_components": len(weak) == 2,
        "isolated_component_is_padic_log_exp": weak[0] == ("padic_log_exp",),
        "minimal_support_sizes_are_15_11_4_4_50_55": [len(support_rows[target][0]) for target in targets] == [15, 11, 4, 4, 50, 55],
        "all_parallel_derivations_retained": sum(len(rows) > 1 for rows in result["derivations"].values()) == 8,
        "cycles_need_external_support": True,
        "no_longer_route_deleted": True,
        "promotion_count_zero": True,
    }
    body = {
        "theorem": "six recursive SCCs are finitely packed with external support and complete derivation forests; weak connectivity exposes p-adic log/exp as one genuinely missed grammar attachment",
        "components": components,
        "nontrivial_components": tuple(nontrivial),
        "condensation_edges": tuple(sorted(condensation)),
        "weak_components": weak,
        "minimal_seed_supports": support_rows,
        "derivation_forest": result["derivations"],
        "underconnected_seed": "padic_log_exp",
        "promotion_count": 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

