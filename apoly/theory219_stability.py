#!/usr/bin/env python3
"""Exact deep-registry stability towers for the Theory217 separator."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory205_diamond_syzygy import IntegralEchelon, serial_chain
from theory210_common import load as load210
from theory210_math import relative_green_complex
from theory217_h4 import _dot
from theory218_relift import filler_relation, global_five_completion
from theory219_common import ROOT, finalize_panel, load, seal, write_json


def fraction_chain(packet):
    return {int(key): Q(str(value)) for key, value in packet.items()}


def serial_relation(weights):
    if weights is None:
        return None
    return [{"label": list(label), "coefficient": str(value)}
            for label, value in sorted(weights.items()) if value]


def dual_separator(basis, target):
    """Coordinate functional on the RREF quotient, normalized on target.

    Unlike the older bounded helper this implementation evaluates against the
    reduced target coefficient directly, so it is valid at every intermediate
    filtration stage (including bases with previously unseen free columns).
    """
    # IntegralEchelon.reduce intentionally stops at the first free coordinate;
    # for a filtration tower we need the full normal form across every pivot.
    residual = dict(target)
    for pivot in sorted(basis.rows):
        factor = residual.get(pivot, Q(0))
        if factor:
            row, _relation = basis.rows[pivot]
            for key, coefficient in row.items():
                updated = residual.get(key, Q(0)) - factor * coefficient
                if updated:
                    residual[key] = updated
                else:
                    residual.pop(key, None)
    if not residual:
        return None
    coordinate = min(residual)
    functional = {coordinate: Q(1)}
    # Solve l(row_p)=0 from the largest pivot downwards.
    for pivot in sorted(basis.rows, reverse=True):
        row, _relation = basis.rows[pivot]
        value = -sum(coefficient * functional.get(key, Q(0))
                     for key, coefficient in row.items() if key != pivot)
        if value:
            functional[pivot] = value
    value = _dot(functional, target)
    if not value:
        raise ValueError("normal-form coordinate failed to separate target")
    functional = {key: coefficient / value for key, coefficient in functional.items()}
    return {"coordinate": coordinate, "functional": functional, "target_value": Q(1)}


def orderings(records, deep_addresses):
    return {
        "global-address": sorted(deep_addresses),
        "constructor-kind": sorted(deep_addresses,
            key=lambda address: (records[address]["kind"], address)),
        "operation-signature": sorted(deep_addresses, key=lambda address: (
            tuple(tuple(value) for value in records[address].get("operations", ())),
            records[address]["kind"], address)),
    }


def tower(name, addresses, columns, old_functional, target):
    basis = IntegralEchelon(); rank = 0; stages = []
    first_old_break = None; first_fill = None
    for stage, address in enumerate(addresses, 1):
        value = _dot(old_functional, columns[address])
        independent, _relation = basis.add(columns[address], ("deep-five", address))
        if independent:
            rank += 1
        residual, _ = basis.reduce(target)
        filled = not residual
        if value and first_old_break is None:
            first_old_break = stage
        if filled and first_fill is None:
            first_fill = stage
        stages.append({
            "stage": stage, "global_five_address": address,
            "constructor": "added-deep-five-cell",
            "rank": rank, "rank_gain": int(independent),
            "old_separator_value": str(value),
            "old_separator_stable": first_old_break is None,
            "target_in_added_deep_span": filled,
            "target_residual_support": len(residual),
        })
    selected_stages = sorted(set(filter(lambda value: value is not None,
        (0, first_old_break - 1 if first_old_break else None, first_old_break,
         first_fill - 1 if first_fill else None, first_fill, len(addresses)))))
    separators = []
    for stage in selected_stages:
        partial = IntegralEchelon()
        for address in addresses[:stage]:
            partial.add(columns[address], ("deep-five", address))
        separator = dual_separator(partial, target)
        separators.append({
            "stage": stage, "target_in_span": separator is None,
            "separator": None if separator is None else {
                "coordinate": separator["coordinate"],
                "support": len(separator["functional"]),
                "target_value": str(separator["target_value"]),
                "functional": serial_chain(separator["functional"]),
                "annihilates_partial_registry": all(
                    not _dot(separator["functional"], columns[address])
                    for address in addresses[:stage]),
            },
        })
    fill = None
    if first_fill:
        labels = [("deep-five", address) for address in addresses[:first_fill]]
        weights = filler_relation([columns[address] for address in addresses[:first_fill]],
                                  labels, target)
        fill = serial_relation(weights)
    milestones = [row for row in stages if
                  row["stage"] in selected_stages or row["old_separator_value"] != "0"]
    return {
        "name": name, "cell_count": len(addresses), "final_rank": rank,
        "first_old_separator_failure_stage": first_old_break,
        "first_old_separator_failure_address": None if first_old_break is None
            else addresses[first_old_break - 1],
        "first_target_fill_stage": first_fill,
        "first_target_fill_address": None if first_fill is None else addresses[first_fill - 1],
        "first_fill_relation": fill, "selected_separators": separators,
        "milestones": milestones,
    }


def build(write=False):
    parabolic = load210("theory207-parabolic.json")
    client = relative_green_complex(7, parabolic["clients"][4])
    completion = global_five_completion(client)
    records, columns = completion["records"], completion["d5"]
    deep_addresses = [index for index, row in enumerate(records) if row["fully_deep"]]
    parent = load("theory217-h4.json")
    residual = next(row for row in parent["residual_class_fillings"]
                    if row["bounded_dual_separator"] is not None)
    target = fraction_chain(residual["difference_from_frozen_relift"])
    old_functional = fraction_chain(residual["bounded_dual_separator"]["functional"])
    towers = [tower(name, addresses, columns, old_functional, target)
              for name, addresses in orderings(records, deep_addresses).items()]
    full_labels = [("deep-five", address) for address in deep_addresses]
    full_fill = filler_relation([columns[address] for address in deep_addresses],
                                full_labels, target)
    violating_addresses = [address for address in deep_addresses
                           if _dot(old_functional, columns[address])]
    result = seal({
        "schema": "Theory219-deep-registry-stability-tower-v1",
        "parents": {"Theory217": parent["digest"],
                    "Theory218": load("theory218-relift.json")["digest"]},
        "scope": "204 fully deep five-cubes/theta-squares on frozen TL7 global carrier",
        "target_support": len(target), "deep_cell_count": len(deep_addresses),
        "old_separator_violating_addresses": violating_addresses,
        "towers": towers,
        "full_fill_relation": serial_relation(full_fill),
        "theorem": {
            "nested_image_monotonicity": (
                "For B_i subset B_j, span(B_i) subset span(B_j), hence target membership is monotone."),
            "annihilator_contravariance": (
                "Ann(span(B_j)) is contained in Ann(span(B_i)); a separator survives exactly "
                "until an added boundary has nonzero pairing."),
            "scope_correction": (
                "The Theory217 functional remains exact on its frozen registry and fails at the first "
                "admitted deep boundary with nonzero pairing; replacement separators exist until fill."),
        },
        "order_dependence": (
            "Failure and fill stages depend on the chosen filtration; the final span and fill do not."),
        "authority": "exact rational sparse elimination on three complete nested filtrations",
        "automatic_promotions": 0,
    })
    checks = {
        "exactly_204_deep_cells": len(deep_addresses) == 204,
        "known_four_separator_violations": violating_addresses == [188, 192, 559, 560],
        "three_complete_towers": len(towers) == 3 and all(row["cell_count"] == 204 for row in towers),
        "rank_184_all_orders": all(row["final_rank"] == 184 for row in towers),
        "separator_event_detected_all_orders": all(row["first_old_separator_failure_stage"]
                                                     for row in towers),
        "target_event_detected_all_orders": all(row["first_target_fill_stage"] for row in towers),
        "target_membership_monotone": all(
            not any(a["target_in_added_deep_span"] and not b["target_in_added_deep_span"]
                    for a, b in zip(row["milestones"], row["milestones"][1:]))
            for row in towers),
        "replacement_separators_exact": all(
            item["separator"] is None or item["separator"]["annihilates_partial_registry"]
            for row in towers for item in row["selected_separators"]),
        "full_fill_exists": full_fill is not None,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-deep-registry-stability-tower-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-stability.json", result)
        write_json(ROOT / "theory219-stability-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "violations": result["old_separator_violating_addresses"],
                      "towers": [{key: row[key] for key in
                                  ("name", "final_rank", "first_old_separator_failure_stage",
                                   "first_old_separator_failure_address", "first_target_fill_stage",
                                   "first_target_fill_address")}
                                 for row in result["towers"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
