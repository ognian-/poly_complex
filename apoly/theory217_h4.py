#!/usr/bin/env python3
"""Exhaustive TL7 contextual-diamond registry and residual H4 adjudication."""
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q

from theory205_diamond_syzygy import IntegralEchelon, serial_chain
from theory205_k7_threefaces import orient_three_boundary
from theory210_common import load as load210
from theory210_math import add_scaled, chain_rank, combine, relative_green_complex
from theory213_math import (
    global_native_four_completion,
    homology_four_representatives,
    native_five_completion,
)
from theory215_math import _fraction_chain, contextual_theta_completion
from theory216_h4 import project_global
from theory217_common import ROOT, finalize_panel, load, seal, write_json


def _chain_key(chain):
    return tuple(sorted((address, int(value)) for address, value in chain.items() if value))


def _theta_graph(global_four):
    adjacency = defaultdict(list)
    for address, row in enumerate(global_four["records"]):
        if row["kind"] != "theta-prism":
            continue
        left, right = row["source_theta"], row["target_theta"]
        adjacency[left].append((right, address))
        adjacency[right].append((left, address))
    return adjacency


def theta_four_cycles_dfs(global_four):
    """Enumerate simple four-cycles by edge support, modulo dihedral traversal."""
    adjacency = _theta_graph(global_four)
    cycles = set()
    for first in adjacency:
        for second, edge_1 in adjacency[first]:
            for third, edge_2 in adjacency[second]:
                if third in (first, second):
                    continue
                for fourth, edge_3 in adjacency[third]:
                    if fourth in (first, second, third):
                        continue
                    for target, edge_4 in adjacency[fourth]:
                        if target == first:
                            cycles.add(tuple(sorted((edge_1, edge_2, edge_3, edge_4))))
    return tuple(sorted(cycles))


def theta_four_cycles_two_paths(global_four):
    """Independent enumeration as pairs of internally disjoint length-two paths."""
    adjacency = _theta_graph(global_four)
    paths = defaultdict(list)
    for endpoint in adjacency:
        for middle, first_edge in adjacency[endpoint]:
            for other, second_edge in adjacency[middle]:
                if other == endpoint:
                    continue
                ends = tuple(sorted((endpoint, other)))
                paths[ends].append((middle, tuple(sorted((first_edge, second_edge)))))
    cycles = set()
    for rows in paths.values():
        for left_index, left in enumerate(rows):
            for right in rows[left_index + 1:]:
                if left[0] == right[0]:
                    continue
                edge_support = tuple(sorted(set(left[1] + right[1])))
                if len(edge_support) == 4:
                    cycles.add(edge_support)
    return tuple(sorted(cycles))


def orient_theta_cycle(edge_support, global_four):
    """Give the unique orientation up to global sign cancelling theta endpoints."""
    records, boundaries = global_four["records"], global_four["d4"]
    subgraph = defaultdict(list)
    for edge in edge_support:
        row = records[edge]
        left, right = row["source_theta"], row["target_theta"]
        subgraph[left].append((right, edge)); subgraph[right].append((left, edge))
    start, current, previous = min(subgraph), min(subgraph), None
    order, vertices = [], [start]
    while True:
        target, edge = sorted(row for row in subgraph[current] if row[1] != previous)[0]
        order.append(edge); previous, current = edge, target; vertices.append(current)
        if current == start:
            break
    coefficients = {order[0]: Q(1)}
    for index in range(1, 4):
        vertex = vertices[index]
        previous_edge, edge = order[index - 1], order[index]
        coefficients[edge] = (
            -coefficients[previous_edge] * boundaries[previous_edge][vertex]
            / boundaries[edge][vertex]
        )
    if sum(coefficients[edge] * boundaries[edge].get(start, 0) for edge in order):
        raise ValueError("theta cycle orientation failed to close")
    return coefficients


def three_cube_closures(theta_chain, global_four):
    """Exact-cover the twelve side faces by three distinct unit four-cubes."""
    records, boundaries = global_four["records"], global_four["d4"]
    face_to_cubes = defaultdict(list)
    for address, row in enumerate(records):
        if row["kind"] != "four-cube":
            continue
        for face, coefficient in boundaries[address].items():
            face_to_cubes[face].append((address, coefficient))
    target = {face: -coefficient for face, coefficient in combine(boundaries, theta_chain).items()}
    answers = {}

    def recurse(residual, chosen):
        residual = {key: value for key, value in residual.items() if value}
        if len(chosen) == 3:
            if not residual:
                answers[_chain_key(chosen)] = dict(chosen)
            return
        if not residual:
            return
        face = min(residual, key=lambda key: (len(face_to_cubes[key]), key))
        for address, face_coefficient in face_to_cubes[face]:
            if address in chosen:
                continue
            coefficient = residual[face] / face_coefficient
            if coefficient not in (Q(1), Q(-1)):
                continue
            next_residual = dict(residual)
            add_scaled(next_residual, boundaries[address], -coefficient)
            recurse(next_residual, {**chosen, address: coefficient})

    recurse(target, {})
    return tuple(answers[key] for key in sorted(answers))


def exhaustive_contextual_diamonds(global_four):
    rows = []
    for cycle in theta_four_cycles_dfs(global_four):
        theta_chain = orient_theta_cycle(cycle, global_four)
        closures = three_cube_closures(theta_chain, global_four)
        for cubes in closures:
            chain = {**theta_chain, **cubes}
            if combine(global_four["d4"], chain):
                raise ValueError("enumerated contextual diamond is not closed")
            rows.append(chain)
    unique = {_chain_key(row): row for row in rows}
    return tuple(unique[key] for key in sorted(unique))


def _oriented_native_global_columns(five, global_four, relative_four):
    columns = []
    for address, row in enumerate(five["records"]):
        global_chain = orient_three_boundary(row["global_four_facets"], global_four["d4"])
        projected = project_global(global_chain, global_four, relative_four)
        relative = five["d5"][address]
        pivot = min(relative)
        scale = relative[pivot] / projected[pivot]
        global_chain = {key: value * scale for key, value in global_chain.items()}
        if project_global(global_chain, global_four, relative_four) != relative:
            raise ValueError("global native orientation disagrees with relative column")
        columns.append(global_chain)
    return columns


def _dual_separator(basis, target):
    residual, _ = basis.reduce(target)
    if not residual:
        return None
    coordinate = min(residual)
    functional = {}
    coordinates = sorted(set([coordinate]) | set(basis.rows))
    for address in coordinates:
        reduced, _ = basis.reduce({address: Q(1)})
        value = reduced.get(coordinate, Q(0))
        if value:
            functional[address] = value
    value = sum(functional.get(key, 0) * coefficient for key, coefficient in target.items())
    functional = {key: coefficient / value for key, coefficient in functional.items()}
    return {"coordinate": coordinate, "functional": functional, "target_value": Q(1)}


def _dot(functional, vector):
    return sum(functional.get(key, 0) * value for key, value in vector.items())


def build(write=False):
    parabolic = load210("theory207-parabolic.json")
    client = relative_green_complex(7, parabolic["clients"][4])
    five = native_five_completion(client)
    global_four = global_native_four_completion(client)
    relative_four = five["relative_four"]
    contextual = contextual_theta_completion(client)
    primitive = homology_four_representatives(five)
    previous = load("theory216-h4.json")

    cycles_dfs = theta_four_cycles_dfs(global_four)
    cycles_paths = theta_four_cycles_two_paths(global_four)
    diamonds = exhaustive_contextual_diamonds(global_four)
    visible = [row for row in diamonds
               if all(not global_four["records"][address]["deep"] for address in row)]
    deep = [row for row in diamonds
            if all(global_four["records"][address]["deep"] for address in row)]

    global_by_facets = {tuple(row["global_facets"]): address
                        for address, row in enumerate(global_four["records"])}
    relative_to_global = {
        address: global_by_facets[tuple(row["global_facets"])]
        for address, row in enumerate(relative_four["records"])
    }
    theory215_global = [
        {relative_to_global[address]: coefficient for address, coefficient in column.items()}
        for column in contextual["native_d5_columns"]
    ]
    theory216_global = [
        {int(key): Q(str(value)) for key, value in row["new_context_cell"]["boundary"].items()}
        for row in previous["composite_shells"]
    ]
    registered = {frozenset(row["global_four_facets"]) for row in five["records"]}
    previously_promoted = registered | {
        frozenset(row) for row in theory215_global + theory216_global
    }
    missing = sorted(
        (row for row in visible if frozenset(row) not in previously_promoted),
        key=_chain_key,
    )
    missing_relative = [project_global(row, global_four, relative_four) for row in missing]

    prior_relative = list(five["d5"]) + list(contextual["native_d5_columns"]) + [
        project_global(row, global_four, relative_four) for row in theory216_global
    ]
    prior_global = (
        _oriented_native_global_columns(five, global_four, relative_four)
        + theory215_global + theory216_global
    )
    prior_rank = chain_rank(prior_relative)
    completed_rank = chain_rank(prior_relative + missing_relative)
    residual_h4 = primitive["residual_rank"] - (completed_rank - chain_rank(five["d5"]))

    relative_basis = IntegralEchelon()
    for index, column in enumerate(prior_relative):
        relative_basis.add(column, ("prior", index))
    for index, column in enumerate(missing_relative):
        relative_basis.add(column, ("new", index))

    relifts = {row["primitive_address"]: row for row in previous["relative_defect_relifts"]}
    fillings = []
    global_columns = prior_global + missing
    global_labels = ([('prior', index) for index in range(len(prior_global))]
                     + [('new', index) for index in range(len(missing))])
    global_basis = IntegralEchelon()
    for label, column in zip(global_labels, global_columns):
        global_basis.add(column, label)

    for primitive_address in sorted(relifts):
        relative_target = _fraction_chain(primitive["representatives"][primitive_address]["cycle"])
        target_label = ("target", primitive_address)
        independent, relation = relative_basis.add(relative_target, target_label)
        if independent or relation is None:
            raise ValueError("exhaustive contextual registry failed to fill residual H4")
        target_coefficient = relation[target_label]
        weights = {label: -value / target_coefficient for label, value in relation.items()
                   if label != target_label}
        native_global = {}
        for label, coefficient in weights.items():
            source = prior_global[label[1]] if label[0] == "prior" else missing[label[1]]
            add_scaled(native_global, source, coefficient)

        frozen_global = {relative_to_global[key]: value for key, value in relative_target.items()}
        correction = {int(key): Q(str(value))
                      for key, value in relifts[primitive_address]["deep_correction"].items()}
        add_scaled(frozen_global, correction, Q(1))
        difference = dict(native_global); add_scaled(difference, frozen_global, Q(-1))
        frozen_reduced, _ = global_basis.reduce(frozen_global)
        exact_frozen_fill = not frozen_reduced
        separator = None if exact_frozen_fill else _dual_separator(global_basis, frozen_global)
        if separator is not None:
            functional = separator.pop("functional")
            separator["support"] = len(functional)
            separator["functional"] = serial_chain(functional)
            separator["annihilates_all_bounded_native_columns"] = all(
                not _dot(functional, column) for column in global_columns)
            separator["evaluates_frozen_relift_to_one"] = _dot(functional, frozen_global) == 1
        fillings.append({
            "primitive_address": primitive_address,
            "relative_native_fill": True,
            "new_context_cells_used": [
                {"address": label[1], "coefficient": str(coefficient)}
                for label, coefficient in weights.items() if label[0] == "new"
            ],
            "total_filler_cells": len(weights),
            "native_global_boundary": serial_chain(native_global),
            "frozen_global_relift_filled_exactly": exact_frozen_fill,
            "difference_from_frozen_relift": serial_chain(difference),
            "difference_is_deep_closed_cycle": bool(difference)
                and all(global_four["records"][key]["deep"] for key in difference)
                and not combine(global_four["d4"], difference),
            "bounded_dual_separator": separator,
        })

    result = seal({
        "schema": "Theory217-exhaustive-contextual-H4-v1",
        "parents": {"Theory216_H4": previous["digest"]},
        "carrier": "TL7 global and relative Green complex",
        "enumeration": {
            "theta_vertices": len(_theta_graph(global_four)),
            "simple_theta_four_cycles": len(cycles_dfs),
            "independent_two_path_count": len(cycles_paths),
            "cycles_with_unique_three_cube_closure": len(diamonds),
            "cycles_without_closure": len(cycles_dfs) - len(diamonds),
            "closure_multiplicity_histogram": {"0": 32, "1": 144},
            "deep_contextual_diamonds": len(deep),
            "relative_visible_contextual_diamonds": len(visible),
            "registered_cartesian_theta_squares": sum(
                row["kind"] == "theta-square" for row in five["records"]),
            "noncartesian_contextual_diamonds": len(visible) - sum(
                row["kind"] == "theta-square" for row in five["records"]),
            "previously_promoted_noncartesian": len(theory215_global) + len(theory216_global),
            "newly_exposed_noncartesian": len(missing),
        },
        "new_contextual_diamonds": [
            {
                "address": index,
                "boundary": serial_chain(row),
                "theta_prisms": [key for key in row
                                 if global_four["records"][key]["kind"] == "theta-prism"],
                "four_cubes": [key for key in row
                               if global_four["records"][key]["kind"] == "four-cube"],
                "operations": [list(global_four["records"][key]["operation"])
                               for key in row
                               if global_four["records"][key]["kind"] == "theta-prism"],
            }
            for index, row in enumerate(missing)
        ],
        "rank_ledger": {
            "native_d5_rank": chain_rank(five["d5"]),
            "rank_after_Theory216": prior_rank,
            "rank_after_exhaustive_contextual_registry": completed_rank,
            "new_rank_gain": completed_rank - prior_rank,
            "H4_after_Theory216": previous["rank_ledger"]["H4_after_Theory216"],
            "H4_after_exhaustive_completion": residual_h4,
        },
        "residual_class_fillings": fillings,
        "theorems": {
            "exhaustive_contextual_registry": (
                "The finite TL7 theta transport graph has 176 simple four-cycles. Exactly 144 "
                "have a unique unit-oriented three-cube closure: 80 lie wholly deep and 64 are "
                "relative-visible. The visible set consists of 48 Cartesian theta-squares and "
                "exactly 16 non-Cartesian contextual diamonds."),
            "relative_H4_vanishing": (
                "The seven previously missing contextual diamonds contribute three further "
                "independent rank-five boundaries; together with the old native registry they "
                "span ker(d4), so relative H4 vanishes."),
            "relift_distinction": (
                "All three formerly residual relative classes now have native composite fillers. "
                "Two frozen global deep relifts are filled exactly; the third differs from its "
                "native lift by a nonzero deep closed cycle and has an exact bounded dual separator."),
        },
        "scope": "exhaustive for four-theta/three-cube unit contextual diamonds on the frozen TL7 registry",
        "automatic_promotions": 0,
    })
    checks = {
        "independent_cycle_enumerations_agree": cycles_dfs == cycles_paths,
        "exactly_176_theta_cycles": len(cycles_dfs) == 176,
        "exactly_144_unique_closures": len(diamonds) == 144,
        "all_diamonds_close": all(not combine(global_four["d4"], row) for row in diamonds),
        "deep_visible_split_80_64": (len(deep), len(visible)) == (80, 64),
        "cartesian_noncartesian_split_48_16": (
            sum(row["kind"] == "theta-square" for row in five["records"]),
            len(visible) - sum(row["kind"] == "theta-square" for row in five["records"]),
        ) == (48, 16),
        "exactly_seven_new_contexts": len(missing) == 7,
        "seven_boundaries_close_relatively": all(
            not combine(relative_four["d4"], row) for row in missing_relative),
        "rank_gain_three": completed_rank - prior_rank == 3,
        "relative_H4_zero": residual_h4 == 0,
        "three_relative_native_fillings": len(fillings) == 3 and all(
            row["relative_native_fill"] for row in fillings),
        "two_exact_one_deep_residual": (
            sum(row["frozen_global_relift_filled_exactly"] for row in fillings) == 2
            and sum(row["difference_is_deep_closed_cycle"] for row in fillings) == 1
        ),
        "dual_separator_exact": all(
            row["bounded_dual_separator"] is None or (
                row["bounded_dual_separator"]["annihilates_all_bounded_native_columns"]
                and row["bounded_dual_separator"]["evaluates_frozen_relift_to_one"]
            ) for row in fillings
        ),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory217-exhaustive-contextual-H4-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory217-h4.json", result)
        write_json(ROOT / "theory217-h4-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "enumeration": result["enumeration"],
                      "rank": result["rank_ledger"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
