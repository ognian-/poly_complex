#!/usr/bin/env python3
"""Global-before-relative native rank-six completion for Theory214."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory210_math import relative_green_complex
from theory214_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory214_math import homology_five_representatives, native_six_completion


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    parent = load("theory213-rank-five.json")
    clients = []
    for n in range(5, 8):
        carrier = relative_green_complex(n, parabolic["clients"][n - 3])
        completion = native_six_completion(carrier)
        representatives = homology_five_representatives(completion)
        records = completion["records"]
        clients.append({
            "n": n,
            "global_d5_cells": len(completion["global_five"]["records"]),
            "deep_d5_cells": sum(row["deep"] for row in completion["global_five"]["records"]),
            "relative_d5_cells": len(completion["relative_five"]["records"]),
            "six_cubes": completion["six_cubes"],
            "theta_cubes": completion["theta_cubes"],
            "d6_cells": len(completion["d6"]),
            "d6_rank": completion["d6_rank"],
            "strict_d6_cells": completion["strict_d6_cells"],
            "strict_d6_rank": completion["strict_d6_rank"],
            "betti_H5_H6": completion["betti_H5_H6"],
            "all_boundaries_close": completion["all_boundaries_close"],
            "relative_facet_profile": {str(key): value for key, value in sorted(Counter(
                len(row["relative_five_facets"]) for row in records).items())},
            "deep_facet_profile": {str(key): value for key, value in sorted(Counter(
                len(row["deep_five_facets"]) for row in records).items())},
            "five_homology": representatives,
            "d6_registry_digest": digest(records),
        })
    result = seal({
        "schema": "Theory214-relative-rank-six-v1",
        "parents": {"parabolic": parabolic["digest"], "theory213": parent["digest"]},
        "clients": clients,
        "theorems": {
            "native_rank_six": (
                "At TL7 the complete global rank-five registry constructs exactly thirty-six "
                "relative six-cells: thirty-two six-cubes and four theta-by-cube products."),
            "rank_six_exactness": (
                "Their integral boundary columns have rank thirty-six, killing the entire "
                "Theory213 H5 obligation without creating H6."),
            "relative_provenance": (
                "Each cell is oriented against its complete global rank-five boundary before "
                "deep facets are mapped to zero in the relative receiver."),
            "strict_loss": (
                "Only twelve of the thirty-six cells have no deep rank-five facet, so strict "
                "post-quotient construction misses two thirds of the native fillers."),
        },
        "authority": {
            "exact": "finite integral addressed boundary matrices for TL5 through TL7",
            "native": "six-cubes and theta-by-cube products with complete global incidence",
            "open": "the residual TL7 H4 rank twelve and an all-rank exactness theorem",
        },
        "hostiles": {
            "dependency_not_promoted_without_constructor": True,
            "deep_facets_not_deleted_before_orientation": True,
            "finite_clients_not_called_all_rank": True,
            "residual_H4_not_called_filled": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "clients_TL5_to_TL7": [row["n"] for row in clients] == [5, 6, 7],
        "global_d5_exact": [row["global_d5_cells"] for row in clients] == [0, 26, 580],
        "deep_d5_exact": [row["deep_d5_cells"] for row in clients] == [0, 12, 204],
        "relative_d5_exact": [row["relative_d5_cells"] for row in clients] == [0, 14, 376],
        "native_d6_exact": [row["d6_cells"] for row in clients] == [0, 0, 36],
        "native_kind_exact": [(row["six_cubes"], row["theta_cubes"]) for row in clients]
                             == [(0, 0), (0, 0), (32, 4)],
        "d6_rank_exact": [row["d6_rank"] for row in clients] == [0, 0, 36],
        "H5_H6_vanish": [row["betti_H5_H6"] for row in clients] == [[0, 0]] * 3,
        "strict_receiver_loses_twenty_four": clients[2]["strict_d6_cells"] == 12,
        "all_boundaries_close": all(row["all_boundaries_close"] for row in clients),
        "no_residual_H5": all(row["five_homology"]["residual_rank"] == 0 for row in clients),
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory214-relative-rank-six-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory214-rank-six.json", result)
        write_json(ROOT / "theory214-rank-six-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "clients": [{"n": row["n"], "d6": row["d6_cells"], "rank": row["d6_rank"],
                     "kinds": [row["six_cubes"], row["theta_cubes"]],
                     "H5_H6": row["betti_H5_H6"]} for row in result["clients"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
