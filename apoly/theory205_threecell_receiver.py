#!/usr/bin/env python3
"""Native commuting-cube receiver for the TL6 diamond syzygies."""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from fractions import Fraction

from theory204_k7_two_lift import (
    add_scaled,
    directed_tl_transitions,
    operations_commute,
)
from theory205_common import ROOT, finalize_panel, seal, write_json
from theory205_diamond_syzygy import IntegralEchelon, modular_rank, serial_chain
from theory205_k7_threefaces import orient_three_boundary


def parse_chain(row):
    result = {}
    for key, value in row.items():
        if isinstance(value, int):
            result[int(key)] = Fraction(value)
        else:
            numerator, denominator = value.split("/")
            result[int(key)] = Fraction(int(numerator), int(denominator))
    return result


def combine(chains, coefficients):
    result = {}
    for index, coefficient in coefficients.items():
        add_scaled(result, chains[index], coefficient)
    return result


def action_table(packet):
    transitions = directed_tl_transitions(packet)
    table = {}
    for (source, target), operations in transitions.items():
        for operation in operations:
            key = (source, operation)
            if key in table and table[key] != target:
                raise ValueError("operation action is not functional")
            table[key] = target
    return table


def apply_operations(source, operations, table):
    target = source
    for operation in operations:
        if (target, operation) not in table:
            return None
        target = table[target, operation]
    return target


def enumerate_cubes(packet, diamonds):
    table = action_table(packet)
    operations = sorted({operation for _source, operation in table})
    diamond_by_vertices = {frozenset(row["vertices"]): row["address"] for row in diamonds}
    cubes = {}
    raw_witnesses = 0
    for source in range(132):
        for triple in itertools.combinations(operations, 3):
            if not all(operations_commute(left, right)
                       for left, right in itertools.combinations(triple, 2)):
                continue
            vertices = {0: source}
            valid = True
            for mask in range(1, 8):
                selected = [triple[index] for index in range(3) if mask >> index & 1]
                outcomes = {apply_operations(source, permutation, table)
                            for permutation in itertools.permutations(selected)}
                if None in outcomes or len(outcomes) != 1:
                    valid = False
                    break
                vertices[mask] = outcomes.pop()
            if not valid or len(set(vertices.values())) != 8:
                continue
            faces = []
            for coordinate in range(3):
                for bit in (0, 1):
                    face_vertices = frozenset(
                        vertex for mask, vertex in vertices.items()
                        if (mask >> coordinate) & 1 == bit
                    )
                    if face_vertices not in diamond_by_vertices:
                        valid = False
                        break
                    faces.append(diamond_by_vertices[face_vertices])
                if not valid:
                    break
            if not valid:
                continue
            raw_witnesses += 1
            key = tuple(sorted(faces))
            witness = {
                "source": source, "operations": [list(row) for row in triple],
                "vertices": [vertices[index] for index in range(8)],
                "coordinate_faces": faces,
            }
            cubes.setdefault(key, []).append(witness)
    return cubes, raw_witnesses, operations


def build(write=False):
    packet = json.loads((ROOT / "theory204-native-k7-tl6-data.json").read_text())
    syzygy_packet = json.loads((ROOT / "theory205-diamond-syzygy.json").read_text())
    canonical_packet = json.loads((ROOT / "theory205-canonical-lift.json").read_text())
    diamonds = syzygy_packet["diamonds"]
    diamond_boundaries = [parse_chain(row["boundary"]) for row in diamonds]
    recorded_syzygies = [parse_chain(row["support"])
                          for row in syzygy_packet["syzygies"]]
    cube_families, raw_witnesses, operations = enumerate_cubes(packet, diamonds)

    cube_records, cube_boundaries = [], []
    for address, (face_key, witnesses) in enumerate(sorted(cube_families.items())):
        orientation = orient_three_boundary(face_key, diamond_boundaries)
        boundary_chain = {face: orientation[face] for face in face_key}
        cube_boundaries.append(boundary_chain)
        canonical_witness = min(witnesses,
                                key=lambda row: (row["source"], row["operations"], row["vertices"]))
        side_word = "".join(row[0] for row in canonical_witness["operations"])
        cube_records.append({
            "address": address, "diamond_faces": list(face_key),
            "boundary": serial_chain(boundary_chain),
            "canonical_witness": canonical_witness,
            "witness_count": len(witnesses), "side_word": side_word,
        })

    cube_basis = IntegralEchelon()
    cube_dependencies = []
    for index, column in enumerate(cube_boundaries):
        independent, relation = cube_basis.add(column, index)
        if not independent:
            cube_dependencies.append(relation)
    if any(combine(diamond_boundaries, row) for row in cube_boundaries):
        raise ValueError("a native cube boundary is not a diamond syzygy")
    primes = (2, 3, 5, 101, 1009)
    cube_modular = {str(p): modular_rank(cube_boundaries, len(diamonds), p) for p in primes}
    combined_modular = {
        str(p): modular_rank(cube_boundaries + recorded_syzygies, len(diamonds), p)
        for p in primes
    }

    # Extend the cube image basis by the known kernel basis.  Counting newly
    # inserted pivots computes the quotient dimension directly; reducing each
    # syzygy in isolation would stop at its first non-cube pivot and would not
    # itself form a quotient echelon basis.
    extended_basis = IntegralEchelon()
    for index, column in enumerate(cube_boundaries):
        extended_basis.add(column, ("cube", index))
    quotient_sources = []
    quotient_representatives = []
    for index, syzygy in enumerate(recorded_syzygies):
        old_pivots = set(extended_basis.rows)
        independent, _ = extended_basis.add(syzygy, ("syzygy", index))
        if independent:
            new_pivot = (set(extended_basis.rows) - old_pivots).pop()
            quotient_sources.append(index)
            quotient_representatives.append(extended_basis.rows[new_pivot][0])
    quotient_coefficients = [value for row in quotient_representatives for value in row.values()]
    first_syzygy_residual, _ = cube_basis.reduce(recorded_syzygies[0])

    # Canonical K7 secondary responses are literally zero.  The native cube
    # receiver therefore fills them without choosing a nonzero target cell.
    canonical_secondary = canonical_packet["secondary_responses"]
    canonical_zero = all(not row["diamond_chain"] for row in canonical_secondary)

    # Hostile controls: a cube with one face removed has a nonzero diamond
    # boundary, and a noncommuting operation triple is refused before any cell
    # is registered.
    deleted_face = dict(cube_boundaries[0])
    deleted_face.pop(next(iter(deleted_face)))
    deleted_residual = combine(diamond_boundaries, deleted_face)
    noncommuting_triple = (("L", 0), ("L", 1), ("R", 0))
    noncommuting_rejected = not all(
        operations_commute(left, right)
        for left, right in itertools.combinations(noncommuting_triple, 2)
    )
    spurious_square_count = syzygy_packet["hostiles"]["operation_erasure_spurious_squares"]
    side_counts = Counter(row["side_word"] for row in cube_records)
    dependency_coefficients = [value for row in cube_dependencies for value in row.values()]
    result = seal({
        "schema": "Theory205-native-TL6-three-cell-receiver-v1",
        "operations": [list(row) for row in operations],
        "raw_cube_witnesses": raw_witnesses,
        "native_cube_count": len(cube_records),
        "cube_types": dict(sorted(side_counts.items())),
        "cubes": cube_records,
        "cube_boundary_rank": len(cube_basis.rows),
        "cube_boundary_modular_ranks": cube_modular,
        "cube_relation_rank": len(cube_dependencies),
        "cube_relation_profile": {
            "all_integral": all(value.denominator == 1 for value in dependency_coefficients),
            "coefficient_set": sorted({int(value) for value in dependency_coefficients}),
            "support_min": min(map(len, cube_dependencies)),
            "support_max": max(map(len, cube_dependencies)),
        },
        "diamond_syzygy_rank": syzygy_packet["syzygy_rank"],
        "combined_modular_ranks": combined_modular,
        "residual_quotient": {
            "dimension": len(quotient_sources),
            "source_syzygies": quotient_sources,
            "representatives": [serial_chain(row) for row in quotient_representatives],
            "all_integral": all(value.denominator == 1 for value in quotient_coefficients),
            "coefficient_set": sorted({int(value) for value in quotient_coefficients}),
            "interpretation": (
                "native commuting cubes fill 421 of 435 diamond-syzygy dimensions; the residual "
                "14 dimensions require noncubical, loop-sensitive, or richer planar coherences"
            ),
        },
        "K7_three_face_verdict": {
            "canonical_response_count": len(canonical_secondary),
            "canonical_responses_zero": canonical_zero,
            "filled_by_zero_native_three_chain": len(canonical_secondary) if canonical_zero else 0,
            "perturbation_syzygy_zero_cube_fillable": not first_syzygy_residual,
            "perturbation_syzygy_zero_residual": serial_chain(first_syzygy_residual),
        },
        "additional_native_probe": {
            "neighbor_TL_three_cells_registered": 0,
            "status": "withheld",
            "missing": (
                "a full loop-weighted or planar incidence boundary for e_i e_{i+1} e_i=e_i; "
                "word equality alone does not authorize a three-cell"
            ),
        },
        "hostiles": {
            "deleted_cube_face_residual": serial_chain(deleted_residual),
            "noncommuting_triple_rejected": noncommuting_rejected,
            "operation_erasure_spurious_square_count": spurious_square_count,
        },
        "authority": "exact operation-witnessed cubical reconstruction; noncubical TL cells withheld",
    })
    checks = {
        "exactly_611_native_cubes": len(cube_records) == 611,
        "all_cube_boundaries_are_syzygies": all(not combine(diamond_boundaries, row)
                                                 for row in cube_boundaries),
        "cube_rank_421": len(cube_basis.rows) == 421 and set(cube_modular.values()) == {421},
        "cube_relation_rank_190": len(cube_dependencies) == 190,
        "cubes_plus_syzygies_span_435": set(combined_modular.values()) == {435},
        "residual_quotient_dimension_14": len(quotient_sources) == 14,
        "integral_quotient_representatives": result["residual_quotient"]["all_integral"],
        "canonical_K7_three_faces_fill_strictly_by_zero": canonical_zero and
            result["K7_three_face_verdict"]["filled_by_zero_native_three_chain"] == 120,
        "deleted_cube_face_hostile": bool(deleted_residual),
        "noncommuting_triple_hostile": noncommuting_rejected,
        "spurious_graph_squares_excluded": spurious_square_count == 84,
        "neighbor_three_cells_not_invented": result["additional_native_probe"]["status"] == "withheld",
    }
    panel = finalize_panel({
        "schema": "Theory205-three-cell-receiver-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory205-threecell-receiver.json", result)
        write_json(ROOT / "theory205-threecell-receiver-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "cube_count": result["native_cube_count"],
        "cube_rank": result["cube_boundary_rank"],
        "quotient": result["residual_quotient"]["dimension"],
        "cube_types": result["cube_types"],
        "K7_verdict": result["K7_three_face_verdict"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
