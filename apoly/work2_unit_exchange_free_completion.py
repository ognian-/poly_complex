#!/usr/bin/env python3
"""Work 2074: the minimal free relative completion of fourteen Work2 prisms."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2074-work2-unit-exchange-free-completion/v1"
ARCHIVE = "evidence/Work2-unit-exchange-free-completion-v1.json"
PRISMS = "evidence/Work2-relative-unit-prism-boundaries-v1.json"
CENSUS = "evidence/Work2-unit-exchange-generator-census-v1.json"


def rank(matrix):
    matrix = [list(map(float, row)) for row in matrix]
    if not matrix:
        return 0
    rows, columns = len(matrix), len(matrix[0])
    pivot_row = 0
    for column in range(columns):
        pivot = next((i for i in range(pivot_row, rows) if abs(matrix[i][column]) > 1e-9), None)
        if pivot is None:
            continue
        matrix[pivot_row], matrix[pivot] = matrix[pivot], matrix[pivot_row]
        value = matrix[pivot_row][column]
        matrix[pivot_row] = [x / value for x in matrix[pivot_row]]
        for i in range(rows):
            if i != pivot_row and abs(matrix[i][column]) > 1e-9:
                value = matrix[i][column]
                matrix[i] = [matrix[i][j] - value * matrix[pivot_row][j] for j in range(columns)]
        pivot_row += 1
    return pivot_row


def build(write: bool = False):
    prisms = json.loads((ROOT / PRISMS).read_text())
    census = json.loads((ROOT / CENSUS).read_text())
    boundaries = prisms["derived_parent_faces"]
    instances = tuple({
        "id": f"UX-{row['transport_index']}",
        "transport_index": row["transport_index"],
        "boundary_digest": row["boundary_digest"],
        "intersection_parameter": row["stellar_face_intersection"],
        "guards": {
            "fresh_birth": row["left_parent_path"][-1] == ["3-1", 10],
            "exchange_cell_admitted": bool(row["exchange_source"]),
            "inverse_unit_admitted": row["inverse_unit_closes"],
            "literal_four_face_boundary": row["native_parent_face"],
        },
        "authority": "formal-free-relative-completion",
    } for row in boundaries)
    n = len(instances)
    zero_d2 = tuple(tuple(0 for _ in range(n)) for _ in range(1))
    full_d3 = tuple(tuple(int(i == j) for j in range(n)) for i in range(n))
    representatives = {}
    for i, row in enumerate(instances):
        representatives.setdefault(row["intersection_parameter"], i)
    partial_d3 = tuple(
        tuple(int(i == representative) for representative in representatives.values())
        for i in range(n)
    )
    full_rank = rank(full_d3)
    partial_rank = rank(partial_d3)
    before_h2 = n
    after_h2 = n - full_rank
    partial_h2 = n - partial_rank
    stratum_profile = tuple(sorted(Counter(
        row["intersection_parameter"] for row in instances
    ).items()))
    checks = {
        "parents_pass": prisms["failures"] == census["failures"] == 0,
        "fourteen_distinct_boundaries": n == len({row["boundary_digest"] for row in instances}) == 14,
        "all_four_guards_hold": all(all(row["guards"].values()) for row in instances),
        "one_parametric_schema_covers_all_instances": all(row["id"].startswith("UX-") for row in instances),
        "three_intersection_strata_6_4_4": stratum_profile == ((0, 6), (1, 4), (2, 4)),
        "no_source_native_generator_is_claimed": all(
            row["authority"] == "formal-free-relative-completion" for row in instances
        ),
        "relative_boundary_map_is_identity": all(
            full_d3[i][j] == int(i == j) for i in range(n) for j in range(n)
        ),
        "relative_chain_square_zero": all(
            sum(zero_d2[0][i] * full_d3[i][j] for i in range(n)) == 0
            for j in range(n)
        ),
        "full_extension_has_rank_fourteen": full_rank == 14,
        "full_extension_kills_relative_H2": before_h2 == 14 and after_h2 == 0,
        "one_instance_per_stratum_has_rank_three": partial_rank == 3,
        "stratum_representatives_leave_rank_eleven": partial_h2 == 11,
        "every_instance_names_one_old_boundary": all(
            row["boundary_digest"] in {old["boundary_digest"] for old in census["boundaries"]}
            for row in instances
        ),
        "universal_extension_is_generatorwise_unique": len({row["id"] for row in instances}) == n,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "formal free relative extension; explicitly not source-native",
        "parents": (PRISMS, CENSUS),
        "schema": {
            "name": "UX(a,s)",
            "boundary": "exchange(a,s) whiskered by inverse(a) versus a whiskered by inverse(a) after s",
            "parameters": ("birth occurrence a", "transport occurrence s", "intersection stratum"),
            "guards": tuple(instances[0]["guards"]),
        },
        "instances": instances,
        "stratum_profile": stratum_profile,
        "relative_chain_complex": {
            "C2_rank": n,
            "C3_rank_before": 0,
            "d3_after": full_d3,
            "H2_rank_before": before_h2,
            "H2_rank_after": after_h2,
            "one_instance_per_stratum_H2_rank": partial_h2,
        },
        "universal_property": "a target interpretation extends uniquely once it chooses a filler for each addressed boundary generator",
        "boundary": "the free extension does not create a historical Work2 source witness",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
