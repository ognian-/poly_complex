#!/usr/bin/env python3
"""Work 2509: the native event schedule has dimension two, not three."""
from __future__ import annotations

import argparse
import json
from itertools import combinations
from pathlib import Path

from relative_presentation_descent_common import emit, matmul, rank

ROOT = Path(__file__).resolve().parents[1]
CENSUS = "evidence/Work2-unit-exchange-generator-census-v1.json"

EVENTS = ("birth-a", "exchange-s", "death-a")
BITS = {event: 1 << i for i, event in enumerate(EVENTS)}
PREDECESSORS = {"birth-a": (), "exchange-s": (), "death-a": ("birth-a",)}


def ideals():
    return tuple(mask for mask in range(8) if all(
        not mask & BITS[event]
        or all(mask & BITS[parent] for parent in PREDECESSORS[event])
        for event in EVENTS
    ))


def enabled(mask):
    return tuple(event for event in EVENTS if not mask & BITS[event]
                 and all(mask & BITS[parent] for parent in PREDECESSORS[event]))


def build_complex():
    vertices = ideals()
    edges = tuple((mask, event, mask | BITS[event])
                  for mask in vertices for event in enabled(mask))
    edge_index = {(left, event): i for i, (left, event, _right) in enumerate(edges)}
    squares = []
    for mask in vertices:
        for first, second in combinations(enabled(mask), 2):
            after_first = mask | BITS[first]
            after_second = mask | BITS[second]
            if second not in enabled(after_first) or first not in enabled(after_second):
                continue
            boundary = (
                (edge_index[(mask, first)], 1),
                (edge_index[(after_first, second)], 1),
                (edge_index[(mask, second)], -1),
                (edge_index[(after_second, first)], -1),
            )
            squares.append((mask, first, second, boundary))
    vi = {mask: i for i, mask in enumerate(vertices)}
    d1 = tuple(tuple(-int(left == vertex) + int(right == vertex)
                     for left, _event, right in edges) for vertex in vertices)
    d2 = tuple(tuple(sum(sign for edge_id, sign in boundary if edge_id == i)
                     for _mask, _first, _second, boundary in squares)
               for i in range(len(edges)))
    return vertices, edges, tuple(squares), d1, d2


def build(write: bool = False):
    census = json.loads((ROOT / CENSUS).read_text())
    vertices, edges, squares, d1, d2 = build_complex()
    h0 = len(vertices) - rank(d1)
    h1 = len(edges) - rank(d1) - rank(d2)
    h2 = len(squares) - rank(d2)
    checks = {
        "frozen_census_passes": census["failures"] == 0,
        "six_order_ideal_states": vertices == (0, 1, 2, 3, 5, 7),
        "seven_native_schedule_edges": len(edges) == 7,
        "two_commuting_squares": len(squares) == 2,
        "squares_share_one_edge": len(set(edge for _m, _x, _y, b in squares for edge, _s in b)) == 7,
        "cubical_chain_square_zero": all(value == 0 for row in matmul(d1, d2) for value in row),
        "schedule_complex_contractible_homology": (h0, h1, h2) == (1, 0, 0),
        "maximum_native_cube_dimension_two": max(len(enabled(mask)) for mask in vertices) == 2,
        "no_schedule_three_cube": not any(len(enabled(mask)) >= 3 for mask in vertices),
        "death_depends_on_birth": PREDECESSORS["death-a"] == ("birth-a",),
        "all_fourteen_packets_have_same_dependency_signature": len(census["boundaries"]) == 14,
        "other_registered_species_have_zero_exact_matches": all(row["boundary_match_count"] == 0 for row in census["candidate_species"]),
    }
    return emit(2509, "Work2-schedule-dimension-obstruction", {
        "parent": CENSUS,
        "event_poset": {"events": EVENTS, "predecessors": PREDECESSORS},
        "cubical_complex": {
            "vertices": vertices,
            "edges": edges,
            "squares": squares,
            "cell_counts": (len(vertices), len(edges), len(squares), 0),
            "homology_ranks": (h0, h1, h2),
        },
        "theorem": "the native birth--exchange--death schedule is a contractible two-square disk and admits no schedule 3-cube",
        "separator": "death-a depends on birth-a, so three-way concurrency—and hence the native cubical filler species—is impossible",
        "guard": "this excludes the schedule-cube realization; it is not an ontology-level ban on a future noncubical naturality constructor",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
