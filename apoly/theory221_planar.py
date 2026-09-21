#!/usr/bin/env python3
"""Bounded dihedral, cup/cap, tensor, and root-cut structure on the Fuss partition carrier."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory221_common import ROOT, finalize_panel, load, seal, write_json
from theory221_fuss_partition import (canonical, even_noncrossing_partitions,
                                      has_crossing, partition_to_tree,
                                      tree_to_partition)


def rotate(partition, shift):
    size = sum(map(len, partition))
    if not size:
        return partition
    return canonical(tuple((point + shift) % size for point in block) for block in partition)


def reflect(partition):
    size = sum(map(len, partition))
    return canonical(tuple(size - 1 - point for point in block) for block in partition)


def cup(partition, slot):
    size = sum(map(len, partition))
    if not 0 <= slot <= size:
        raise IndexError(slot)
    shifted = [tuple(point + 2 if point >= slot else point for point in block)
               for block in partition]
    return canonical(shifted + [(slot, slot + 1)])


def cap(partition, slot):
    """Contract adjacent points; merging two incident blocks keeps even parity."""
    size = sum(map(len, partition))
    if not 0 <= slot < size - 1:
        raise IndexError(slot)
    left = next(block for block in partition if slot in block)
    right = next(block for block in partition if slot + 1 in block)
    remaining = [set(block) for block in partition if block not in (left, right)]
    loop = 0
    if left == right:
        block = set(left) - {slot, slot + 1}
        if block:
            remaining.append(block)
        else:
            loop = 1
    else:
        remaining.append((set(left) - {slot}) | (set(right) - {slot + 1}))
    def lower(point):
        return point - 2 if point > slot + 1 else point
    return canonical(tuple(lower(point) for point in block) for block in remaining), loop


def tensor(left, right):
    shift = sum(map(len, left))
    return canonical(tuple(left) + tuple(tuple(point + shift for point in block) for block in right))


def orbit(partition):
    size = sum(map(len, partition))
    return tuple(sorted({rotate(partition, shift) for shift in range(max(1, size))}))


def build(write=False):
    parent = load("theory221-fuss-partition.json")
    rotation_checks = reflection_checks = cup_checks = cap_checks = tensor_checks = 0
    failures = {"rotation": [], "reflection": [], "cup": [], "cap": [], "tensor": []}
    orbit_profiles = {}
    for n in range(6):
        family = even_noncrossing_partitions(n); lookup = set(family)
        profile = Counter()
        for partition in family:
            for shift in range(max(1, 2 * n)):
                rotation_checks += 1
                if rotate(partition, shift) not in lookup:
                    failures["rotation"].append((n, partition, shift))
            reflection_checks += 1
            if reflect(partition) not in lookup or reflect(reflect(partition)) != partition:
                failures["reflection"].append((n, partition))
            profile[len(orbit(partition))] += 1
            if n < 5:
                for slot in range(2 * n + 1):
                    cup_checks += 1; lifted = cup(partition, slot)
                    lowered, loop = cap(lifted, slot)
                    if (lifted not in set(even_noncrossing_partitions(n + 1)) or
                            lowered != partition or loop != 1):
                        failures["cup"].append((n, partition, slot))
            if n:
                for slot in range(2 * n - 1):
                    cap_checks += 1; lowered, _loop = cap(partition, slot)
                    if (lowered not in set(even_noncrossing_partitions(n - 1)) or
                            has_crossing(lowered)):
                        failures["cap"].append((n, partition, slot))
        orbit_profiles[str(n)] = {str(key): value for key, value in sorted(profile.items())}
    for a in range(4):
        for b in range(4 - a):
            lookup = set(even_noncrossing_partitions(a + b))
            for left in even_noncrossing_partitions(a):
                for right in even_noncrossing_partitions(b):
                    tensor_checks += 1
                    if tensor(left, right) not in lookup:
                        failures["tensor"].append((a, b, left, right))

    # Dihedral structure transports through the exact bijection, but changing the
    # root cut is extra data relative to the original rooted tree syntax.
    transported_rotation_checks = 0; root_cut_changes = 0
    for n in range(1, 6):
        for partition in even_noncrossing_partitions(n):
            source = partition_to_tree(partition)
            for shift in range(2 * n):
                transported_rotation_checks += 1
                target = partition_to_tree(rotate(tree_to_partition(source), shift))
                if target != source:
                    root_cut_changes += 1
    result = seal({
        "schema": "Theory221-bounded-Fuss-partition-planar-generators-v1",
        "parent": parent["digest"],
        "carrier": parent["carrier"],
        "dihedral": {"rotation_checks": rotation_checks,
                     "reflection_checks": reflection_checks,
                     "orbit_profiles": orbit_profiles,
                     "failures": failures["rotation"] + failures["reflection"]},
        "cap_cup": {"cup_roundtrip_checks": cup_checks,
                    "arbitrary_cap_checks": cap_checks,
                    "failures": failures["cup"] + failures["cap"],
                    "law": "cap_i(cup_i(P))=(P, one closed loop); distinct incident blocks merge"},
        "tensor": {"checks": tensor_checks, "failures": failures["tensor"],
                   "law": "ordered disjoint union with boundary shift"},
        "root_cut_residual": {
            "transported_rotation_checks": transported_rotation_checks,
            "nontrivial_root_cut_changes": root_cut_changes,
            "meaning": "cyclic partition rotation induces a ternary-tree action only after the boundary root cut is transported",
        },
        "constructed_ports": ["FussDihedralAction", "FussCapCupAction",
                              "FussTensorAction", "RootCutResidual"],
        "receiver_status": "bounded one-boundary planar-generator receiver",
        "not_constructed": ["shaded multi-input planar tangle action", "Markov modulus law",
                            "positive all-degree trace", "symmetric enveloping inclusion"],
        "authority": "exhaustive exact finite theorem through n=5",
        "automatic_promotions": 0,
    })
    checks = {
        "dihedral_closed": rotation_checks > 1000 and reflection_checks == 345
            and not result["dihedral"]["failures"],
        "cup_roundtrip_exact": cup_checks > 500 and not failures["cup"],
        "arbitrary_cap_closed": cap_checks > 1000 and not failures["cap"],
        "tensor_closed": tensor_checks >= 40 and not failures["tensor"],
        "root_cut_residual_nontrivial": root_cut_changes > 0,
        "full_planar_action_not_claimed": len(result["not_constructed"]) == 4,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory221-Fuss-planar-generators-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory221-planar.json", result)
        write_json(ROOT / "theory221-planar-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "dihedral": result["dihedral"],
                      "root_cut": result["root_cut_residual"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
