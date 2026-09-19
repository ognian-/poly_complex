#!/usr/bin/env python3
"""Generate the exact finite K7/TL6 Lean client and reconstruction packet.

The generator repeats the Theory201 tree/Dyck/TL construction, but publishes
the actual addressed edge occurrences rather than only their counts.  The
common edges are relabelled with a breadth-first spanning tree first, so the
Lean rooted-path certificate has a compact deterministic normal form.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import deque
from pathlib import Path

from theory201_math import (
    dyck_pairing,
    full_binary_trees,
    tl_generator_pairing,
    tl_multiply,
    tree_dyck,
    tree_rotations,
)


ROOT = Path(__file__).resolve().parents[1]
LEAN = ROOT / "env-lean/EnvLean/NativeK7TL6.lean"
PACKET = ROOT / "theory204-native-k7-tl6-data.json"


def canonical(value) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def seal(value: dict) -> dict:
    value["digest"] = hashlib.sha256(canonical(value).encode("ascii")).hexdigest()
    return value


def relation_graphs():
    trees = full_binary_trees(7)
    tree_index = {tree: index for index, tree in enumerate(trees)}
    rotations = {
        tuple(sorted((tree_index[tree], tree_index[target])))
        for tree in trees
        for target in tree_rotations(tree)
    }
    diagrams = [dyck_pairing(tree_dyck(tree)) for tree in trees]
    diagram_index = {diagram: index for index, diagram in enumerate(diagrams)}
    generators = [tl_generator_pairing(6, index) for index in range(5)]
    tl_edges = set()
    for source, diagram in enumerate(diagrams):
        for generator in generators:
            for left, right in ((generator, diagram), (diagram, generator)):
                loops, target = tl_multiply(6, left, right)
                if loops == 0 and target in diagram_index:
                    target_index = diagram_index[target]
                    if target_index != source:
                        tl_edges.add(tuple(sorted((source, target_index))))
    common = rotations & tl_edges
    return trees, rotations, tl_edges, common


def bfs_relabel(vertex_count: int, common_edges):
    ordered = sorted(common_edges)
    adjacency = [[] for _ in range(vertex_count)]
    for edge_index, (left, right) in enumerate(ordered):
        adjacency[left].append((right, edge_index))
        adjacency[right].append((left, edge_index))
    old_parent = [-1] * vertex_count
    old_parent_edge = [-1] * vertex_count
    discovery = []
    queue = deque([0])
    old_parent[0] = 0
    while queue:
        current = queue.popleft()
        discovery.append(current)
        for target, edge_index in sorted(adjacency[current]):
            if old_parent[target] == -1:
                old_parent[target] = current
                old_parent_edge[target] = edge_index
                queue.append(target)
    if len(discovery) != vertex_count:
        raise AssertionError("common relation graph is disconnected")
    relabel = {old: new for new, old in enumerate(discovery)}
    parent = [0] * vertex_count
    tree_edges = []
    for new_vertex in range(1, vertex_count):
        old_vertex = discovery[new_vertex]
        new_parent = relabel[old_parent[old_vertex]]
        if not new_parent < new_vertex:
            raise AssertionError("BFS parent is not earlier in the relabelling")
        parent[new_vertex] = new_parent
        tree_edges.append((new_parent, new_vertex))
    tree_set = {tuple(sorted(edge)) for edge in tree_edges}
    relabelled_common = {
        tuple(sorted((relabel[left], relabel[right]))) for left, right in common_edges
    }
    non_tree = sorted(relabelled_common - tree_set)
    common_order = tree_edges + non_tree
    if len(common_order) != len(common_edges):
        raise AssertionError("spanning-tree/common-edge count mismatch")
    return discovery, relabel, parent, common_order


def path_edges(parent):
    paths = [[] for _ in parent]
    # Tree edge `v - 1` has orientation parent[v] -> v.
    for vertex in range(1, len(parent)):
        paths[vertex] = paths[parent[vertex]] + [vertex - 1]
    return paths


def vector(name: str, domain: str, codomain: str, rows: list[str]) -> str:
    body = ",\n    ".join(rows)
    return f"def {name} : {domain} → {codomain} := ![\n    {body}\n  ]\n"


def edge_rows(edges):
    return [f"({left}, {right})" for left, right in edges]


def path_rows(paths):
    rows = []
    for path in paths:
        if not path:
            rows.append("0")
        else:
            rows.append(" + ".join(
                f"Finsupp.single ({edge} : CommonEdge) (1 : ℚ)" for edge in path
            ))
    return rows


def build():
    trees, rotations, tl_edges, common = relation_graphs()
    discovery, relabel, parent, common_order = bfs_relabel(len(trees), common)
    relabel_edge = lambda edge: tuple(sorted((relabel[edge[0]], relabel[edge[1]])))
    rotation_only = sorted(relabel_edge(edge) for edge in rotations - common)
    tl_only = sorted(relabel_edge(edge) for edge in tl_edges - common)
    paths = path_edges(parent)
    checks = {
        "vertices_132": len(trees) == 132,
        "rotation_330": len(rotations) == 330,
        "tl_476": len(tl_edges) == 476,
        "common_210": len(common) == 210,
        "rotation_only_120": len(rotation_only) == 120,
        "tl_only_266": len(tl_only) == 266,
        "tree_edges_131": len(common_order[:131]) == 131,
        "root_path_empty": paths[0] == [],
        "all_paths_end": all(
            not path or common_order[path[-1]][1] == vertex
            for vertex, path in enumerate(paths)
        ),
    }
    if not all(checks.values()):
        raise AssertionError(checks)
    packet = seal({
        "schema": "Theory204-native-K7-TL6-data-v1",
        "vertex_relabel_new_to_old": discovery,
        "parent": parent,
        "common_edges": common_order,
        "rotation_only_edges": rotation_only,
        "tl_only_edges": tl_only,
        "root_paths": paths,
        "counts": {"vertices": 132, "common": 210, "K7": 330, "TL6": 476},
        "cycle_ranks": {"common": 79, "K7": 199, "TL6": 345},
        "checks": checks,
        "authority": "deterministic generator input to a separately kernel-checked Lean client",
    })

    pieces = [
        "import EnvLean.AdjoinedQuiverSpine\n",
        "import EnvLean.Theory202K7TL6\n",
        "import Mathlib.Tactic\n\n",
        "set_option linter.style.header false\n",
        "set_option maxRecDepth 100000\n\n",
        "/-!\n# Native K7/TL6 finite relation client\n\n",
        "This file contains the actual 132 addressed Catalan vertices and all\n",
        "210 common, 120 rotation-only, and 266 TL-only edge occurrences.\n",
        "A breadth-first spanning tree supplies rooted paths.  The generic\n",
        "adjoined-quiver theorem then constructs the connected certificates and\n",
        "the common-spine comparison consumed by `Theory202K7TL6`.\n-/\n\n",
        "namespace EnvLean.NativeK7TL6\n\n",
        "open EnvLean.FiniteGraphChain\n",
        "open EnvLean.RootedPathCertificate\n",
        "open EnvLean.AdjoinedQuiverSpine\n",
        "open EnvLean.CommonSpineComparison\n",
        "open EnvLean.TwoTermMappingCone\n\n",
        "abbrev Vertex := Fin 132\n",
        "abbrev CommonEdge := Fin 210\n",
        "abbrev RotationOnlyEdge := Fin 120\n",
        "abbrev TLOnlyEdge := Fin 266\n",
        "abbrev K7Edge := CommonEdge ⊕ RotationOnlyEdge\n",
        "abbrev TL6Edge := CommonEdge ⊕ TLOnlyEdge\n\n",
        vector("commonEndpoints", "CommonEdge", "Vertex × Vertex", edge_rows(common_order)),
        "\n",
        vector("rotationOnlyEndpoints", "RotationOnlyEdge", "Vertex × Vertex", edge_rows(rotation_only)),
        "\n",
        vector("tlOnlyEndpoints", "TLOnlyEdge", "Vertex × Vertex", edge_rows(tl_only)),
        "\n",
        "def commonGraph : FiniteQuiver Vertex CommonEdge where\n",
        "  src edge := (commonEndpoints edge).1\n",
        "  tgt edge := (commonEndpoints edge).2\n\n",
        "def rotationOnlyGraph : FiniteQuiver Vertex RotationOnlyEdge where\n",
        "  src edge := (rotationOnlyEndpoints edge).1\n",
        "  tgt edge := (rotationOnlyEndpoints edge).2\n\n",
        "def tlOnlyGraph : FiniteQuiver Vertex TLOnlyEdge where\n",
        "  src edge := (tlOnlyEndpoints edge).1\n",
        "  tgt edge := (tlOnlyEndpoints edge).2\n\n",
        "def k7Graph : FiniteQuiver Vertex K7Edge := adjoin commonGraph rotationOnlyGraph\n",
        "def tl6Graph : FiniteQuiver Vertex TL6Edge := adjoin commonGraph tlOnlyGraph\n\n",
        vector("commonPath", "Vertex", "Chains (K := ℚ) CommonEdge", path_rows(paths)).replace(
            "def commonPath", "noncomputable def commonPath"
        ),
        "\n",
        "set_option maxHeartbeats 4000000 in\n",
        "theorem commonPath_boundary (vertex : Vertex) :\n",
        "    boundary (K := ℚ) commonGraph (commonPath vertex) =\n",
        "      Finsupp.single vertex 1 - Finsupp.single (0 : Vertex) 1 := by\n",
        "  fin_cases vertex <;>\n",
        "    simp [commonPath, map_add, boundary_single, commonGraph, commonEndpoints]\n\n",
        "noncomputable def commonRootedPaths : RootedPathData (K := ℚ) commonGraph where\n",
        "  root := 0\n",
        "  path := commonPath\n",
        "  boundary_path := commonPath_boundary\n\n",
        "noncomputable def commonConnected : ConnectedChainCertificate (K := ℚ) commonGraph :=\n",
        "  commonRootedPaths.connectedChainCertificate\n\n",
        "noncomputable def k7Connected : ConnectedChainCertificate (K := ℚ) k7Graph :=\n",
        "  (adjoinedRootedPaths commonRootedPaths rotationOnlyGraph).connectedChainCertificate\n\n",
        "noncomputable def tl6Connected : ConnectedChainCertificate (K := ℚ) tl6Graph :=\n",
        "  (adjoinedRootedPaths commonRootedPaths tlOnlyGraph).connectedChainCertificate\n\n",
        "noncomputable def nativeSpine : SpineComparison\n",
        "    (boundary (K := ℚ) commonGraph)\n",
        "    (boundary (K := ℚ) k7Graph)\n",
        "    (boundary (K := ℚ) tl6Graph) :=\n",
        "  spine commonRootedPaths rotationOnlyGraph tlOnlyGraph\n\n",
        "theorem native_cardinalities :\n",
        "    Fintype.card Vertex = 132 ∧ Fintype.card CommonEdge = 210 ∧\n",
        "      Fintype.card K7Edge = 330 ∧ Fintype.card TL6Edge = 476 := by decide\n\n",
        "/-- The former conditional K7/TL6 profile is now instantiated by the\n",
        "actual finite relation carriers and a native spanning-tree certificate. -/\n",
        "theorem native_cone_profile :\n",
        "    Module.finrank ℚ (LinearMap.range nativeSpine.inducedH₁) = 79 ∧\n",
        "      Module.finrank ℚ (LinearMap.ker nativeSpine.inducedH₁) = 120 ∧\n",
        "      Module.finrank ℚ nativeSpine.InducedH₁Coker = 266 ∧\n",
        "      Module.finrank ℚ (ConeH₂ nativeSpine.twoTermMap) = 120 ∧\n",
        "      Module.finrank ℚ (ConeH₁ nativeSpine.twoTermMap) = 266 ∧\n",
        "      Module.finrank ℚ (ConeH₀ nativeSpine.twoTermMap) = 0 := by\n",
        "  exact EnvLean.Theory202K7TL6.cone_profile_of_graph_certificates\n",
        "    commonGraph k7Graph tl6Graph commonConnected k7Connected tl6Connected\n",
        "    nativeSpine (by decide) (by decide) (by decide) (by decide)\n\n",
        "end EnvLean.NativeK7TL6\n",
    ]
    return packet, "".join(pieces)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    packet, lean = build()
    if args.write:
        PACKET.write_text(json.dumps(packet, sort_keys=True, indent=2) + "\n")
        LEAN.write_text(lean)
    print(json.dumps({"digest": packet["digest"], "checks": packet["checks"],
                      "lean_lines": len(lean.splitlines())}, indent=2))


if __name__ == "__main__":
    main()
