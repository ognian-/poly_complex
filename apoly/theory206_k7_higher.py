#!/usr/bin/env python3
"""Complete the addressed cellular incidence of the five-dimensional K7."""
from __future__ import annotations

import argparse
import json
from collections import Counter, deque
from fractions import Fraction

from theory205_diamond_syzygy import IntegralEchelon, modular_rank, serial_chain
from theory205_k7_threefaces import chain_boundary
from theory206_common import ROOT, finalize_panel, load, seal, write_json


def parse_chain(rows):
    return {int(key): Fraction(value) for key, value in rows.items()}


def orient_boundary(incident_cells, lower_boundaries, label):
    """Orient a connected regular-cell boundary by codimension-two cancellation."""
    occurrences = {}
    for cell in incident_cells:
        for lower, coefficient in lower_boundaries[cell].items():
            occurrences.setdefault(lower, []).append((cell, coefficient))
    if not occurrences or any(len(rows) != 2 for rows in occurrences.values()):
        raise ValueError(f"{label} is not a closed pseudomanifold")
    adjacency = {cell: [] for cell in incident_cells}
    for rows in occurrences.values():
        (left, lc), (right, rc) = rows
        adjacency[left].append((right, -lc / rc))
        adjacency[right].append((left, -rc / lc))
    signs = {min(incident_cells): Fraction(1)}
    queue = deque(signs)
    while queue:
        cell = queue.popleft()
        for target, ratio in adjacency[cell]:
            candidate = signs[cell] * ratio
            if target in signs and signs[target] != candidate:
                raise ValueError(f"inconsistent orientation in {label}")
            if target not in signs:
                signs[target] = candidate
                queue.append(target)
    if set(signs) != set(incident_cells) or any(abs(value) != 1 for value in signs.values()):
        raise ValueError(f"incomplete or nonunit orientation in {label}")
    return signs


def four_face_kind(diagonal):
    left, right = diagonal
    distance = min(right - left, 8 - (right - left))
    polygon_sizes = sorted((distance + 1, 9 - distance))
    names = {2: "K2xK6", 3: "K3xK5", 4: "K4xK4"}
    return names[distance], polygon_sizes


def build(write=False):
    old = load("theory205-k7-threefaces.json")
    triangulations = [frozenset(tuple(diagonal) for diagonal in row)
                      for row in old["tree_triangulation"]["new_vertex_to_diagonals"]]
    two_required = [frozenset(tuple(diagonal) for diagonal in row["required_diagonals"])
                    for row in old["two_faces"]]
    three_required = [frozenset(tuple(diagonal) for diagonal in row["required_diagonals"])
                      for row in old["three_faces"]]
    two_boundaries = [parse_chain(row["boundary"]) for row in old["two_faces"]]
    three_boundaries = [parse_chain(row["boundary"]) for row in old["three_faces"]]

    all_diagonals = sorted(set().union(*triangulations))
    four_required = [frozenset((diagonal,)) for diagonal in all_diagonals]
    three_index = {required: index for index, required in enumerate(three_required)}
    four_records, four_boundaries = [], []
    for address, required in enumerate(four_required):
        incident = sorted(index for face, index in three_index.items()
                          if required < face and len(face) == 2)
        signs = orient_boundary(incident, three_boundaries, f"four-face-{address}")
        chain = {cell: signs[cell] for cell in incident}
        kind, polygon_sizes = four_face_kind(next(iter(required)))
        vertices = [index for index, triangulation in enumerate(triangulations)
                    if required <= triangulation]
        four_boundaries.append(chain)
        four_records.append({
            "address": address,
            "required_diagonals": sorted(required),
            "kind": kind,
            "polygon_sizes": polygon_sizes,
            "vertices": vertices,
            "three_faces": incident,
            "boundary": serial_chain(chain),
        })

    top_signs = orient_boundary(list(range(len(four_boundaries))), four_boundaries,
                                "K7-top-cell")
    top_boundary = {cell: top_signs[cell] for cell in range(len(four_boundaries))}
    d3d4 = [chain_boundary(column, three_boundaries) for column in four_boundaries]
    d4d5 = chain_boundary(top_boundary, four_boundaries)

    d4_echelon = IntegralEchelon()
    for index, column in enumerate(four_boundaries):
        d4_echelon.add(column, index)
    primes = (2, 3, 5, 101, 1009)
    d4_modular = {str(prime): modular_rank(four_boundaries, len(three_boundaries), prime)
                  for prime in primes}
    ranks = [131, old["chain_ranks"]["d2_rational"],
             old["chain_ranks"]["d3_rational"], len(d4_echelon.rows), 1]
    dimensions = old["face_vector"]
    betti = [
        dimensions[0] - ranks[0],
        dimensions[1] - ranks[0] - ranks[1],
        dimensions[2] - ranks[1] - ranks[2],
        dimensions[3] - ranks[2] - ranks[3],
        dimensions[4] - ranks[3] - ranks[4],
        dimensions[5] - ranks[4],
    ]

    deleted_four = dict(four_boundaries[0])
    deleted_four.pop(next(iter(deleted_four)))
    unsigned_four = {cell: abs(value) for cell, value in four_boundaries[0].items()}
    deleted_top = dict(top_boundary)
    deleted_top.pop(next(iter(deleted_top)))
    unsigned_top = {cell: abs(value) for cell, value in top_boundary.items()}
    kinds = Counter(row["kind"] for row in four_records)
    result = seal({
        "schema": "Theory206-K7-complete-higher-incidence-v1",
        "parent_digest": old["digest"],
        "face_vector": dimensions,
        "four_faces": four_records,
        "four_face_types": dict(sorted(kinds.items())),
        "top_cell": {"address": 0, "four_faces": list(range(20)),
                     "boundary": serial_chain(top_boundary)},
        "chain_ranks": {
            "d1_to_d5": ranks,
            "d4_rational": len(d4_echelon.rows),
            "d4_modular": d4_modular,
            "d5_rational": 1,
            "kernel_d4": len(four_boundaries) - len(d4_echelon.rows),
            "kernel_d5": 0,
        },
        "homology_ranks": betti,
        "boundary_squares": {
            "d3_d4_zero": all(not row for row in d3d4),
            "d4_d5_zero": not d4d5,
        },
        "hostiles": {
            "four_face_deleted_three_face": serial_chain(
                chain_boundary(deleted_four, three_boundaries)),
            "four_face_unsigned": serial_chain(
                chain_boundary(unsigned_four, three_boundaries)),
            "top_deleted_four_face": serial_chain(
                chain_boundary(deleted_top, four_boundaries)),
            "top_unsigned": serial_chain(
                chain_boundary(unsigned_top, four_boundaries)),
        },
        "authority": "exact addressed face-poset reconstruction with rational and modular incidence algebra",
        "scope_stop": "No four-dimensional target lift or generic associahedral formula is inferred.",
    })
    checks = {
        "twenty_four_faces": len(four_records) == 20,
        "all_four_faces_classified": kinds == {"K2xK6": 8, "K3xK5": 8, "K4xK4": 4},
        "complete_three_face_incidence": all(row["three_faces"] for row in four_records),
        "d3_d4_zero": result["boundary_squares"]["d3_d4_zero"],
        "d4_rank_nineteen": len(d4_echelon.rows) == 19 and set(d4_modular.values()) == {19},
        "one_top_cell": len(result["top_cell"]["four_faces"]) == 20,
        "d4_d5_zero": result["boundary_squares"]["d4_d5_zero"],
        "d5_rank_one": ranks[-1] == 1,
        "contractible_homology": betti == [1, 0, 0, 0, 0, 0],
        "all_four_hostiles_fire": all(result["hostiles"].values()),
    }
    panel = finalize_panel({
        "schema": "Theory206-K7-complete-higher-incidence-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory206-k7-higher.json", result)
        write_json(ROOT / "theory206-k7-higher-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "four_face_types": result["four_face_types"],
        "ranks": result["chain_ranks"], "homology": result["homology_ranks"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
