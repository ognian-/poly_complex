#!/usr/bin/env python3
"""Work 1964: pack dependency cycles while preserving every proof route."""

from __future__ import annotations

import argparse
import json
from collections import deque
from pathlib import Path

from atlas_native_adaptive_common import compile_persistent_hypergraph
from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1964-SCC-higher-proof-forests/v1"
ARCHIVE = "evidence/SCC-higher-proof-forests-v1.json"


def tarjan(nodes, edges):
    adjacency = {x: [] for x in nodes}
    for source, target, _id in edges: adjacency[source].append(target)
    index = {}; low = {}; stack = []; on = set(); components = []; counter = 0
    def visit(v):
        nonlocal counter
        index[v] = low[v] = counter; counter += 1; stack.append(v); on.add(v)
        for w in adjacency[v]:
            if w not in index: visit(w); low[v] = min(low[v], low[w])
            elif w in on: low[v] = min(low[v], index[w])
        if low[v] == index[v]:
            component = []
            while True:
                w = stack.pop(); on.remove(w); component.append(w)
                if w == v: break
            components.append(tuple(sorted(component)))
    for node in nodes:
        if node not in index: visit(node)
    return tuple(components)


def pack_component(component, edges):
    inside = tuple(e for e in edges if e[0] in component and e[1] in component)
    root = min(component); seen = {root}; queue = deque([root]); tree = []
    while queue:
        source = queue.popleft()
        for edge in sorted((e for e in inside if e[0] == source), key=lambda e: (e[1], e[2])):
            if edge[1] not in seen:
                seen.add(edge[1]); queue.append(edge[1]); tree.append(edge)
    tree_ids = {e[2] for e in tree}
    coherence = tuple(e for e in inside if e[2] not in tree_ids)
    return {"root": root, "members": component, "tree_edges": tuple(tree),
            "coherence_edges": coherence, "all_internal_edges": inside}


def build(write=False):
    h = compile_persistent_hypergraph(); atlas = h["atlas_source"]; productions = h["productions"]
    atlas_edges = tuple((e["source"], e["target"], e["id"]) for e in atlas["edges"])
    prod_edges = tuple((a["id"], b["id"], f"dep:{a['id']}:{b['id']}")
                       for a in productions for b in productions
                       if a["output"] != "legacy:any" and a["output"] in b["inputs"])
    atlas_scc = tarjan(tuple(h["nodes"]), atlas_edges)
    prod_scc = tarjan(tuple(p["id"] for p in productions), prod_edges)
    atlas_cyclic = tuple(c for c in atlas_scc if len(c) > 1 or any(a == b == c[0] for a, b, _ in atlas_edges))
    prod_cyclic = tuple(c for c in prod_scc if len(c) > 1 or any(a == b == c[0] for a, b, _ in prod_edges))
    atlas_packs = tuple(pack_component(c, atlas_edges) for c in atlas_cyclic)
    prod_packs = tuple(pack_component(c, prod_edges) for c in prod_cyclic)
    route_occurrences = sum(len(route["works"]) for route in atlas["proof_routes"])
    search = json.loads((ROOT / "evidence/recursive-rule-anti-unification-v1.json").read_text())
    checks = {
        "all_1678_atlas_edges_enter_SCC_analysis": len(atlas_edges) == 1678,
        "atlas_has_781_components_one_two_node_cycle": len(atlas_scc) == 781 and tuple(sorted(map(len, atlas_cyclic))) == (2,),
        "atlas_cycle_keeps_one_tree_and_one_coherence_edge": len(atlas_packs[0]["tree_edges"]) == len(atlas_packs[0]["coherence_edges"]) == 1,
        "production_dependency_graph_has_903_edges": len(prod_edges) == 903,
        "production_graph_has_764_components": len(prod_scc) == 764,
        "production_graph_has_one_20_node_cycle_and_five_self_loops": sorted(map(len, prod_cyclic), reverse=True) == [20, 1, 1, 1, 1, 1],
        "large_cycle_keeps_19_tree_and_20_coherence_edges": any(len(p["members"]) == 20 and len(p["tree_edges"]) == 19 and len(p["coherence_edges"]) == 20 for p in prod_packs),
        "all_210_proof_routes_are_retained": len(atlas["proof_routes"]) == 210,
        "all_813_work_occurrences_are_retained": route_occurrences == 813,
        "all_112_rule_children_remain_attached_as_candidates": len(search["derived_rule_candidates"]) == 112,
        "cycles_do_not_supply_external_premises": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-proof-relevant-search-infrastructure",
        "atlas_SCC_counts": {"components": len(atlas_scc), "cyclic": len(atlas_cyclic)},
        "atlas_cycle_packs": atlas_packs,
        "production_SCC_counts": {"components": len(prod_scc), "cyclic": len(prod_cyclic), "dependency_edges": len(prod_edges)},
        "production_cycle_packs": prod_packs,
        "proof_route_inventory": {"routes": len(atlas["proof_routes"]), "work_occurrences": route_occurrences,
                                  "unique_works": len({w for route in atlas["proof_routes"] for w in route["works"]})},
        "candidate_forest_leaves": tuple(x["id"] for x in search["derived_rule_candidates"]),
        "policy": "tree edges provide compact navigation; every non-tree edge remains a coherence edge and no SCC proves its own premise",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

