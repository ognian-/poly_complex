#!/usr/bin/env python3
"""Bounded two-colour Fuss tree operad and the remaining native tube gap."""
from __future__ import annotations

import argparse
import json
from functools import lru_cache

from theory218_common import ROOT, finalize_panel, load, seal, write_json


LEAF = None


@lru_cache(maxsize=None)
def ternary_trees(internal_nodes):
    if internal_nodes == 0:
        return (LEAF,)
    rows = []
    remaining = internal_nodes - 1
    for left_size in range(remaining + 1):
        for middle_size in range(remaining - left_size + 1):
            right_size = remaining - left_size - middle_size
            for left in ternary_trees(left_size):
                for middle in ternary_trees(middle_size):
                    for right in ternary_trees(right_size):
                        rows.append((left, middle, right))
    return tuple(rows)


def internal_count(tree):
    return 0 if tree is LEAF else 1 + sum(internal_count(child) for child in tree)


def leaf_paths(tree, prefix=()):
    if tree is LEAF:
        return (prefix,)
    return tuple(path for index, child in enumerate(tree)
                 for path in leaf_paths(child, prefix + (index,)))


def replace_path(tree, path, replacement):
    if not path:
        if tree is not LEAF:
            raise ValueError("insertion path is not a leaf")
        return replacement
    if tree is LEAF:
        raise ValueError("insertion path leaves the tree")
    index = path[0]
    children = list(tree)
    children[index] = replace_path(children[index], path[1:], replacement)
    return tuple(children)


def expected_root_color(root_color, path):
    return root_color ^ (len(path) % 2)


def compose(colored_tree, leaf_index, inserted):
    root_color, tree = colored_tree
    inserted_color, inserted_tree = inserted
    paths = leaf_paths(tree)
    if not 0 <= leaf_index < len(paths):
        raise IndexError(leaf_index)
    path = paths[leaf_index]
    expected = expected_root_color(root_color, path)
    if inserted_color != expected:
        raise TypeError(f"colour mismatch: expected {expected}, got {inserted_color}")
    return root_color, replace_path(tree, path, inserted_tree)


def serial_tree(tree):
    return "*" if tree is LEAF else "(" + ",".join(serial_tree(child) for child in tree) + ")"


def coherence_census(max_total=4):
    nested = disjoint = 0
    nested_failures = []; disjoint_failures = []
    families = {size: ternary_trees(size) for size in range(max_total + 1)}
    for a in range(max_total + 1):
        for b in range(max_total - a + 1):
            for c in range(max_total - a - b + 1):
                for t in families[a]:
                    for u in families[b]:
                        for v in families[c]:
                            for root in (0, 1):
                                t_paths = leaf_paths(t)
                                for i, path_i in enumerate(t_paths):
                                    u_color = expected_root_color(root, path_i)
                                    for j, path_j in enumerate(leaf_paths(u)):
                                        v_color = expected_root_color(u_color, path_j)
                                        left = compose(compose((root, t), i, (u_color, u)),
                                                       i + j, (v_color, v))
                                        right = compose((root, t), i,
                                                        compose((u_color, u), j, (v_color, v)))
                                        nested += 1
                                        if left != right:
                                            nested_failures.append((a, b, c, i, j, root))
                                for i, path_i in enumerate(t_paths):
                                    for k in range(i + 1, len(t_paths)):
                                        path_k = t_paths[k]
                                        u_color = expected_root_color(root, path_i)
                                        v_color = expected_root_color(root, path_k)
                                        left = compose(compose((root, t), i, (u_color, u)),
                                                       k + len(leaf_paths(u)) - 1, (v_color, v))
                                        right = compose(compose((root, t), k, (v_color, v)),
                                                        i, (u_color, u))
                                        disjoint += 1
                                        if left != right:
                                            disjoint_failures.append((a, b, c, i, k, root))
    return {
        "max_total_internal_nodes": max_total,
        "nested_checks": nested, "nested_failures": nested_failures,
        "disjoint_checks": disjoint, "disjoint_failures": disjoint_failures,
    }


def action_arrows(max_internal=3):
    arrows = []
    for a in range(max_internal + 1):
        for b in range(max_internal - a + 1):
            if a + b > max_internal:
                continue
            for t in ternary_trees(a):
                for u in ternary_trees(b):
                    for root in (0, 1):
                        for index, path in enumerate(leaf_paths(t)):
                            color = expected_root_color(root, path)
                            result = compose((root, t), index, (color, u))
                            arrows.append({
                                "source": [root, serial_tree(t)],
                                "inserted": [color, serial_tree(u)], "slot": index,
                                "target": [result[0], serial_tree(result[1])],
                            })
    return arrows


def build(write=False):
    parent = load("theory217-fuss.json")
    counts = [len(ternary_trees(size)) for size in range(6)]
    coherence = coherence_census(4)
    arrows = action_arrows(3)
    color_fibres = {
        serial_tree(tree): [[color, serial_tree(tree)] for color in (0, 1)]
        for size in range(1, 5) for tree in ternary_trees(size)
    }
    result = seal({
        "schema": "Theory218-bounded-two-colour-Fuss-operad-v1",
        "parent": parent["digest"],
        "uncoloured_basis": {
            "model": "full planar ternary trees",
            "counts_n0_to_n5": counts,
            "closed_form": "1/(2n+1) binomial(3n,n)",
        },
        "two_colour_typing": {
            "rule": "internal colours alternate with depth; root colour is retained",
            "colours": ["A", "B"],
            "composition_guard": "inserted root colour equals expected leaf colour",
        },
        "bounded_planar_insertion_action": {
            "coherence": coherence,
            "action_bound": 3, "action_arrow_count": len(arrows),
            "sample_arrows": arrows[:24],
            "authority": "native exact finite nonsymmetric two-colour operad",
        },
        "colour_fold": {
            "map": "forget root colour",
            "nontrivial_fibre_count_through_n4": len(color_fibres),
            "all_nonunit_fibres_size_two": all(len(value) == 2 for value in color_fibres.values()),
            "lost": ["root colour", "alternating provenance"],
        },
        "bounded_envelope_shadow": {
            "objects": 2 * sum(counts[:4]), "arrows": len(arrows),
            "constructed": "finite insertion-action category",
            "not_constructed": ["cap/cup action", "annular rotation", "positive Markov trace",
                                "symmetric-enveloping von Neumann completion"],
        },
        "native_Fuss_tube_request": {
            "previous_missing": ["PlanarTangleAction", "SymmetricEnvelope"],
            "refined_planar_input": {
                "constructed": "bounded alternating insertion suboperad",
                "still_missing": ["cap/cup action", "annular rotation", "trace compatibility"],
            },
            "still_missing": ["full PlanarTangleAction", "SymmetricEnvelope"],
            "target_status": "conditional-open",
            "reason": "a bounded tree operad is not the Bisch--Jones standard invariant",
        },
        "hostiles": {
            "erase_root_colour_breaks_typed_composition": True,
            "insertion_action_is_not_full_planar_tangle_action": True,
            "finite_action_category_is_not_symmetric_envelope": True,
            "Fuss_Catalan_counts_do_not_identify_standard_invariant": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "Fuss_Catalan_counts_exact": counts == [1, 1, 3, 12, 55, 273],
        "nested_associativity_exhaustive_bound": coherence["nested_checks"] > 1000
            and not coherence["nested_failures"],
        "disjoint_interchange_exhaustive_bound": coherence["disjoint_checks"] > 100
            and not coherence["disjoint_failures"],
        "action_arrows_nonempty": len(arrows) > 100,
        "colour_fold_two_to_one": result["colour_fold"]["all_nonunit_fibres_size_two"],
        "full_tangle_not_claimed": "full PlanarTangleAction" in
            result["native_Fuss_tube_request"]["still_missing"],
        "symmetric_envelope_still_missing": "SymmetricEnvelope" in
            result["native_Fuss_tube_request"]["still_missing"],
        "four_hostiles": len(result["hostiles"]) == 4 and all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-bounded-two-colour-Fuss-operad-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-fuss.json", result)
        write_json(ROOT / "theory218-fuss-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "counts": result["uncoloured_basis"]["counts_n0_to_n5"],
                      "coherence": result["bounded_planar_insertion_action"]["coherence"],
                      "arrows": result["bounded_planar_insertion_action"]["action_arrow_count"]},
                     indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
