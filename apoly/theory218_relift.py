#!/usr/bin/env python3
"""Complete deep global five-cell registry and classify the TL7 relift defect."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as Q

from theory204_k7_two_lift import operations_commute
from theory205_diamond_syzygy import IntegralEchelon, serial_chain
from theory205_k7_threefaces import orient_three_boundary
from theory210_common import load as load210
from theory210_math import add_scaled, chain_rank, combine, relative_green_complex
from theory211_math import _cube_vertices, coarse_higher_metadata
from theory213_math import (
    _image_theta, _image_vertices, global_native_four_completion,
)
from theory218_common import ROOT, finalize_panel, load, seal, write_json


def global_five_completion(client):
    """Enumerate five-cubes and theta-squares before quotienting deep cells.

    Theory213 intentionally retained only cells with a nonzero relative boundary.
    Here fully deep cells are legitimate because the receiver is the global pair.
    """
    action, operations = client["action"], client["action"]["operations"]
    global_four = global_native_four_completion(client)
    global_cube = {
        frozenset(row["vertices"]): address
        for address, row in enumerate(global_four["records"])
        if row["kind"] == "four-cube"
    }
    records, columns, seen = [], [], set()

    def register(kind, facets, metadata):
        facets = tuple(sorted(set(facets)))
        if facets in seen:
            return False
        try:
            signs = orient_three_boundary(facets, global_four["d4"])
        except ValueError:
            return False
        if combine(global_four["d4"], signs):
            raise ValueError("global five-cell boundary does not close")
        seen.add(facets)
        records.append({
            "kind": kind, "global_four_facets": facets,
            "fully_deep": all(global_four["records"][key]["deep"] for key in facets),
            **metadata,
        })
        columns.append(signs)
        return True

    for source in range(len(action["diagrams"])):
        for five_operations in itertools.combinations(operations, 5):
            if not all(operations_commute(left, right)
                       for left, right in itertools.combinations(five_operations, 2)):
                continue
            vertices = _cube_vertices(action, source, five_operations)
            if vertices is None:
                continue
            facets = []
            for coordinate in range(5):
                for bit in (0, 1):
                    key = frozenset(value for mask, value in vertices.items()
                                    if (mask >> coordinate) & 1 == bit)
                    if key not in global_cube:
                        facets = []
                        break
                    facets.append(global_cube[key])
                if not facets:
                    break
            if len(facets) == 10:
                register("five-cube", facets, {
                    "source": source, "operations": five_operations,
                    "vertices": tuple(sorted(vertices.values())),
                })

    _cubes, thetas = coarse_higher_metadata(client)
    theta_by_shape = {
        (tuple(row["endpoints"]), tuple(row["intermediates"])): row for row in thetas
    }
    theta_prism = {
        (frozenset((row["source_theta"], row["target_theta"])), tuple(row["operation"])): address
        for address, row in enumerate(global_four["records"])
        if row["kind"] == "theta-prism"
    }
    for theta in thetas:
        for first, second in itertools.combinations(operations, 2):
            if not operations_commute(first, second):
                continue
            first_theta = _image_theta(theta, first, theta_by_shape, action)
            second_theta = _image_theta(theta, second, theta_by_shape, action)
            if first_theta is None or second_theta is None:
                continue
            terminal_a = _image_theta(first_theta, second, theta_by_shape, action)
            terminal_b = _image_theta(second_theta, first, theta_by_shape, action)
            if terminal_a is None or terminal_b is None or \
                    terminal_a["address"] != terminal_b["address"]:
                continue
            terminal = terminal_a
            prism_keys = [
                (frozenset((theta["address"], first_theta["address"])), tuple(first)),
                (frozenset((theta["address"], second_theta["address"])), tuple(second)),
                (frozenset((second_theta["address"], terminal["address"])), tuple(first)),
                (frozenset((first_theta["address"], terminal["address"])), tuple(second)),
            ]
            if any(key not in theta_prism for key in prism_keys):
                continue
            facets = [theta_prism[key] for key in prism_keys]
            valid = True
            for face in theta["faces"]:
                base = set(client["diamonds"]["cycles"][face])
                image_first = _image_vertices(base, first, action)
                image_second = _image_vertices(base, second, action)
                if image_first is None or image_second is None:
                    valid = False; break
                terminal_vertices = _image_vertices(image_first, second, action)
                key = None if terminal_vertices is None else frozenset(
                    base | image_first | image_second | terminal_vertices)
                if key not in global_cube:
                    valid = False; break
                facets.append(global_cube[key])
            if valid and len(set(facets)) == 7:
                register("theta-square", facets, {
                    "source_theta": theta["address"],
                    "terminal_theta": terminal["address"],
                    "operations": (first, second),
                })
    return {"global_four": global_four, "records": records, "d5": columns}


def filler_relation(columns, labels, target):
    basis = IntegralEchelon()
    for label, column in zip(labels, columns):
        basis.add(column, label)
    target_label = ("target", 0)
    independent, relation = basis.add(target, target_label)
    if independent or relation is None:
        return None
    scale = relation[target_label]
    weights = {label: -value / scale for label, value in relation.items()
               if label != target_label and value}
    rebuilt = {}
    lookup = dict(zip(labels, columns))
    for label, coefficient in weights.items():
        add_scaled(rebuilt, lookup[label], coefficient)
    if rebuilt != target:
        raise ValueError("reported deep filler does not equal target")
    return weights


def build(write=False):
    parabolic = load210("theory207-parabolic.json")
    client = relative_green_complex(7, parabolic["clients"][4])
    completion = global_five_completion(client)
    global_four = completion["global_four"]
    records, d5 = completion["records"], completion["d5"]
    deep_addresses = [index for index, row in enumerate(records) if row["fully_deep"]]
    deep_columns = [d5[index] for index in deep_addresses]
    deep_four_columns = [column for row, column in zip(global_four["records"], global_four["d4"])
                         if row["deep"]]
    parent = load("theory217-h4.json")
    residual = next(row for row in parent["residual_class_fillings"]
                    if row["bounded_dual_separator"] is not None)
    target = {int(key): Q(str(value))
              for key, value in residual["difference_from_frozen_relift"].items()}
    labels = [("deep-five", address) for address in deep_addresses]
    weights = filler_relation(deep_columns, labels, target)
    if weights is None:
        raise ValueError("coordinate-796 residual was not filled by full deep registry")
    selected = []
    for label, coefficient in sorted(weights.items(), key=lambda row: row[0][1]):
        address = label[1]; row = records[address]
        selected.append({
            "global_five_address": address, "coefficient": str(coefficient),
            "kind": row["kind"], "source": row.get("source"),
            "operations": [list(value) for value in row.get("operations", ())],
            "boundary": serial_chain(d5[address]),
        })
    old_functional = {int(key): Q(str(value)) for key, value in
                      residual["bounded_dual_separator"]["functional"].items()}
    violating = [
        {"global_five_address": address,
         "functional_value": str(sum(old_functional.get(key, 0) * value
                                      for key, value in d5[address].items()))}
        for address in deep_addresses
        if sum(old_functional.get(key, 0) * value for key, value in d5[address].items())
    ]
    d4_rank = chain_rank(global_four["d4"])
    d5_rank = chain_rank(d5)
    deep_d4_rank = chain_rank(deep_four_columns)
    deep_d5_rank = chain_rank(deep_columns)
    result = seal({
        "schema": "Theory218-deep-global-relift-classification-v1",
        "parent": parent["digest"],
        "global_registry": {
            "C4": len(global_four["d4"]), "rank_d4": d4_rank,
            "kernel_d4": len(global_four["d4"]) - d4_rank,
            "C5": len(d5), "rank_d5": d5_rank,
            "bounded_H4": len(global_four["d4"]) - d4_rank - d5_rank,
            "bounded_H5": len(d5) - d5_rank,
            "five_cubes": sum(row["kind"] == "five-cube" for row in records),
            "theta_squares": sum(row["kind"] == "theta-square" for row in records),
        },
        "deep_registry": {
            "C4": len(deep_four_columns), "rank_d4": deep_d4_rank,
            "kernel_d4": len(deep_four_columns) - deep_d4_rank,
            "C5": len(deep_columns), "rank_d5": deep_d5_rank,
            "bounded_H4": len(deep_four_columns) - deep_d4_rank - deep_d5_rank,
            "bounded_H5": len(deep_columns) - deep_d5_rank,
        },
        "coordinate_796_classification": {
            "old_separator_scope": "Theory217 bounded registry omitting fully deep five-cells",
            "target_support": len(target), "full_deep_fill_exists": True,
            "filler_cell_count": len(selected), "filler": selected,
            "old_separator_violated_by_new_columns": violating,
            "conclusion": (
                "The 24-cell relift difference is the boundary of six fully deep five-cubes. "
                "The coordinate-796 functional separated only the smaller registry and does "
                "not descend across full deep completion."),
        },
        "scope": "five-cubes and theta-squares on the frozen TL7 global Green carrier",
        "automatic_promotions": 0,
    })
    checks = {
        "global_580_cells": len(d5) == 580,
        "global_split_488_92": (result["global_registry"]["five_cubes"],
                                  result["global_registry"]["theta_squares"]) == (488, 92),
        "deep_204_cells": len(deep_columns) == 204,
        "all_global_boundaries_close": all(not combine(global_four["d4"], row) for row in d5),
        "six_deep_cells_fill_target": len(selected) == 6 and filler_relation(
            [d5[row["global_five_address"]] for row in selected],
            [("selected", index) for index in range(len(selected))], target) is not None,
        "unit_filler_coefficients": {row["coefficient"] for row in selected} <= {"1", "-1"},
        "old_separator_scope_breaks": bool(violating),
        "deep_H4_nonnegative": result["deep_registry"]["bounded_H4"] >= 0,
        "global_H4_nonnegative": result["global_registry"]["bounded_H4"] >= 0,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-deep-global-relift-classification-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-relift.json", result)
        write_json(ROOT / "theory218-relift-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "global": result["global_registry"],
                      "deep": result["deep_registry"],
                      "filler_cells": result["coordinate_796_classification"]["filler_cell_count"]},
                     indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
