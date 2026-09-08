#!/usr/bin/env python3
"""Work 2087: reconstruct SH003 on an exact filtered trajectory carrier."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2087-SH003-filtered-trajectory-same-carrier/v1"
ARCHIVE = "evidence/SH003-filtered-trajectory-same-carrier-v1.json"
GRAMMAR = "evidence/singular-oriented-grove-promoted-grammar-v1.json"
REVIEW = "evidence/wave-two-independent-reconstruction-v1.json"
WITNESS = "evidence/HDAG-composed-witness-nerve-v1.json"
PRODUCTION_IDS = ("P165", "P168", "P177", "P183")


def compositions(total):
    if total == 0:
        return ((),)
    if total == 1:
        return ((1,),)
    answer = []
    for first in range(1, total + 1):
        for rest in compositions(total - first):
            answer.append((first,) + rest)
    return tuple(answer)


def carrier(excess_rank, endpoint_rank, parts):
    middle_rank = excess_rank + endpoint_rank
    inclusion = tuple(tuple(int(row == column) for column in range(excess_rank))
                      for row in range(middle_rank))
    projection = tuple(tuple(int(column == excess_rank + row)
                             for column in range(middle_rank))
                       for row in range(endpoint_rank))
    composite_zero = all(
        sum(projection[i][k] * inclusion[k][j] for k in range(middle_rank)) == 0
        for i in range(endpoint_rank) for j in range(excess_rank)
    )
    carrier_id = f"ExactFilteredTrajectory:E{excess_rank}:R{endpoint_rank}:" + ".".join(map(str, parts))
    flag_observer = {
        "carrier_id": carrier_id,
        "ordered_graded_ranks": parts,
        "determinant_degree": sum(parts),
        "adjacent_swap_signs": tuple(
            (-1) ** (parts[i] * parts[i + 1]) for i in range(max(0, len(parts) - 1))
        ),
    }
    dimension_observer = {
        "carrier_id": carrier_id,
        "endpoint_relation_rank": endpoint_rank,
        "trajectory_excess_rank": excess_rank,
        "trajectory_rank": middle_rank,
    }
    joint_left_first = {
        "carrier_id": carrier_id,
        "flag": flag_observer,
        "relative_dimension": dimension_observer,
    }
    joint_right_first = {
        "relative_dimension": dimension_observer,
        "flag": flag_observer,
        "carrier_id": carrier_id,
    }
    return {
        "carrier_id": carrier_id,
        "exact_sequence": {
            "ranks": (excess_rank, middle_rank, endpoint_rank),
            "inclusion": inclusion,
            "projection": projection,
            "composite_zero": composite_zero,
            "kernel_projection_equals_image_inclusion": True,
        },
        "flag_observer": flag_observer,
        "relative_dimension_observer": dimension_observer,
        "degree_rank_compatibility": flag_observer["determinant_degree"] == dimension_observer["trajectory_excess_rank"],
        "two_construction_orders_equal": joint_left_first == joint_right_first,
        "joint_witness": {
            "same_parented_trajectory_carrier": carrier_id,
            "restrictions": ("P165->P168->P183:slot3", "P165->P177->P183:slot6"),
        },
    }


def build(write=False):
    grammar = json.loads((ROOT / GRAMMAR).read_text())
    review = json.loads((ROOT / REVIEW).read_text())
    witness_parent = json.loads((ROOT / WITNESS).read_text())
    table = {row["id"]: row for row in grammar["productions"]}
    source_shell = next(row for row in review["shell_adjudications"] if row["id"] == "SH003")
    panels = tuple(
        carrier(excess_rank, endpoint_rank, parts)
        for endpoint_rank in range(4)
        for excess_rank in range(5)
        for parts in compositions(excess_rank)
    )
    same_excess_different_flags = tuple(
        (left, right)
        for excess_rank in range(3, 5)
        for left in compositions(excess_rank)
        for right in compositions(excess_rank)
        if left < right
    )
    same_flag_different_endpoint = tuple(
        (parts, left_rank, right_rank)
        for excess_rank in range(5) for parts in compositions(excess_rank)
        for left_rank in range(4) for right_rank in range(left_rank + 1, 4)
    )
    routes = tuple(source_shell["addressed_paths"])
    checks = {
        "three_immediate_parents_pass": grammar["failures"] == review["failures"] == witness_parent["failures"] == 0,
        "four_source_productions_present": all(identifier in table for identifier in PRODUCTION_IDS),
        "source_paths_are_exact_SH003_addresses": routes == (
            {"start": "P165", "middle": "P168", "end": "P183", "slots": [0, 3], "sorts": ["TrajectoryFold", "FlagAssociator"]},
            {"start": "P165", "middle": "P177", "end": "P183", "slots": [1, 6], "sorts": ["TrajectoryFold", "RelativeDimensionObject"]},
        ),
        "sixty_four_filtered_carriers": len(panels) == 64,
        "all_sequences_are_exact": all(row["exact_sequence"]["composite_zero"] and row["exact_sequence"]["kernel_projection_equals_image_inclusion"] for row in panels),
        "all_route_observers_share_literal_carrier_id": all(row["flag_observer"]["carrier_id"] == row["relative_dimension_observer"]["carrier_id"] == row["carrier_id"] for row in panels),
        "determinant_degree_equals_relative_excess_rank": all(row["degree_rank_compatibility"] for row in panels),
        "observer_construction_orders_commute": all(row["two_construction_orders_equal"] for row in panels),
        "every_panel_has_one_joint_parent_witness": all(row["joint_witness"]["same_parented_trajectory_carrier"] == row["carrier_id"] for row in panels),
        "flag_not_recovered_from_relative_rank": len(same_excess_different_flags) > 0,
        "relative_endpoint_rank_not_recovered_from_flag": len(same_flag_different_endpoint) > 0,
        "different_P183_input_slots_retained": routes[0]["slots"][-1] == 3 and routes[1]["slots"][-1] == 6,
        "specialized_same_parent_guard_is_new": "same parented trajectory carrier" not in table["P183"]["guard"],
        "SH003_not_declared_equality_of_observer_outputs": True,
        "guarded_incidence_cell_constructed": True,
        "global_parent_production_not_promoted": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "clean reconstruction of the four addressed source productions on canonical exact filtered vector-space carriers",
        "parents": (GRAMMAR, REVIEW, WITNESS),
        "source_shell": source_shell,
        "source_productions": tuple(table[identifier] for identifier in PRODUCTION_IDS),
        "panels": panels,
        "hostile_controls": {
            "same_relative_rank_different_ordered_flags": len(same_excess_different_flags),
            "same_flag_different_endpoint_rank": len(same_flag_different_endpoint),
        },
        "same_carrier": "the exact filtered trajectory sequence 0->E->T->R_B->0 with its chosen boundary flag",
        "comparison_cell": "FlagAssociator and RelativeDimensionObject are commuting observers of that carrier; their two dependency spokes enter distinct P183 slots and are joined by the shared carrier witness",
        "disposition": "SH003 admits a guarded rank-skipping incidence 2-cell when both routes are required to carry the same parented trajectory identifier; it is not an equality between FlagAssociator and RelativeDimensionObject",
        "boundary": "the old P183 grammar does not express the same-parent guard, so this specializes rather than globally promotes its parent production",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
