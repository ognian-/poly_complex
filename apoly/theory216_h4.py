#!/usr/bin/env python3
"""Exhaustive context-lens decomposition and deep relift for TL7 residual H4."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as Q

from theory205_diamond_syzygy import IntegralEchelon, serial_chain
from theory210_common import load as load210
from theory210_math import add_scaled, chain_rank, combine, relative_green_complex
from theory213_math import global_native_four_completion, native_five_completion
from theory215_math import _fraction_chain, _simple_cycle, contextual_theta_completion
from theory216_common import ROOT, finalize_panel, load, seal, write_json


def chain_key(chain):
    return tuple(sorted((address, int(value)) for address, value in chain.items() if value))


def chain_add(left, right, scale=Q(1)):
    answer = dict(left); add_scaled(answer, right, scale); return answer


def signed_theta_pair_index(global_four):
    theta = [address for address, row in enumerate(global_four["records"])
             if row["kind"] == "theta-prism"]
    pairs = {}
    for offset, left in enumerate(theta):
        for right in theta[offset + 1:]:
            for sign_left, sign_right in itertools.product((Q(1), Q(-1)), repeat=2):
                boundary = {}
                add_scaled(boundary, global_four["d4"][left], sign_left)
                add_scaled(boundary, global_four["d4"][right], sign_right)
                pairs.setdefault(chain_key(boundary), []).append(
                    (left, sign_left, right, sign_right))
    return pairs


def is_contextual_diamond(chain, global_four):
    records = global_four["records"]
    theta = [records[address] for address in chain
             if records[address]["kind"] == "theta-prism"]
    cubes = [records[address] for address in chain
             if records[address]["kind"] == "four-cube"]
    return (
        len(chain) == 7 and len(theta) == 4 and len(cubes) == 3
        and all(abs(value) == 1 for value in chain.values())
        and _simple_cycle([(row["source_theta"], row["target_theta"]) for row in theta])
        and not combine(global_four["d4"], chain)
    )


def decompose_shell(shell, global_four, pair_index):
    records = global_four["records"]
    theta = [(address, value) for address, value in shell.items()
             if records[address]["kind"] == "theta-prism"]
    cubes = [(address, value) for address, value in shell.items()
             if records[address]["kind"] == "four-cube"]
    decompositions = {}
    for chosen_theta in itertools.combinations(theta, 2):
        for chosen_cubes in itertools.combinations(cubes, 3):
            first_base = dict(chosen_theta + chosen_cubes)
            defect = combine(global_four["d4"], first_base)
            target = chain_key({key: -value for key, value in defect.items()})
            for left, sign_left, right, sign_right in pair_index.get(target, ()):
                if left in shell or right in shell:
                    continue
                first = dict(first_base); first[left] = sign_left; first[right] = sign_right
                second = chain_add(shell, first, Q(-1))
                if not is_contextual_diamond(first, global_four) or not is_contextual_diamond(second, global_four):
                    continue
                canonical = tuple(sorted((chain_key(first), chain_key(second))))
                decompositions[canonical] = (first, second)
    return tuple(decompositions[key] for key in sorted(decompositions))


def project_global(chain, global_four, relative_four):
    relative_by_facets = {
        tuple(row["global_facets"]): address
        for address, row in enumerate(relative_four["records"])
    }
    result = {}
    for address, coefficient in chain.items():
        row = global_four["records"][address]
        if row["deep"]:
            continue
        result[relative_by_facets[tuple(row["global_facets"])]] = coefficient
    return result


def context_packet(chain, global_four):
    records = global_four["records"]
    theta = [(address, records[address]) for address in chain
             if records[address]["kind"] == "theta-prism"]
    return {
        "boundary": serial_chain(chain),
        "theta_prisms": [address for address, _row in theta],
        "four_cubes": [address for address in chain
                       if records[address]["kind"] == "four-cube"],
        "context_edges": [[row["source_theta"], row["target_theta"]]
                          for _address, row in theta],
        "transport_operations": [list(row["operation"]) for _address, row in theta],
        "globally_closed": not combine(global_four["d4"], chain),
        "constructor_qualified": is_contextual_diamond(chain, global_four),
    }


def deep_relifts(rows, relative_four, global_four, relative_to_global):
    deep = [address for address, row in enumerate(global_four["records"]) if row["deep"]]
    basis = IntegralEchelon()
    for address in deep:
        basis.add(global_four["d4"][address], address)
    answers = []
    for row in rows:
        if row["classification"] != "relative-only-cycle":
            continue
        relative = _fraction_chain(row["relative_boundary"])
        lift = {relative_to_global[address]: value for address, value in relative.items()}
        defect = combine(global_four["d4"], lift)
        label = ("target", row["primitive_address"])
        independent, relation = basis.add({key: -value for key, value in defect.items()}, label)
        if independent or relation is None:
            answers.append({"primitive_address": row["primitive_address"],
                            "solvable": False, "defect_support": len(defect)})
            continue
        target_coefficient = relation[label]
        correction = {address: -value / target_coefficient
                      for address, value in relation.items() if isinstance(address, int)}
        corrected = chain_add(lift, correction)
        answers.append({
            "primitive_address": row["primitive_address"], "solvable": True,
            "defect_support": len(defect), "correction_support": len(correction),
            "correction_coefficients": sorted({str(value) for value in correction.values()}),
            "deep_correction": serial_chain(correction),
            "corrected_support": len(corrected),
            "globally_closed": not combine(global_four["d4"], corrected),
            "status": "formal global relift; no native rank-five constructor",
        })
    return answers, {"deep_columns": len(deep), "deep_boundary_rank": len(basis.rows)}


def build(write=False):
    parabolic = load210("theory207-parabolic.json")
    client = relative_green_complex(7, parabolic["clients"][4])
    five = native_five_completion(client)
    global_four = global_native_four_completion(client)
    contextual = contextual_theta_completion(client)
    relative_four = five["relative_four"]
    global_by_facets = {tuple(row["global_facets"]): address
                        for address, row in enumerate(global_four["records"])}
    relative_to_global = {
        address: global_by_facets[tuple(row["global_facets"])]
        for address, row in enumerate(relative_four["records"])
    }
    existing_five = {frozenset(row["global_four_facets"]): (address, row["kind"])
                     for address, row in enumerate(five["records"])}
    pair_index = signed_theta_pair_index(global_four)

    shell_rows, new_global, new_relative = [], [], []
    for row in contextual["primitive_rows"]:
        if row["classification"] != "global-composite-shell":
            continue
        relative = _fraction_chain(row["relative_boundary"])
        shell = {relative_to_global[address]: value for address, value in relative.items()}
        decompositions = decompose_shell(shell, global_four, pair_index)
        if len(decompositions) != 1:
            shell_rows.append({"primitive_address": row["primitive_address"],
                               "decomposition_count": len(decompositions)})
            continue
        pair = decompositions[0]
        old = [chain for chain in pair if frozenset(chain) in existing_five]
        novel = [chain for chain in pair if frozenset(chain) not in existing_five]
        if len(old) != 1 or len(novel) != 1:
            shell_rows.append({"primitive_address": row["primitive_address"],
                               "decomposition_count": 1, "registry_split": [len(old), len(novel)]})
            continue
        old, novel = old[0], novel[0]
        shared = sorted(set(old) & set(novel))
        cancellation = all(old[address] == -novel[address] for address in shared)
        reconstructed = chain_add(old, novel)
        novel_relative = project_global(novel, global_four, relative_four)
        old_address, old_kind = existing_five[frozenset(old)]
        shell_rows.append({
            "primitive_address": row["primitive_address"], "decomposition_count": 1,
            "old_native_cell": old_address, "old_native_kind": old_kind,
            "old_boundary": serial_chain(old), "new_context_cell": context_packet(novel, global_four),
            "shared_transport_facets": shared, "shared_signs_cancel": cancellation,
            "shell_reconstructed": reconstructed == shell,
            "native_composite_filler": cancellation and reconstructed == shell,
        })
        new_global.append(novel); new_relative.append(novel_relative)

    old_rank = chain_rank(five["d5"])
    phase215_columns = contextual["native_d5_columns"]
    contextual_rank = chain_rank(five["d5"] + phase215_columns)
    completed_rank = chain_rank(five["d5"] + phase215_columns + new_relative)
    residual_h4 = contextual["old_H4"] - (completed_rank - old_rank)
    relifts, deep_audit = deep_relifts(
        contextual["primitive_rows"], relative_four, global_four, relative_to_global)

    result = seal({
        "schema": "Theory216-context-lens-H4-v1",
        "parents": {
            "Theory215_H4": load("theory215-contextual-theta-H4.json")["digest"],
            "construction_search": load("theory216-disconnected.json")["digest"],
        },
        "carrier": "TL7 relative Green complex with addressed global four-cell registry",
        "search_space": {
            "global_four_cells": len(global_four["records"]),
            "theta_prisms": sum(row["kind"] == "theta-prism" for row in global_four["records"]),
            "signed_theta_pair_boundary_keys": len(pair_index),
            "composite_shells": len(shell_rows),
        },
        "composite_shells": shell_rows,
        "rank_ledger": {
            "native_d5_rank_before_Theory215": old_rank,
            "after_five_primitive_contextual_cells": contextual_rank,
            "after_four_new_context_lenses": completed_rank,
            "new_independent_boundaries": completed_rank - contextual_rank,
            "H4_before_contextual_completion": contextual["old_H4"],
            "H4_after_Theory215": contextual["new_H4"],
            "H4_after_Theory216": residual_h4,
        },
        "relative_defect_relifts": relifts,
        "deep_registry": deep_audit,
        "theorems": {
            "composite_decomposition": (
                "Each of the four ten-facet shells is the signed boundary sum of one registered "
                "theta-square and one newly enumerated contextual theta diamond; their two shared "
                "transport facets cancel."),
            "rank_drop": (
                "The four new contextual boundaries are independent modulo the previous d5 image, "
                "so the residual H4 rank drops from seven to three."),
            "relative_relift": (
                "All three relative-only cycles admit integral unit-coefficient corrections by deep "
                "four-cells, hence globally close, but no native five-cell constructor is supplied."),
        },
        "authority": {
            "native": "four contextual diamonds and their composite five-chain fillers",
            "formal_exact": "three deep corrected global cycles",
            "open": "native rank-five fillers for the three corrected cycles",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "four_shells": len(shell_rows) == 4,
        "one_decomposition_each": all(row.get("decomposition_count") == 1 for row in shell_rows),
        "old_cells_are_theta_squares": all(row.get("old_native_kind") == "theta-square" for row in shell_rows),
        "four_new_context_cells": len(new_global) == 4 and all(is_contextual_diamond(row, global_four) for row in new_global),
        "two_shared_facets_each": all(len(row.get("shared_transport_facets", ())) == 2 for row in shell_rows),
        "shared_orientations_cancel": all(row.get("shared_signs_cancel") for row in shell_rows),
        "shells_reconstructed": all(row.get("shell_reconstructed") for row in shell_rows),
        "new_relative_boundaries_close": all(not combine(relative_four["d4"], row) for row in new_relative),
        "rank_gain_four": completed_rank - contextual_rank == 4,
        "H4_seven_to_three": (contextual["new_H4"], residual_h4) == (7, 3),
        "three_deep_relifts": len(relifts) == 3 and all(row["solvable"] for row in relifts),
        "deep_relifts_globally_close": all(row.get("globally_closed") for row in relifts),
        "unit_integral_corrections": all(row.get("correction_coefficients") == ["-1", "1"]
                                         or row.get("correction_coefficients") == ["1"]
                                         for row in relifts),
        "relifts_not_promoted": all("no native" in row.get("status", "") for row in relifts),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory216-context-lens-H4-panel-v1", "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory216-h4.json", result)
        write_json(ROOT / "theory216-h4-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "rank": result["rank_ledger"],
                      "relifts": [(row["primitive_address"], row["correction_support"])
                                  for row in result["relative_defect_relifts"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: val for key, val in panel["checks"].items() if not val}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
