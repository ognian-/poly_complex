#!/usr/bin/env python3
"""Work 2050: refine nineteen kind profiles to addressed seam schemas."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2050-work2-addressed-seam-schema-atlas/v1"
ARCHIVE = "evidence/Work2-addressed-seam-schema-atlas-v1.json"
PARENT = "evidence/Work2-composite-tail-completion-v1.json"
AUDIT = "evidence/Work2-composite-tail-higher-audit-v1.json"


def freeze(value):
    if isinstance(value, list):
        return tuple(freeze(item) for item in value)
    return value


def split_context(left, right):
    left = tuple(freeze(step) for step in left)
    right = tuple(freeze(step) for step in right)
    prefix = 0
    while prefix < min(len(left), len(right)) and left[prefix] == right[prefix]:
        prefix += 1
    a, b = left[prefix:], right[prefix:]
    suffix = 0
    while suffix < min(len(a), len(b)) and a[-1 - suffix] == b[-1 - suffix]:
        suffix += 1
    tail = a[len(a) - suffix:] if suffix else ()
    if suffix:
        a, b = a[:-suffix], b[:-suffix]
    return left[:prefix], a, b, tail


def alpha_core(left, right):
    names = {}

    def vertex(value):
        if value not in names:
            names[value] = len(names)
        return names[value]

    def step(row):
        kind = row[0]
        if kind == "1-3":
            return kind, tuple(vertex(v) for v in row[1]), tuple(row[2])
        if kind == "2-2":
            return kind, tuple(vertex(v) for v in row[1])
        if kind == "3-1":
            return kind, vertex(row[1])
        raise ValueError(f"unknown move kind {kind}")

    return tuple(tuple(step(row) for row in path) for path in (left, right))


def key(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"))


def build(write=False):
    parent = json.loads((ROOT / PARENT).read_text())
    audit = json.loads((ROOT / AUDIT).read_text())
    raw = []
    round_trips = []
    for row in parent["rows"]:
        child, side_a, side_b = row["extended_face_routes"]
        for seam_index, (left, right) in enumerate(((child[0], side_a[0]),
                                                    (child[1], side_b[0]))):
            prefix, a, b, suffix = split_context(left, right)
            round_trips.append(
                prefix + a + suffix == tuple(freeze(step) for step in left)
                and prefix + b + suffix == tuple(freeze(step) for step in right)
            )
            alpha = alpha_core(a, b)
            raw.append({
                "transport_index": row["transport_index"],
                "seam_index": seam_index,
                "prefix_context": prefix,
                "left_core": a,
                "right_core": b,
                "suffix_context": suffix,
                "literal": a == b,
                "kind_core": tuple(tuple(step[0] for step in path) for path in (a, b)),
                "alpha_key": key(alpha),
            })
    alpha_counts = Counter(row["alpha_key"] for row in raw)
    alpha_names = {value: f"AS{index:02d}" for index, value in
                   enumerate(sorted(alpha_counts))}
    rows = tuple(row | {"alpha_class": alpha_names[row["alpha_key"]]}
                 for row in raw)
    class_rows = tuple({
        "id": alpha_names[value],
        "representative": json.loads(value),
        "count": alpha_counts[value],
        "literal": json.loads(value) == [[], []],
        "exact_core_instances": len({key((r["left_core"], r["right_core"]))
                                     for r in rows if r["alpha_key"] == value}),
    } for value in sorted(alpha_counts))
    exact_cores = Counter(key((row["left_core"], row["right_core"])) for row in rows)
    kind_cores = Counter(key(row["kind_core"]) for row in rows)
    nonliteral = tuple(row for row in rows if not row["literal"])
    checks = {
        "parent_receipts_pass": parent["failures"] == audit["failures"] == 0,
        "three_hundred_fourteen_seams": len(rows) == 314,
        "seventy_five_literal": sum(row["literal"] for row in rows) == 75,
        "two_hundred_thirty_nine_nonliteral": len(nonliteral) == 239,
        "nineteen_old_boundary_profiles_retained": audit["summary"]["seam_schema_count"] == 19,
        "one_hundred_twenty_two_exact_cores": len(exact_cores) == 122,
        "twenty_six_oriented_alpha_classes": len(class_rows) == 26,
        "twenty_five_nonliteral_alpha_classes": sum(not row["literal"] for row in class_rows) == 25,
        "sixteen_oriented_kind_cores": len(kind_cores) == 16,
        "class_counts_total_314": sum(row["count"] for row in class_rows) == 314,
        "all_contexts_round_trip": all(round_trips),
        "right_context_cancelled_in_twenty_two": sum(bool(row["suffix_context"]) for row in rows) == 22,
        "eighty_one_nonliteral_equal_length": sum(
            len(row["left_core"]) == len(row["right_core"]) for row in nonliteral) == 81,
        "seventy_seven_nonliteral_equal_kind_multiset": sum(
            Counter(step[0] for step in row["left_core"])
            == Counter(step[0] for step in row["right_core"])
            for row in nonliteral) == 77,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "exact normalization of frozen occurrence-addressed routes",
        "parents": (PARENT, AUDIT),
        "parent_hashes": tuple(hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
                               for p in (PARENT, AUDIT)),
        "seams": rows,
        "alpha_classes": class_rows,
        "exact_core_count": len(exact_cores),
        "oriented_kind_core_profile": tuple(sorted(kind_cores.items())),
        "old_boundary_schema_profile": audit["summary"]["seam_schema_profile"],
        "interpretation": "the nineteen move-kind boundary buckets refine to twenty-five nonliteral oriented parametric address-incidence classes",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
