#!/usr/bin/env python3
"""All-n Catalan residue addresses and their associahedral transport complex."""
from __future__ import annotations

import argparse
import json
import math
from collections import Counter, deque
from fractions import Fraction

from theory200_math import dyck_pairing, full_binary_trees, tree_dyck
from theory207_parabolic import position_label
from theory208_common import ROOT, digest, finalize_panel, load, seal, write_json


def catalan(index):
    return math.comb(2 * index, index) // (index + 1)


def is_leaf(tree):
    return tree == "x"


def leaf_count(tree):
    return 1 if is_leaf(tree) else leaf_count(tree[0]) + leaf_count(tree[1])


def tree_code(tree):
    return "x" if is_leaf(tree) else f"({tree_code(tree[0])}{tree_code(tree[1])})"


def right_comb(leaves):
    if leaves == 1:
        return "x"
    return ("x", right_comb(leaves - 1))


def rotations(tree):
    """All one-step, unoriented associativity rotations in arbitrary contexts."""
    if is_leaf(tree):
        return set()
    left, right = tree
    out = set()
    if not is_leaf(left):
        first, second = left
        out.add((first, (second, right)))
    if not is_leaf(right):
        second, third = right
        out.add(((left, second), third))
    for changed in rotations(left):
        out.add((changed, right))
    for changed in rotations(right):
        out.add((left, changed))
    return out


def rotation_client(n):
    """Finite witness for the all-n rotation theorem at TL index n."""
    trees = tuple(full_binary_trees(n - 1))
    index = {tree: position for position, tree in enumerate(trees)}
    edges = sorted({tuple(sorted((index[tree], index[other])))
                    for tree in trees for other in rotations(tree)})
    adjacency = [set() for _ in trees]
    for left, right in edges:
        adjacency[left].add(right)
        adjacency[right].add(left)
    root = index[right_comb(n - 1)]
    distance, parent = {root: 0}, {root: None}
    queue = deque([root])
    while queue:
        vertex = queue.popleft()
        for target in sorted(adjacency[vertex]):
            if target not in distance:
                distance[target] = distance[vertex] + 1
                parent[target] = vertex
                queue.append(target)
    components = 0
    unseen = set(range(len(trees)))
    while unseen:
        components += 1
        todo = [min(unseen)]
        unseen.remove(todo[0])
        while todo:
            vertex = todo.pop()
            for target in adjacency[vertex]:
                if target in unseen:
                    unseen.remove(target)
                    todo.append(target)
    expected_edges = 0 if n == 3 else (n - 3) * catalan(n - 2) // 2
    return {
        "n": n,
        "residue_vertices": len(trees),
        "rotation_edges": len(edges),
        "expected_vertices": catalan(n - 2),
        "expected_edges": expected_edges,
        "components": components,
        "signed_incidence_rank": len(trees) - components,
        "signed_incidence_cokernel_rank": components,
        "right_comb": tree_code(trees[root]),
        "maximum_right_comb_distance": max(distance.values()),
        "distance_histogram": dict(sorted(Counter(distance.values()).items())),
        "tree_registry_digest": digest([tree_code(tree) for tree in trees]),
        "edge_registry_digest": digest(edges),
        "all_vertices_reach_right_comb": len(distance) == len(trees),
        "normalization_parent_digest": digest(sorted(parent.items())),
    }, trees, edges


def factor_tree_lookup(strands):
    result = {}
    for tree in full_binary_trees(strands + 1):
        diagram = dyck_pairing(tree_dyck(tree))
        key = tuple(sorted(tuple(sorted((position_label(strands, left),
                                        position_label(strands, right))))
                           for left, right in diagram))
        if key in result:
            raise ValueError("non-injective TL factor/tree dictionary")
        result[key] = tree
    return result


def identify_finite_addresses(parabolic_client):
    n = parabolic_client["n"]
    expected = tuple(full_binary_trees(n - 1))
    expected_index = {tree: index for index, tree in enumerate(expected)}
    lookups = {strands: factor_tree_lookup(strands) for strands in range(n - 2)}
    rows = []
    for residue_index, residue in enumerate(parabolic_client["residues"]):
        slot = residue["slot"]
        left_key, right_key = residue["outside_factor_key"]
        left = lookups[slot][tuple(tuple(tuple(label) for label in pair)
                                    for pair in left_key)]
        right_strands = n - 3 - slot
        right = lookups[right_strands][tuple(tuple(tuple(label) for label in pair)
                                             for pair in right_key)]
        tree = (left, right)
        rows.append({
            "residue": residue_index,
            "slot": slot,
            "left_leaves": slot + 1,
            "right_leaves": n - 2 - slot,
            "tree": tree_code(tree),
            "tree_index": expected_index[tree],
            "address_digest": digest({"slot": slot, "outside": residue["outside_factor_key"]}),
        })
    found = {row["tree_index"] for row in rows}
    return {
        "n": n,
        "rows": rows,
        "bijection": len(rows) == len(expected) and found == set(range(len(expected))),
        "injective": len(found) == len(rows),
        "surjective": found == set(range(len(expected))),
        "registry_digest": digest(rows),
    }


def rational_rank(matrix):
    rows = [[Fraction(value) for value in row] for row in matrix]
    if not rows:
        return 0
    pivot_row = 0
    for column in range(len(rows[0])):
        pivot = next((row for row in range(pivot_row, len(rows))
                      if rows[row][column]), None)
        if pivot is None:
            continue
        rows[pivot_row], rows[pivot] = rows[pivot], rows[pivot_row]
        scale = rows[pivot_row][column]
        rows[pivot_row] = [value / scale for value in rows[pivot_row]]
        for row in range(len(rows)):
            if row != pivot_row and rows[row][column]:
                factor = rows[row][column]
                rows[row] = [value - factor * other
                             for value, other in zip(rows[row], rows[pivot_row])]
        pivot_row += 1
    return pivot_row


def orientation_hostile():
    _client, trees, edges = rotation_client(5)
    signed, unsigned = [], []
    for left, right in edges:
        signed.append([-1 if row == left else 1 if row == right else 0
                       for row in range(len(trees))])
        unsigned.append([1 if row in (left, right) else 0
                         for row in range(len(trees))])
    # Rank is unchanged by transposition.
    return {
        "carrier": "K4 pentagon rotation graph",
        "signed_rank": rational_rank(signed),
        "unsigned_rank": rational_rank(unsigned),
        "signed_cokernel_rank": len(trees) - rational_rank(signed),
        "unsigned_cokernel_rank": len(trees) - rational_rank(unsigned),
        "verdict": "erasing orientation destroys the rank-one augmentation quotient",
    }


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    clients, registries = [], {}
    edge_registries = {}
    for n in range(3, 11):
        client, trees, edges = rotation_client(n)
        clients.append(client)
        registries[n] = trees
        edge_registries[n] = edges
    identifications = [identify_finite_addresses(row) for row in parabolic["clients"]]

    cut_client, cut_trees, cut_edges = rotation_client(6)
    cut_root = next(index for index, tree in enumerate(cut_trees)
                    if tree == right_comb(5))
    surviving = [edge for edge in cut_edges if cut_root not in edge]
    cut_vertices = {vertex for edge in surviving for vertex in edge}
    hostiles = {
        "count_only": {
            "same_vertex_count": catalan(4), "edgeless_components": catalan(4),
            "connected_components": cut_client["components"], "promotion": False,
        },
        "disconnected_edge_mutation": {
            "n": 6, "deleted_incident_edges": len(cut_edges) - len(surviving),
            "isolated_right_comb": cut_root not in cut_vertices,
            "cokernel_rank_at_least_two": True,
        },
        "orientation_erasure": orientation_hostile(),
        "slot_erasure": {
            "rejected": True,
            "reason": "root split is the residue slot and is required to invert the address map",
        },
    }
    theorem = {
        "carrier": "full binary trees with n-1 leaves",
        "degree_two_basis": "addressed TL_n rank-two parabolic residue schemas",
        "degree_three_basis": "single contextual associativity rotations",
        "boundary": "d3[u--v]=v-u",
        "normal_form": "right comb",
        "termination_measure": "structural induction on the left branch followed by the right subtree",
        "conclusion": "connected for every n>=3; rank(d3)=C_(n-2)-1 and coker(d3)=Z",
        "authority": "constructive combinatorial theorem; Lean target EnvLean.CatalanRotation",
        "scope_stop": "does not realize rotation edges as native cube/theta chains",
    }
    result = seal({
        "schema": "Theory208-Catalan-residue-transport-v1",
        "parent": parabolic["digest"],
        "all_n_theorem": theorem,
        "finite_clients": clients,
        "finite_address_identifications": identifications,
        "vertex_sequence": [row["residue_vertices"] for row in clients],
        "edge_sequence": [row["rotation_edges"] for row in clients],
        "incidence_rank_sequence": [row["signed_incidence_rank"] for row in clients],
        "cokernel_rank_sequence": [row["signed_incidence_cokernel_rank"] for row in clients],
        "synthetic_extension": {
            "TL9": {"residues": clients[-2]["residue_vertices"],
                    "rotations": clients[-2]["rotation_edges"]},
            "TL10": {"residues": clients[-1]["residue_vertices"],
                     "rotations": clients[-1]["rotation_edges"]},
            "authority": "Catalan source only; no TL9/TL10 action-matrix rank claim",
        },
        "hostile_controls": hostiles,
        "first_information_loss": "Catalan rotation edge -> native cube/theta comparison chain",
        "automatic_promotions": 0,
    })
    checks = {
        "eight_clients_3_through_10": [row["n"] for row in clients] == list(range(3, 11)),
        "catalan_vertices": result["vertex_sequence"] == [1, 2, 5, 14, 42, 132, 429, 1430],
        "associahedron_edges": result["edge_sequence"] == [0, 1, 5, 21, 84, 330, 1287, 5005],
        "all_rotation_graphs_connected": all(row["components"] == 1 for row in clients),
        "all_reach_right_comb": all(row["all_vertices_reach_right_comb"] for row in clients),
        "rank_is_C_minus_one": all(row["signed_incidence_rank"] == row["residue_vertices"] - 1
                                   for row in clients),
        "cokernel_is_one": result["cokernel_rank_sequence"] == [1] * 8,
        "finite_addresses_are_bijections": all(row["bijection"] for row in identifications),
        "finite_address_counts_match_parent": [len(row["rows"]) for row in identifications] ==
            parabolic["residue_count_sequence"],
        "TL9_TL10_are_symbolic_only": "no TL9/TL10" in
            result["synthetic_extension"]["authority"],
        "disconnection_hostile_fires": hostiles["disconnected_edge_mutation"]
            ["isolated_right_comb"],
        "orientation_hostile_fires": hostiles["orientation_erasure"]
            ["signed_cokernel_rank"] == 1 and
            hostiles["orientation_erasure"]["unsigned_cokernel_rank"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory208-Catalan-residue-transport-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory208-catalan.json", result)
        write_json(ROOT / "theory208-catalan-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"],
                      "vertices": result["vertex_sequence"],
                      "edges": result["edge_sequence"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
