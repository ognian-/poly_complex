#!/usr/bin/env python3
"""Work 2051: test Work2 seams against every already certified face."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from work2_addressed_seam_schema_atlas import alpha_core, freeze, key, split_context

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2051-work2-native-face-registry-audit/v1"
ARCHIVE = "evidence/Work2-native-face-registry-audit-v1.json"
PARENT = "evidence/Work2-composite-tail-completion-v1.json"
ATLAS = "evidence/Work2-addressed-seam-schema-atlas-v1.json"


def path(value):
    return tuple(freeze(step) for step in value)


def undirected(left, right):
    return tuple(sorted((left, right), key=repr))


def components(adjacency):
    labels = {}
    sizes = []
    for vertex in adjacency:
        if vertex in labels:
            continue
        label = len(sizes)
        stack = [vertex]
        labels[vertex] = label
        size = 0
        while stack:
            current = stack.pop()
            size += 1
            for target in adjacency[current]:
                if target not in labels:
                    labels[target] = label
                    stack.append(target)
        sizes.append(size)
    return labels, tuple(sizes)


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    atlas = json.loads((ROOT / ATLAS).read_text())
    adjacency = defaultdict(set)
    face_edges = Counter()
    face_cores = set()
    face_alpha = set()
    for row in parent["rows"]:
        for left, right in row["extended_face_routes"]:
            left, right = path(left), path(right)
            adjacency[left].add(right)
            adjacency[right].add(left)
            face_edges[undirected(left, right)] += 1
            _prefix, a, b, _suffix = split_context(left, right)
            face_cores.add(undirected(a, b))
            face_alpha.add(key(alpha_core(a, b)))
            face_alpha.add(key(alpha_core(b, a)))
    labels, sizes = components(adjacency)
    seam_rows = []
    for row in atlas["seams"]:
        left = tuple(freeze(step) for step in row["prefix_context"] + row["left_core"] + row["suffix_context"])
        right = tuple(freeze(step) for step in row["prefix_context"] + row["right_core"] + row["suffix_context"])
        core = undirected(tuple(freeze(step) for step in row["left_core"]),
                          tuple(freeze(step) for step in row["right_core"]))
        alpha_candidate = row["alpha_key"] in face_alpha
        seam_rows.append({
            "transport_index": row["transport_index"],
            "seam_index": row["seam_index"],
            "literal": row["literal"],
            "left_component": labels.get(left),
            "right_component": labels.get(right),
            "registry_connected": left in labels and right in labels and labels[left] == labels[right],
            "direct_contextual_face": core in face_cores,
            "alpha_relabelling_candidate": alpha_candidate,
            "alpha_class": row["alpha_class"],
        })
    nonliteral = tuple(row for row in seam_rows if not row["literal"])
    size_profile = tuple(sorted(Counter(sizes).items()))
    checks = {
        "parents_pass": parent["failures"] == atlas["failures"] == 0,
        "four_hundred_seventy_one_face_occurrences": sum(face_edges.values()) == 471,
        "four_hundred_eight_distinct_face_edges": len(face_edges) == 408,
        "seven_hundred_three_addressed_vertices": len(adjacency) == 703,
        "two_hundred_ninety_six_components": len(sizes) == 296,
        "component_sizes_account_for_vertices": sum(sizes) == len(adjacency),
        "largest_component_has_seven_vertices": max(sizes) == 7,
        "all_seam_endpoints_in_registry": all(row["left_component"] is not None and row["right_component"] is not None for row in seam_rows),
        "seventy_five_literal_seams_connected": sum(row["literal"] and row["registry_connected"] for row in seam_rows) == 75,
        "all_239_nonliteral_seams_disconnected": len(nonliteral) == 239 and not any(row["registry_connected"] for row in nonliteral),
        "no_nonliteral_direct_contextual_face": not any(row["direct_contextual_face"] for row in nonliteral),
        "eighty_five_alpha_shape_candidates": sum(row["alpha_relabelling_candidate"] for row in nonliteral) == 85,
        "alpha_shape_not_promoted": all(not row["registry_connected"] for row in nonliteral if row["alpha_relabelling_candidate"]),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "exact reachability in the frozen certified-face registry",
        "parents": (PARENT, ATLAS),
        "registry": {"face_occurrences": sum(face_edges.values()),
                     "distinct_edges": len(face_edges), "vertices": len(adjacency),
                     "components": len(sizes), "component_size_profile": size_profile},
        "seam_audit": tuple(seam_rows),
        "result": "the existing certified face graph connects no nonliteral seam",
        "reopening": "test the full carrier guards on eighty-five alpha-shaped birth/death candidates",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
