#!/usr/bin/env python3
"""Obstruction and certificate-lifetime barcodes across deep-registry filtrations."""
from __future__ import annotations

import argparse
import hashlib
import json
from fractions import Fraction as Q

from theory210_common import load as load210
from theory210_math import relative_green_complex
from theory217_h4 import _dot
from theory218_relift import global_five_completion
from theory219_stability import fraction_chain, tower
from theory220_common import ROOT, finalize_panel, load, seal, write_json


def orderings(records, addresses):
    operation = lambda a: (tuple(tuple(x) for x in records[a].get("operations", ())),
                           records[a]["kind"], a)
    constructor = lambda a: (records[a]["kind"], a)
    return {
        "global-address": sorted(addresses),
        "reverse-address": sorted(addresses, reverse=True),
        "constructor-kind": sorted(addresses, key=constructor),
        "reverse-constructor-kind": sorted(addresses, key=constructor, reverse=True),
        "operation-signature": sorted(addresses, key=operation),
        "reverse-operation-signature": sorted(addresses, key=operation, reverse=True),
        "parity-interleave": sorted(addresses, key=lambda a: (a % 2, a)),
        "mod-seven-interleave": sorted(addresses, key=lambda a: (a % 7, a)),
        "sha256-address": sorted(addresses, key=lambda a: hashlib.sha256(str(a).encode()).hexdigest()),
    }


def build(write=False):
    parabolic = load210("theory207-parabolic.json")
    client = relative_green_complex(7, parabolic["clients"][4])
    completion = global_five_completion(client)
    records, columns = completion["records"], completion["d5"]
    addresses = [i for i, row in enumerate(records) if row["fully_deep"]]
    parent = load("theory217-h4.json")
    residual = next(row for row in parent["residual_class_fillings"]
                    if row["bounded_dual_separator"] is not None)
    target = fraction_chain(residual["difference_from_frozen_relift"])
    old = fraction_chain(residual["bounded_dual_separator"]["functional"])
    towers = [tower(name, order, columns, old, target)
              for name, order in orderings(records, addresses).items()]
    bars = []
    for row in towers:
        failure = row["first_old_separator_failure_stage"]
        fill = row["first_target_fill_stage"]
        bars.append({
            "filtration": row["name"],
            "old_certificate_bar": [0, failure],
            "target_obstruction_bar": [0, fill],
            "replacement_certificate_window": [failure, fill],
            "gap_length": fill - failure,
            "terminal_rank": row["final_rank"],
            "failure_address": row["first_old_separator_failure_address"],
            "fill_address": row["first_target_fill_address"],
        })
    result = seal({
        "schema": "Theory220-deep-registry-obstruction-barcode-v1",
        "parents": {"Theory217": parent["digest"],
                    "Theory219": load("theory219-stability.json")["digest"]},
        "filtration_count": len(towers), "deep_cell_count": len(addresses),
        "bars": bars,
        "terminal_rank_profile": [row["final_rank"] for row in towers],
        "old_separator_target_pairing": str(_dot(old, target)),
        "theorem": {
            "certificate_lifetime": "the named old functional survives on stages [0,failure)",
            "obstruction_lifetime": "target nonmembership survives on stages [0,fill)",
            "strict_distinction": "failure <= fill; replacement quotient separators certify the gap",
            "terminal_invariance": "all complete orderings have the same boundary span and rank",
            "order_guard": "event coordinates are filtration-labelled, not one unlabelled persistence invariant",
        },
        "authority": "exact rational sparse elimination over nine complete permutations",
        "automatic_promotions": 0,
    })
    checks = {
        "nine_complete_filtrations": len(towers) == 9 and all(x["cell_count"] == 204 for x in towers),
        "terminal_rank_invariant": set(result["terminal_rank_profile"]) == {184},
        "all_obstructions_eventually_fill": all(x["first_target_fill_stage"] for x in towers),
        "all_named_certificates_eventually_fail": all(x["first_old_separator_failure_stage"] for x in towers),
        "certificate_never_outlives_obstruction": all(x["gap_length"] >= 0 for x in bars),
        "strict_gaps_exist": any(x["gap_length"] > 0 for x in bars),
        "replacement_separators_checked": all(
            item["separator"] is None or item["separator"]["annihilates_partial_registry"]
            for row in towers for item in row["selected_separators"]),
        "order_dependence_visible": len({(x["old_certificate_bar"][1], x["target_obstruction_bar"][1])
                                          for x in bars}) > 2,
        "nonzero_target_pairing": result["old_separator_target_pairing"] != "0",
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory220-deep-registry-obstruction-barcode-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory220-barcode.json", result)
        write_json(ROOT / "theory220-barcode-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "bars": result["bars"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
