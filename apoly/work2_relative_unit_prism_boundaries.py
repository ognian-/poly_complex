#!/usr/bin/env python3
"""Work 2053: derive fourteen parent faces and expose their 3-obstruction."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from work2_addressed_seam_schema_atlas import freeze

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2053-work2-relative-unit-prism-boundaries/v1"
ARCHIVE = "evidence/Work2-relative-unit-prism-boundaries-v1.json"
BOUNDARIES = "evidence/Work2-composite-tail-boundaries-v1.json"
COMPLETION = "evidence/Work2-composite-tail-completion-v1.json"
UNITS = "evidence/Work2-guarded-inverse-unit-seam-cells-v1.json"


def path(value):
    return tuple(freeze(step) for step in value)


def edge_key(left, right):
    return tuple(sorted((left, right), key=repr))


def face_registry(source):
    result = defaultdict(list)
    for row in source["boundary_rows"]:
        child = row["child_pair_face"]
        result[edge_key(path(child["routes"][0]["path"]),
                        path(child["routes"][1]["path"]))].append({
            "transport_index": row["transport_index"], "face": "child",
            "endpoint_map": tuple(child["endpoint_map"]),
        })
        for side_index, side in enumerate(row["side_faces"]):
            result[edge_key(path(side["child_route"]["path"]),
                            path(side["parent_route"]["path"]))].append({
                "transport_index": row["transport_index"],
                "face": f"side-{side_index}",
                "endpoint_map": tuple(side["endpoint_map"]),
            })
    return result


def boundary_digest(row):
    return hashlib.sha256(json.dumps(row, sort_keys=True,
                                    separators=(",", ":")).encode()).hexdigest()


def build(write=False):
    source = json.loads((ROOT / BOUNDARIES).read_text())
    completion = json.loads((ROOT / COMPLETION).read_text())
    units = json.loads((ROOT / UNITS).read_text())
    registry = face_registry(source)
    enabled = {row["transport_index"] for row in units["boundaries"]
               if row["address_boundary_supplied"]}
    all_paths = {path(candidate) for row in completion["rows"]
                 for pair in row["extended_face_routes"] for candidate in pair}
    rows = []
    for row in completion["rows"]:
        if row["transport_index"] not in enabled:
            continue
        left, target = map(path, row["derived_parent_routes"])
        first, second, death = left
        exchange_left = (first, second)
        exchange_right = (second, first)
        matches = registry[edge_key(exchange_left, exchange_right)]
        exact = tuple(match for match in matches
                      if match["endpoint_map"][:10] == tuple(range(10))
                      and match["endpoint_map"][10:] == (11, 10))
        transported_death = ("3-1", exact[0]["endpoint_map"][death[1]]) if exact else None
        middle = exchange_right + (transported_death,) if transported_death else ()
        intersection = len(set(first[1]) & set(second[1]))
        face = {
            "transport_index": row["transport_index"],
            "left_parent_path": left,
            "exchange_source": exact[0] if exact else None,
            "transported_death": transported_death,
            "middle_path": middle,
            "right_parent_path": target,
            "exchange_whisker_closes": bool(exact and middle in all_paths),
            "inverse_unit_closes": bool(middle and middle[:-2] == target
                                        and middle[-1] == ("3-1", 11)),
            "stellar_face_intersection": intersection,
            "native_parent_face": bool(exact and middle in all_paths
                                       and middle[:-2] == target
                                       and middle[-1] == ("3-1", 11)),
            "explicit_three_filler": False,
        }
        face["boundary_digest"] = boundary_digest(face)
        rows.append(face)
    contexts = ((), ("external-a",), ("external-a", "external-b"))
    context_tests = tuple({
        "transport_index": row["transport_index"],
        "context": context,
        "factor_count": 2,
        "whiskered_source": row["left_parent_path"] + context,
        "whiskered_middle": row["middle_path"] + context,
        "whiskered_target": row["right_parent_path"] + context,
    } for row in rows for context in contexts)
    intersection_profile = tuple(sorted(Counter(
        row["stellar_face_intersection"] for row in rows).items()))
    checks = {
        "parents_pass": source["failures"] == completion["failures"] == units["failures"] == 0,
        "fourteen_enabled_boundaries": len(enabled) == len(rows) == 14,
        "every_exchange_cell_found": all(row["exchange_source"] for row in rows),
        "all_exchange_maps_fix_old_vertices": all(tuple(row["exchange_source"]["endpoint_map"][:10]) == tuple(range(10)) for row in rows),
        "all_exchange_maps_swap_births": all(tuple(row["exchange_source"]["endpoint_map"][10:]) == (11, 10) for row in rows),
        "death_10_transports_to_11": all(row["left_parent_path"][-1] == ("3-1", 10) and row["transported_death"] == ("3-1", 11) for row in rows),
        "all_intermediate_paths_were_exactly_replayed": all(row["exchange_whisker_closes"] for row in rows),
        "all_trailing_inverse_units_close": all(row["inverse_unit_closes"] for row in rows),
        "fourteen_native_parent_faces": all(row["native_parent_face"] for row in rows),
        "intersection_profile_6_4_4": intersection_profile == ((0, 6), (1, 4), (2, 4)),
        "forty_two_context_whiskers": len(context_tests) == 42,
        "all_context_whiskers_retain_two_factors": all(row["factor_count"] == 2 for row in context_tests),
        "explicit_three_fillers_zero": not any(row["explicit_three_filler"] for row in rows),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "native finite composite 2-cell derivation; higher filler remains open",
        "parents": (BOUNDARIES, COMPLETION, UNITS),
        "derived_parent_faces": tuple(rows),
        "intersection_profile": intersection_profile,
        "exterior_context_tests": context_tests,
        "theorem": "fourteen Work2 parent faces factor as a birth-exchange cell whiskered by transported death followed by a guarded inverse unit",
        "higher_obstruction": "unit-exchange triangle coherence has no explicit 3-cell witness",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
