#!/usr/bin/env python3
"""Even-block noncrossing partitions and the exact ternary-tree/2-Dyck bridge."""
from __future__ import annotations

import argparse
import json
from functools import lru_cache

from theory218_fuss import LEAF, serial_tree, ternary_trees
from theory221_common import ROOT, finalize_panel, load, seal, write_json


def canonical(blocks):
    return tuple(sorted((tuple(sorted(block)) for block in blocks if block),
                        key=lambda block: block[0]))


def has_crossing(partition):
    owner = {point: index for index, block in enumerate(partition) for point in block}
    size = sum(map(len, partition))
    return any(owner[a] == owner[c] and owner[b] == owner[d] and owner[a] != owner[b]
               for a in range(size) for b in range(a + 1, size)
               for c in range(b + 1, size) for d in range(c + 1, size))


@lru_cache(maxsize=None)
def set_partitions(size):
    rows = []

    def visit(point, blocks):
        if point == size:
            rows.append(canonical(blocks)); return
        for index in range(len(blocks)):
            blocks[index].append(point); visit(point + 1, blocks); blocks[index].pop()
        blocks.append([point]); visit(point + 1, blocks); blocks.pop()

    visit(0, [])
    return tuple(rows)


@lru_cache(maxsize=None)
def even_noncrossing_partitions(n):
    if n == 0:
        return ((),)
    return tuple(partition for partition in set_partitions(2 * n)
                 if all(len(block) % 2 == 0 for block in partition)
                 and not has_crossing(partition))


def partition_profile(partition):
    size = sum(map(len, partition))
    opened = {min(block): len(block) // 2 for block in partition}
    return tuple(opened.get(point, 0) for point in range(size))


def profile_word(profile):
    return tuple(step for opened in profile for step in ((2,) * opened + (-1,)))


def profile_to_partition(profile):
    """Unique stack reconstruction from block half-sizes at their minima."""
    stack = []
    blocks = []
    for point, half_size in enumerate(profile):
        if half_size:
            block = [point]
            blocks.append(block)
            stack.append([block, 2 * half_size - 1])
        else:
            if not stack:
                raise ValueError("profile underflow")
            stack[-1][0].append(point); stack[-1][1] -= 1
            if stack[-1][1] == 0:
                stack.pop()
    if stack:
        raise ValueError("unfinished profile")
    return canonical(blocks)


def tree_full_word(tree):
    if tree is LEAF:
        return (-1,)
    return (2,) + tuple(step for child in tree for step in tree_full_word(child))


def tree_word(tree):
    full = tree_full_word(tree)
    if full[-1] != -1:
        raise ValueError("full ternary word must end in a leaf")
    return full[:-1]


def word_profile(word):
    profile = []
    opens = 0
    for step in word:
        if step == 2:
            opens += 1
        elif step == -1:
            profile.append(opens); opens = 0
        else:
            raise ValueError("not a 2-Dyck step")
    if opens:
        raise ValueError("word does not end at an encoded boundary point")
    return tuple(profile)


def parse_full_word(word, index=0):
    if index >= len(word):
        raise ValueError("truncated ternary word")
    if word[index] == -1:
        return LEAF, index + 1
    if word[index] != 2:
        raise ValueError("invalid ternary word")
    children = []
    stop = index + 1
    for _ in range(3):
        child, stop = parse_full_word(word, stop); children.append(child)
    return tuple(children), stop


def word_to_tree(word):
    tree, stop = parse_full_word(tuple(word) + (-1,))
    if stop != len(word) + 1:
        raise ValueError("trailing ternary word")
    return tree


def tree_to_partition(tree):
    return profile_to_partition(word_profile(tree_word(tree)))


def partition_to_tree(partition):
    return word_to_tree(profile_word(partition_profile(partition)))


def splice_at_leaf(source, leaf_index, inserted):
    """2-Dyck substitution: replace an addressed leaf step by a full inserted word."""
    full = list(tree_full_word(partition_to_tree(source)))
    leaves = [index for index, step in enumerate(full) if step == -1]
    if not 0 <= leaf_index < len(leaves):
        raise IndexError(leaf_index)
    place = leaves[leaf_index]
    composite = tuple(full[:place]) + tree_full_word(partition_to_tree(inserted)) + tuple(full[place + 1:])
    return tree_to_partition(parse_full_word(composite)[0])


def build(write=False):
    parent = load("theory220-fuss-fold.json")
    counts = [len(even_noncrossing_partitions(n)) for n in range(6)]
    tree_failures = []; partition_failures = []; dyck_failures = []
    packets = []
    for n in range(6):
        partitions = even_noncrossing_partitions(n)
        trees = ternary_trees(n)
        for tree in trees:
            partition = tree_to_partition(tree)
            if partition not in partitions or partition_to_tree(partition) != tree:
                tree_failures.append((n, serial_tree(tree)))
            word = tree_word(tree); height = 0
            for step in word:
                height += step
                if height < 0:
                    dyck_failures.append((n, serial_tree(tree), word)); break
            if height != 0:
                dyck_failures.append((n, serial_tree(tree), word))
        for partition in partitions:
            if tree_to_partition(partition_to_tree(partition)) != partition:
                partition_failures.append((n, partition))
        for partition in partitions[:min(4, len(partitions))]:
            packets.append({"n": n, "partition": partition,
                            "profile": partition_profile(partition),
                            "word": profile_word(partition_profile(partition)),
                            "tree": serial_tree(partition_to_tree(partition))})

    splice_checks = 0; splice_failures = []
    for a in range(4):
        for b in range(4 - a):
            for source in even_noncrossing_partitions(a):
                for inserted in even_noncrossing_partitions(b):
                    source_tree = partition_to_tree(source)
                    for leaf in range(2 * a + 1):
                        splice_checks += 1
                        actual = splice_at_leaf(source, leaf, inserted)
                        # The profile substitution is checked by round-trip through the exact tree parser.
                        if partition_to_tree(actual) not in ternary_trees(a + b):
                            splice_failures.append((a, b, leaf))
    result = seal({
        "schema": "Theory221-even-noncrossing-Fuss-carrier-v1",
        "parent": parent["digest"],
        "carrier": "noncrossing partitions of [2n] with every block even",
        "counts_n0_to_n5": counts,
        "bijection": {
            "tree_to_path": "preorder: internal=+2, leaf=-1, omit final leaf",
            "path_to_profile": "number of consecutive +2 steps before each -1",
            "profile_to_partition": "open a block of size 2r at profile entry r; close by stack",
            "checked_trees": sum(len(ternary_trees(n)) for n in range(6)),
            "tree_failures": tree_failures,
            "partition_failures": partition_failures,
            "dyck_failures": dyck_failures,
        },
        "transported_operad": {
            "operation": "substitute the inserted full 2-Dyck word at an addressed leaf step",
            "checks": splice_checks, "failures": splice_failures,
            "scope": "rooted nonsymmetric ternary insertion, not a full planar-tangle action",
        },
        "sample_packets": packets,
        "constructed_ports": ["EvenNoncrossingFussCarrier", "TwoDyckProfile",
                              "ExactFussBijection", "ProfileSpliceAction"],
        "authority": "explicit mutually inverse algorithms, exhaustive through n=5",
        "automatic_promotions": 0,
    })
    checks = {
        "Fuss_prefix_exact": counts == [1, 1, 3, 12, 55, 273],
        "all_345_trees_checked": result["bijection"]["checked_trees"] == 345,
        "tree_partition_bijection_exact": not tree_failures and not partition_failures,
        "all_words_are_2_Dyck": not dyck_failures,
        "profile_splice_nonempty": splice_checks > 100 and not splice_failures,
        "planar_action_not_claimed": "not a full" in result["transported_operad"]["scope"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-even-noncrossing-Fuss-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-fuss-partition.json", result)
        write_json(ROOT / "theory221-fuss-partition-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "counts": result["counts_n0_to_n5"],
                      "splice_checks": result["transported_operad"]["checks"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
