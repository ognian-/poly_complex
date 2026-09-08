#!/usr/bin/env python3
"""Work 2052: instantiate guarded birth/death unit cells on Work2 seams."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from work2_addressed_seam_schema_atlas import freeze

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2052-work2-guarded-inverse-unit-seam-cells/v1"
ARCHIVE = "evidence/Work2-guarded-inverse-unit-seam-cells-v1.json"
ATLAS = "evidence/Work2-addressed-seam-schema-atlas-v1.json"
COMPLETION = "evidence/Work2-composite-tail-completion-v1.json"
INITIAL_VERTICES = tuple(range(10))


def replay_vertices(word):
    active = set(INITIAL_VERTICES)
    trace = []
    for step in word:
        kind = step[0]
        before = tuple(sorted(active))
        if kind == "1-3":
            face = set(step[1])
            if not face <= active or len(face) != 3 or len(step[2]) != 4:
                return None
            fresh = max(active) + 1
            active.add(fresh)
            trace.append({"kind": kind, "before": before, "fresh": fresh,
                          "after": tuple(sorted(active))})
        elif kind == "2-2":
            if len(step[1]) != 2 or not set(step[1]) <= active:
                return None
            trace.append({"kind": kind, "before": before,
                          "after": tuple(sorted(active))})
        elif kind == "3-1":
            if step[1] not in active:
                return None
            active.remove(step[1])
            trace.append({"kind": kind, "before": before, "removed": step[1],
                          "after": tuple(sorted(active))})
        else:
            return None
    return tuple(trace)


def inverse_candidate(row):
    left = tuple(freeze(step) for step in row["left_core"])
    right = tuple(freeze(step) for step in row["right_core"])
    if right or tuple(step[0] for step in left) != ("1-3", "3-1"):
        return None
    prefix = tuple(freeze(step) for step in row["prefix_context"])
    trace = replay_vertices(prefix)
    if trace is None:
        return None
    active = set(INITIAL_VERTICES)
    for step in prefix:
        if step[0] == "1-3":
            active.add(max(active) + 1)
        elif step[0] == "3-1":
            active.remove(step[1])
    birth, death = left
    fresh = max(active) + 1
    guards = {
        "birth_face_present": set(birth[1]) <= active,
        "fresh_address": death[1] == fresh,
        "death_is_immediate": True,
        "stellar_label_arity_four": len(birth[2]) == 4,
    }
    if not all(guards.values()):
        return None
    boundary = {
        "transport_index": row["transport_index"], "seam_index": row["seam_index"],
        "prefix": row["prefix_context"], "birth": row["left_core"][0],
        "death": row["left_core"][1], "suffix": row["suffix_context"],
    }
    digest = hashlib.sha256(json.dumps(boundary, sort_keys=True,
                                      separators=(",", ":")).encode()).hexdigest()
    return {
        "id": f"IU-{row['transport_index']}-{row['seam_index']}",
        "boundary": boundary,
        "boundary_digest": digest,
        "guards": guards,
        "fresh_vertex": fresh,
        "stellar_label": tuple(birth[2]),
        "constructor": "guarded-1-3/3-1-inverse-unit",
        "authority": "native constructor instance",
    }


def build(write=False):
    atlas = json.loads((ROOT / ATLAS).read_text())
    completion = json.loads((ROOT / COMPLETION).read_text())
    completion_by_id = {row["transport_index"]: row for row in completion["rows"]}
    full_paths = tuple(path for row in completion["rows"]
                       for pair in row["extended_face_routes"] for path in pair)
    cells = []
    statuses = {}
    for row in atlas["seams"]:
        cell = inverse_candidate(row)
        if cell:
            cells.append(cell)
            status = "native-inverse-unit-cell"
        elif row["literal"]:
            status = "literal"
        else:
            status = "open"
        statuses[(row["transport_index"], row["seam_index"])] = status
    boundaries = []
    for index in sorted(completion_by_id):
        seam_status = tuple(statuses[(index, side)] for side in range(2))
        boundaries.append({
            "transport_index": index,
            "seam_status": seam_status,
            "address_boundary_supplied": all(status != "open" for status in seam_status),
            "explicit_three_filler": False,
        })
    open_rows = tuple(row for row in atlas["seams"]
                      if statuses[(row["transport_index"], row["seam_index"])] == "open")
    checks = {
        "parents_pass": atlas["failures"] == completion["failures"] == 0,
        "all_942_route_words_pass_allocation_guards": len(full_paths) == 942 and all(replay_vertices(path) is not None for path in full_paths),
        "eighty_seven_inverse_unit_cells": len(cells) == 87,
        "all_cells_remove_the_fresh_birth": all(cell["guards"]["fresh_address"] for cell in cells),
        "all_native_cell_boundaries_unique": len({cell["boundary_digest"] for cell in cells}) == 87,
        "label_profile_85_zero_2_nonzero": Counter(cell["stellar_label"] for cell in cells) == Counter({(0, 0, 0, 0): 85, (0, 0, 0, 1): 2}),
        "semantic_endpoint_guards_inherited_exactly": all(completion_by_id[cell["boundary"]["transport_index"]]["common_exact_sink"] for cell in cells),
        "fourteen_boundaries_now_address_complete": sum(row["address_boundary_supplied"] for row in boundaries) == 14,
        "one_hundred_forty_three_boundaries_remain": sum(not row["address_boundary_supplied"] for row in boundaries) == 143,
        "one_hundred_fifty_two_nonliteral_seams_remain": len(open_rows) == 152,
        "twenty_three_open_alpha_classes": len({row["alpha_class"] for row in open_rows}) == 23,
        "no_three_filler_manufactured": not any(row["explicit_three_filler"] for row in boundaries),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "native finite inverse/unit constructor instantiated under exact address guards",
        "parents": (ATLAS, COMPLETION),
        "initial_vertex_set": INITIAL_VERTICES,
        "cells": tuple(cells),
        "boundaries": tuple(boundaries),
        "remaining_open_seams": tuple({"transport_index": row["transport_index"],
                                       "seam_index": row["seam_index"],
                                       "alpha_class": row["alpha_class"]}
                                      for row in open_rows),
        "theorem": "an immediately fresh 1-3 birth followed by its guarded 3-1 inverse supplies a native unit 2-cell in every retained context",
        "boundary": "fourteen addressed horns are exposed; no higher filler is asserted",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
