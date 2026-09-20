#!/usr/bin/env python3
"""Residual-complete fold between ternary Fuss trees and Catalan pairings."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from functools import lru_cache

from theory218_fuss import (LEAF, internal_count, leaf_paths, replace_path,
                            serial_tree, ternary_trees)
from theory219_planar import noncrossing_matchings, normalize
from theory220_common import ROOT, finalize_panel, load, seal, write_json


@lru_cache(maxsize=None)
def binary_trees(internal_nodes):
    if internal_nodes == 0:
        return (LEAF,)
    rows = []
    for left_size in range(internal_nodes):
        right_size = internal_nodes - 1 - left_size
        for left in binary_trees(left_size):
            for right in binary_trees(right_size):
                rows.append((left, right))
    return tuple(rows)


def binary_internal_count(tree):
    return 0 if tree is LEAF else 1 + binary_internal_count(tree[0]) + binary_internal_count(tree[1])


def binary_leaf_paths(tree, prefix=()):
    if tree is LEAF:
        return (prefix,)
    return tuple(binary_leaf_paths(tree[0], prefix + (0,))
                 + binary_leaf_paths(tree[1], prefix + (1,)))


def binary_replace(tree, path, replacement):
    if not path:
        if tree is not LEAF:
            raise ValueError("binary insertion path is not a leaf")
        return replacement
    if tree is LEAF:
        raise ValueError("binary path leaves tree")
    children = list(tree)
    children[path[0]] = binary_replace(children[path[0]], path[1:], replacement)
    return tuple(children)


def binary_serial(tree):
    return "*" if tree is LEAF else "(" + binary_serial(tree[0]) + "," + binary_serial(tree[1]) + ")"


def binary_to_dyck(tree):
    return "" if tree is LEAF else "(" + binary_to_dyck(tree[0]) + ")" + binary_to_dyck(tree[1])


def parse_dyck(word, index=0):
    if index >= len(word) or word[index] == ")":
        return LEAF, index
    if word[index] != "(":
        raise ValueError("non-Dyck symbol")
    left, stop = parse_dyck(word, index + 1)
    if stop >= len(word) or word[stop] != ")":
        raise ValueError("unbalanced Dyck word")
    right, end = parse_dyck(word, stop + 1)
    return (left, right), end


def dyck_to_binary(word):
    tree, end = parse_dyck(word)
    if end != len(word):
        raise ValueError("trailing Dyck input")
    return tree


def matching_to_dyck(matching):
    right_endpoints = {right for _left, right in matching}
    return "".join(")" if index in right_endpoints else "("
                   for index in range(2 * len(matching)))


def dyck_to_matching(word):
    stack, pairs = [], []
    for index, symbol in enumerate(word):
        if symbol == "(":
            stack.append(index)
        elif symbol == ")" and stack:
            pairs.append((stack.pop(), index))
        else:
            raise ValueError("invalid Dyck word")
    if stack:
        raise ValueError("unbalanced Dyck word")
    return normalize(pairs)


def pairing_to_binary(matching):
    return dyck_to_binary(matching_to_dyck(matching))


def binary_to_pairing(tree):
    return dyck_to_matching(binary_to_dyck(tree))


def middle_frozen_section(tree):
    if tree is LEAF:
        return LEAF
    return (middle_frozen_section(tree[0]), LEAF, middle_frozen_section(tree[1]))


def fold_with_residual(tree, address=()):
    if tree is LEAF:
        return LEAF, {}
    left, middle, right = tree
    left_skeleton, left_residual = fold_with_residual(left, address + (0,))
    right_skeleton, right_residual = fold_with_residual(right, address + (1,))
    residual = {address: middle, **left_residual, **right_residual}
    return (left_skeleton, right_skeleton), residual


def reconstruct(skeleton, residual, address=()):
    if skeleton is LEAF:
        return LEAF
    if address not in residual:
        raise ValueError("missing addressed middle residual")
    return (reconstruct(skeleton[0], residual, address + (0,)),
            residual[address],
            reconstruct(skeleton[1], residual, address + (1,)))


def serial_residual(residual):
    return [{"address": "".join(map(str, address)) or "root",
             "middle_subtree": serial_tree(tree),
             "middle_internal_nodes": internal_count(tree)}
            for address, tree in sorted(residual.items())]


def build(write=False):
    fuss = load("theory218-fuss.json"); planar = load("theory219-planar.json")
    catalan = [len(binary_trees(n)) for n in range(6)]
    pairing_failures = []; section_failures = []; reconstruction_failures = []
    fibre = defaultdict(list); packets = []
    for n in range(6):
        for pairing in noncrossing_matchings(n):
            binary = pairing_to_binary(pairing)
            if binary_to_pairing(binary) != pairing:
                pairing_failures.append((n, pairing))
            lifted = middle_frozen_section(binary)
            folded, residual = fold_with_residual(lifted)
            if folded != binary or reconstruct(folded, residual) != lifted:
                section_failures.append((n, pairing))
        for tree in ternary_trees(n):
            skeleton, residual = fold_with_residual(tree)
            recovered = reconstruct(skeleton, residual)
            if recovered != tree:
                reconstruction_failures.append((n, serial_tree(tree)))
            key = (n, binary_serial(skeleton))
            fibre[key].append(serial_tree(tree))
            packets.append({
                "ternary_size": n, "ternary": serial_tree(tree),
                "binary_skeleton_size": binary_internal_count(skeleton),
                "binary_skeleton": binary_serial(skeleton),
                "pairing": [list(pair) for pair in binary_to_pairing(skeleton)],
                "residual": serial_residual(residual),
            })
    fibre_histogram = Counter(len(rows) for rows in fibre.values())
    collision = next(({"size": size, "skeleton": skeleton, "preimages": rows}
                      for (size, skeleton), rows in sorted(fibre.items()) if len(rows) > 1), None)

    section_graft_checks = 0; section_graft_failures = []
    full_fold_checks = 0; full_fold_failures = []; middle_slot_checks = 0
    for a in range(5):
        for b in range(5 - a):
            for source in binary_trees(a):
                for inserted in binary_trees(b):
                    for path in binary_leaf_paths(source):
                        section_graft_checks += 1
                        lhs = middle_frozen_section(binary_replace(source, path, inserted))
                        ternary_path = tuple(0 if step == 0 else 2 for step in path)
                        rhs = replace_path(middle_frozen_section(source), ternary_path,
                                           middle_frozen_section(inserted))
                        if lhs != rhs:
                            section_graft_failures.append((a, b, path))
            for source in ternary_trees(a):
                source_skeleton, _ = fold_with_residual(source)
                for inserted in ternary_trees(b):
                    inserted_skeleton, _ = fold_with_residual(inserted)
                    for path in leaf_paths(source):
                        full_fold_checks += 1
                        composed = replace_path(source, path, inserted)
                        actual, _ = fold_with_residual(composed)
                        if 1 in path:
                            middle_slot_checks += 1
                            expected = source_skeleton
                        else:
                            binary_path = tuple(0 if step == 0 else 1 for step in path)
                            expected = binary_replace(source_skeleton, binary_path,
                                                      inserted_skeleton)
                        if actual != expected:
                            full_fold_failures.append((a, b, path))

    result = seal({
        "schema": "Theory220-residual-complete-Fuss-Catalan-fold-v1",
        "parents": {"Fuss": fuss["digest"], "pairing": planar["digest"]},
        "carriers": {
            "source": "root-coloured full planar ternary trees",
            "folded": "rooted noncrossing pairing / full binary-tree skeleton",
            "residual": "addressed middle ternary subtree at every binary node",
            "colour": "root colour is carried unchanged as a separate typed field",
        },
        "counts": {
            "Catalan_n0_to_n5": catalan,
            "Fuss_n0_to_n5": [len(ternary_trees(n)) for n in range(6)],
            "checked_ternary_trees": len(packets),
            "bare_fold_fibre_histogram": {str(key): value for key, value in sorted(fibre_histogram.items())},
        },
        "pairing_binary_bijection_failures": pairing_failures,
        "middle_frozen_section_failures": section_failures,
        "residual_reconstruction_failures": reconstruction_failures,
        "first_bare_fold_collision": collision,
        "section_grafting": {
            "checks": section_graft_checks, "failures": section_graft_failures,
            "law": "middleFrozen(B o_p C) = middleFrozen(B) o_(0/2 p) middleFrozen(C)",
        },
        "full_fold_grafting": {
            "checks": full_fold_checks, "middle_slot_checks": middle_slot_checks,
            "failures": full_fold_failures,
            "law": "left/right grafts descend to the skeleton; middle grafts alter only the residual",
        },
        "theorem": {
            "residual_complete_fold": "reconstruct(fold(T), middleResidual(T)) = T",
            "section": "fold(middleFrozen(B)) = B",
            "information_loss": "the bare fold first becomes noninjective at ternary size three",
            "planar_scope": "the section preserves rooted active grafting, not the full ternary or annular action",
        },
        "constructed_ports": ["ResidualCompleteFussFold", "MiddleFrozenFussSection",
                              "RestrictedFussAction"],
        "remaining_native_inputs": ["FullFussPlanarTangleAction", "PositiveNormalTrace",
                                    "VonNeumannCompletion", "StandardInvariantComparison"],
        "sample_packets": packets[:24],
        "authority": "exhaustive finite theorem through five internal nodes plus structural recursion",
        "automatic_promotions": 0,
    })
    checks = {
        "Catalan_counts_exact": catalan == [1, 1, 2, 5, 14, 42],
        "pairing_binary_bijection_exact": not pairing_failures,
        "middle_frozen_section_exact": not section_failures,
        "all_345_ternary_trees_reconstruct": len(packets) == 345 and not reconstruction_failures,
        "bare_fold_collision_exhibited": collision is not None and collision["size"] == 3,
        "section_grafting_exhaustive": section_graft_checks > 100 and not section_graft_failures,
        "full_fold_grafting_exhaustive": full_fold_checks == 861 and not full_fold_failures,
        "middle_slots_go_to_residual": middle_slot_checks > 0,
        "full_native_completion_not_claimed": len(result["remaining_native_inputs"]) == 4,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory220-residual-complete-Fuss-Catalan-fold-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory220-fuss-fold.json", result)
        write_json(ROOT / "theory220-fuss-fold-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "counts": result["counts"],
                      "collision": result["first_bare_fold_collision"],
                      "section_grafts": result["section_grafting"]["checks"],
                      "full_grafts": result["full_fold_grafting"]["checks"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
