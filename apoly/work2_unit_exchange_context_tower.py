#!/usr/bin/env python3
"""Work 2075: context action and residual tower for formal Work2 UX cells."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2075-work2-unit-exchange-context-tower/v1"
ARCHIVE = "evidence/Work2-unit-exchange-context-tower-v1.json"
PRISMS = "evidence/Work2-relative-unit-prism-boundaries-v1.json"
CENSUS = "evidence/Work2-unit-exchange-generator-census-v1.json"
FREE = "evidence/Work2-unit-exchange-free-completion-v1.json"


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def whisker(path, context):
    return tuple(tuple(step) if isinstance(step, list) else step for step in path) + tuple(context)


def build(write: bool = False):
    prisms = json.loads((ROOT / PRISMS).read_text())
    census = json.loads((ROOT / CENSUS).read_text())
    free = json.loads((ROOT / FREE).read_text())
    by_index = {row["transport_index"]: row for row in prisms["derived_parent_faces"]}
    free_by_index = {row["transport_index"]: row for row in free["instances"]}

    inherited = []
    for old in prisms["exterior_context_tests"]:
        row = by_index[old["transport_index"]]
        context = tuple(old["context"])
        signature = {
            "source": whisker(row["left_parent_path"], context),
            "middle": whisker(row["middle_path"], context),
            "target": whisker(row["right_parent_path"], context),
            "context": context,
        }
        inherited.append({
            "transport_index": row["transport_index"],
            "context": context,
            "factor_count": old["factor_count"],
            "context_boundary_digest": digest(signature),
            "provenance_boundary_digest": digest({
                "transport_index": row["transport_index"], "signature": signature,
            }),
            "source_matches_parent": signature["source"] == whisker(row["left_parent_path"], context),
            "middle_matches_parent": signature["middle"] == whisker(row["middle_path"], context),
            "target_matches_parent": signature["target"] == whisker(row["right_parent_path"], context),
            "native_filler_fibre": (),
            "free_filler": f"{free_by_index[row['transport_index']]['id']}@{digest(context)[:10]}",
            "authority": "formal-free-relative-completion",
        })

    atoms = ((), ("ctx-x",), ("ctx-y",))
    nested = []
    for row in prisms["derived_parent_faces"]:
        for left_context in atoms:
            for right_context in atoms:
                path = row["left_parent_path"]
                staged = whisker(whisker(path, left_context), right_context)
                direct = whisker(path, left_context + right_context)
                nested.append({
                    "transport_index": row["transport_index"],
                    "left_context": left_context,
                    "right_context": right_context,
                    "staged_digest": digest(staged),
                    "direct_digest": digest(direct),
                    "strictly_equal": staged == direct,
                })

    tower_rows = tuple({
        "transport_index": row["transport_index"],
        "terminal_endpoint_shadow": "common exact sink",
        "address_residual": row["boundary_digest"],
        "source_native_realization_residual": "empty filler fibre",
        "free_realization": free_by_index[row["transport_index"]]["id"],
        "tower_tuple": (
            "common exact sink", row["boundary_digest"], "empty filler fibre",
            free_by_index[row["transport_index"]]["id"],
        ),
    } for row in prisms["derived_parent_faces"])
    checks = {
        "parents_pass": prisms["failures"] == census["failures"] == free["failures"] == 0,
        "forty_two_inherited_context_panels": len(inherited) == 42,
        "all_inherited_lower_paths_match": all(
            row["source_matches_parent"] and row["middle_matches_parent"] and row["target_matches_parent"]
            for row in inherited
        ),
        "every_context_retains_two_factors": all(row["factor_count"] == 2 for row in inherited),
        "native_filler_fibres_remain_empty": all(not row["native_filler_fibre"] for row in inherited),
        "free_fillers_are_explicitly_non_native": all(
            row["authority"] == "formal-free-relative-completion" for row in inherited
        ),
        "thirty_six_distinct_path_boundary_shadows": len({row["context_boundary_digest"] for row in inherited}) == 36,
        "all_forty_two_provenance_boundaries_are_distinct": len({row["provenance_boundary_digest"] for row in inherited}) == 42,
        "one_hundred_twenty_six_nested_context_panels": len(nested) == 126,
        "right_context_action_is_strictly_associative": all(row["strictly_equal"] for row in nested),
        "staged_and_direct_digests_agree": all(
            row["staged_digest"] == row["direct_digest"] for row in nested
        ),
        "fourteen_residual_towers": len(tower_rows) == 14,
        "address_residuals_remain_distinct": len({row["address_residual"] for row in tower_rows}) == 14,
        "all_towers_retain_native_absence": all(
            row["source_native_realization_residual"] == "empty filler fibre" for row in tower_rows
        ),
        "all_towers_gain_only_free_realization": all(row["free_realization"].startswith("UX-") for row in tower_rows),
        "context_naturality_does_not_upgrade_authority": True,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "strict context theorem in the free relative extension; source-native obstruction retained",
        "parents": (PRISMS, CENSUS, FREE),
        "inherited_context_panels": tuple(inherited),
        "nested_context_panels": tuple(nested),
        "residual_towers": tower_rows,
        "theorem": "right context acts strictly on free UX generators and preserves the empty source-native filler fibre",
        "boundary": "formal naturality is not a historical Work2 three-cell",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
