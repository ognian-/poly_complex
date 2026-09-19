#!/usr/bin/env python3
"""Canonical addressed K7 two-lift and its secondary three-response."""
from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction

from theory204_k7_two_lift import add_scaled, chain_vertex_boundary_zero
from theory205_common import ROOT, finalize_panel, seal, write_json
from theory205_diamond_syzygy import IntegralEchelon, modular_rank, serial_chain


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


def make_basis(columns, order):
    basis = IntegralEchelon()
    for index in order:
        basis.add(columns[index], index)
    return basis


def solve(basis, target):
    residual, negative_solution = basis.reduce(target)
    solution = {key: -value for key, value in negative_solution.items() if value}
    return residual, solution


def build(write=False):
    packet = json.loads((ROOT / "theory204-native-k7-tl6-data.json").read_text())
    syzygy_packet = json.loads((ROOT / "theory205-diamond-syzygy.json").read_text())
    k7_packet = json.loads((ROOT / "theory205-k7-threefaces.json").read_text())
    diamonds = syzygy_packet["diamonds"]
    diamond_boundaries = [parse_chain(row["boundary"]) for row in diamonds]
    source_two_boundaries = [parse_chain(row["boundary"]) for row in k7_packet["two_faces"]]
    common_count = len(packet["common_edges"])
    rotation_only = [tuple(row) for row in packet["rotation_only_edges"]]
    paths = [{int(edge): Fraction(1) for edge in path} for path in packet["root_paths"]]
    tl_edges = [tuple(row) for row in packet["common_edges"] + packet["tl_only_edges"]]

    def transfer(source_chain):
        target = {}
        for edge, coefficient in source_chain.items():
            if edge < common_count:
                target[edge] = target.get(edge, 0) + coefficient
            else:
                left, right = rotation_only[edge - common_count]
                add_scaled(target, paths[right], coefficient)
                add_scaled(target, paths[left], -coefficient)
        return {key: value for key, value in target.items() if value}

    transferred = [transfer(column) for column in source_two_boundaries]
    orders = {
        "forward": list(range(len(diamonds))),
        "reverse": list(reversed(range(len(diamonds)))),
        "mixed-first": sorted(range(len(diamonds)),
                              key=lambda i: (not diamonds[i]["kind"].startswith("mixed"), i)),
        "same-only-first": sorted(range(len(diamonds)),
                                  key=lambda i: (diamonds[i]["kind"] != "same-only", i)),
    }
    bases = {name: make_basis(diamond_boundaries, order) for name, order in orders.items()}
    lifts = {}
    for name, basis in bases.items():
        rows = []
        for target in transferred:
            residual, filler = solve(basis, target)
            rows.append((residual, filler))
        lifts[name] = rows
    canonical = [filler for residual, filler in lifts["forward"] if not residual]
    if len(canonical) != len(transferred):
        raise ValueError("canonical basis does not fill every source two-face")

    lift_differences = {}
    for name, rows in lifts.items():
        if name == "forward":
            continue
        differences, equal = [], 0
        for canonical_row, (residual, alternative) in zip(canonical, rows):
            if residual:
                raise ValueError(f"alternative order {name} obstructs a known cycle")
            difference = dict(alternative)
            add_scaled(difference, canonical_row, -1)
            difference = {key: value for key, value in difference.items() if value}
            if not difference:
                equal += 1
            if combine(diamond_boundaries, difference):
                raise ValueError("two fillers differ outside the diamond kernel")
            differences.append(difference)
        lift_differences[name] = {
            "equal_representatives": equal,
            "changed_representatives": len(differences) - equal,
            "difference_support_total": sum(map(len, differences)),
            "difference_support_max": max(map(len, differences)),
        }

    source_three_boundaries = [parse_chain(row["boundary"])
                               for row in k7_packet["three_faces"]]
    secondary = [combine(canonical, boundary) for boundary in source_three_boundaries]
    if any(combine(diamond_boundaries, row) for row in secondary):
        raise ValueError("secondary response is not a diamond syzygy")

    recorded_syzygies = [parse_chain(row["support"])
                          for row in syzygy_packet["syzygies"]]
    syzygy_basis = make_basis(recorded_syzygies, range(len(recorded_syzygies)))
    secondary_coordinates = []
    for response in secondary:
        residual, coordinates = solve(syzygy_basis, response)
        if residual:
            raise ValueError("recorded integral kernel basis misses a secondary response")
        secondary_coordinates.append(coordinates)
    secondary_echelon = make_basis(secondary, range(len(secondary)))
    primes = (2, 3, 5, 101, 1009)
    secondary_modular = {str(p): modular_rank(secondary, len(diamonds), p) for p in primes}

    # A facewise syzygy perturbation preserves every two-boundary but need not
    # preserve the strict degree-three collapse.  This control distinguishes
    # the normalized section from a false assertion that the target kernel is
    # absent.
    perturbed_lifts = [dict(row) for row in canonical]
    add_scaled(perturbed_lifts[0], recorded_syzygies[0], 1)
    perturbed_secondary = [combine(perturbed_lifts, boundary)
                           for boundary in source_three_boundaries]
    perturbed_nonzero = sum(bool(row) for row in perturbed_secondary)
    perturbed_echelon = make_basis(perturbed_secondary, range(len(perturbed_secondary)))

    lift_coefficients = [value for row in canonical for value in row.values()]
    secondary_coefficients = [value for row in secondary for value in row.values()]
    coordinate_coefficients = [value for row in secondary_coordinates for value in row.values()]
    pivot_only = bases["forward"].selected
    reduced_basis = make_basis(diamond_boundaries, pivot_only[1:])
    deleted_obstructions = sum(bool(solve(reduced_basis, target)[0]) for target in transferred)
    noncycle = dict(transferred[0])
    noncycle.pop(next(iter(noncycle)))
    noncycle_residual, _ = solve(bases["forward"], noncycle)

    result = seal({
        "schema": "Theory205-canonical-two-lift-and-secondary-response-v1",
        "normal_form": {
            "rule": "lexicographic edge-pivot echelon over address-ordered native diamonds",
            "diamond_rank": len(bases["forward"].rows),
            "pivot_diamonds": pivot_only,
            "unit_pivots": all(abs(value) == 1 for value in bases["forward"].raw_pivots),
            "relative_canonicity": "canonical only after carrier, orientation, and address order are fixed",
        },
        "canonical_lifts": [
            {"two_face": index, "support": serial_chain(row)}
            for index, row in enumerate(canonical)
        ],
        "lift_profile": {
            "count": len(canonical), "all_integral": all(v.denominator == 1 for v in lift_coefficients),
            "coefficient_set": sorted({int(v) for v in lift_coefficients}),
            "support_min": min(map(len, canonical)), "support_max": max(map(len, canonical)),
            "support_total": sum(map(len, canonical)),
            "support_histogram": {str(k): v for k, v in sorted(Counter(map(len, canonical)).items())},
        },
        "ordering_perturbations": lift_differences,
        "torsor_verdict": (
            "for each transferred boundary, the filler set is a nonempty affine torsor over "
            "the integral 435-generator diamond kernel"
        ),
        "secondary_responses": [
            {"three_face": index, "kind": k7_packet["three_faces"][index]["kind"],
             "diamond_chain": serial_chain(row),
             "syzygy_coordinates": serial_chain(secondary_coordinates[index])}
            for index, row in enumerate(secondary)
        ],
        "secondary_profile": {
            "count": len(secondary), "rational_rank": len(secondary_echelon.rows),
            "modular_ranks": secondary_modular,
            "zero_responses": sum(not row for row in secondary),
            "diamond_support_min": min(map(len, secondary)),
            "diamond_support_max": max(map(len, secondary)),
            "diamond_support_total": sum(map(len, secondary)),
            "all_integral": all(v.denominator == 1 for v in secondary_coefficients + coordinate_coefficients),
            "diamond_coefficient_set": sorted({int(v) for v in secondary_coefficients}),
            "coordinate_coefficient_set": sorted({int(v) for v in coordinate_coefficients}),
            "interpretation": (
                "the canonical lift factors through the transferred edge boundary and therefore "
                "annihilates the complete source two-cycle space; degree three extends strictly by zero"
            ),
        },
        "syzygy_perturbation_control": {
            "perturbed_two_face": 0, "added_syzygy": 0,
            "two_boundaries_unchanged": not combine(diamond_boundaries, recorded_syzygies[0]),
            "nonzero_secondary_responses": perturbed_nonzero,
            "secondary_rank": len(perturbed_echelon.rows),
            "interpretation": (
                "strict degree-three collapse is a normalized-section property; arbitrary "
                "facewise kernel choices can activate secondary responses"
            ),
        },
        "hostiles": {
            "deleted_first_pivot_obstructed_two_faces": deleted_obstructions,
            "edge_deleted_target_is_cycle": chain_vertex_boundary_zero(noncycle, tl_edges),
            "edge_deleted_target_residual": serial_chain(noncycle_residual),
        },
        "authority": "exact integral addressed normal form; generic torsor theorem is separately formalized",
    })
    checks = {
        "all_four_orders_rank_345": all(len(basis.rows) == 345 for basis in bases.values()),
        "all_four_orders_unit_integral": all(all(abs(value) == 1 for value in basis.raw_pivots)
                                                for basis in bases.values()),
        "all_300_canonical_lifts_fill": all(
            combine(diamond_boundaries, filler) == target
            for filler, target in zip(canonical, transferred)),
        "canonical_lifts_integral": result["lift_profile"]["all_integral"],
        "alternative_orders_differ_only_by_syzygies": all(
            row["changed_representatives"] + row["equal_representatives"] == 300
            for row in lift_differences.values()),
        "all_120_secondary_responses_are_syzygies": len(secondary) == 120 and
            all(not combine(diamond_boundaries, row) for row in secondary),
        "secondary_responses_resolve_in_integral_kernel_basis": all(
            combine(recorded_syzygies, coordinates) == response
            for coordinates, response in zip(secondary_coordinates, secondary)),
        "secondary_rank_cross_checked": set(secondary_modular.values()) == {len(secondary_echelon.rows)},
        "canonical_secondary_responses_strictly_zero": not any(secondary),
        "syzygy_perturbation_preserves_d2_but_activates_d3":
            result["syzygy_perturbation_control"]["two_boundaries_unchanged"] and
            perturbed_nonzero > 0 and len(perturbed_echelon.rows) == 1,
        "deleted_pivot_hostile": deleted_obstructions > 0,
        "noncycle_hostile": not chain_vertex_boundary_zero(noncycle, tl_edges) and bool(noncycle_residual),
    }
    panel = finalize_panel({
        "schema": "Theory205-canonical-lift-panel-v1", "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory205-canonical-lift.json", result)
        write_json(ROOT / "theory205-canonical-lift-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"], "checks": panel["checks"],
        "lift_profile": result["lift_profile"],
        "secondary_profile": result["secondary_profile"],
        "perturbations": result["ordering_perturbations"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
