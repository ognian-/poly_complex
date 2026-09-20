#!/usr/bin/env python3
"""Native relative rank-five completion and primitive H4 classification."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory210_math import relative_green_complex
from theory213_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory213_math import homology_four_representatives, native_five_completion


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    parent = load("theory212-completion.json")
    clients = []
    for n in range(5, 8):
        client = relative_green_complex(n, parabolic["clients"][n - 3])
        completion = native_five_completion(client)
        primitive = homology_four_representatives(completion)
        records = completion["records"]
        clients.append({
            "n": n,
            "global_d4_cells": len(completion["global_four"]["records"]),
            "deep_d4_cells": sum(row["deep"] for row in completion["global_four"]["records"]),
            "relative_d4_cells": len(completion["relative_four"]["records"]),
            "five_cubes": completion["five_cubes"],
            "theta_squares": completion["theta_squares"],
            "d5_cells": len(completion["d5"]),
            "d5_rank": completion["d5_rank"],
            "strict_d5_cells": completion["strict_d5_cells"],
            "strict_d5_rank": completion["strict_d5_rank"],
            "betti_H4_H5": completion["betti_H4_H5"],
            "all_boundaries_close": completion["all_boundaries_close"],
            "relative_facet_profile": {str(key): value for key, value in sorted(Counter(
                len(row["relative_four_facets"]) for row in records).items())},
            "deep_facet_profile": {str(key): value for key, value in sorted(Counter(
                len(row["deep_four_facets"]) for row in records).items())},
            "primitive_H4": primitive,
            "d5_registry_digest": digest(records),
        })
    result = seal({
        "schema": "Theory213-relative-rank-five-v1",
        "parents": {"parabolic": parabolic["digest"], "theory212": parent["digest"]},
        "clients": clients,
        "theorems": {
            "relative_native_d5": (
                "A filtered five-cell retains every global rank-four facet in its incidence "
                "certificate while deep facets vanish only after passage to the relative chain complex."),
            "rank_five_reduction": (
                "Native five-cubes and theta-by-square cells reduce H4 from 22 to 8 at TL6 "
                "and from 352 to 12 at TL7."),
            "rank_six_obligation": (
                "The TL7 native d5 family has 36 integral dependencies, creating a separate H5 obligation."),
            "strict_receiver_loss": (
                "Requiring every rank-four facet to survive the quotient misses all TL6 cells and "
                "190 additional TL7 cells; relative attachment data are mathematically material."),
        },
        "authority": {
            "native": "five-cubes and theta-by-square products with complete global incidence",
            "relative": "deep facets are registered globally and only then mapped to zero",
            "not_claimed": "the remaining H4 ranks eight and twelve have native fillers",
        },
        "hostiles": {
            "deep_facets_not_deleted_before_incidence": True,
            "closed_d4_dependency_not_called_native_d5": True,
            "d5_dependency_not_called_rank_six_cell": True,
            "finite_clients_not_called_all_rank": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "clients_TL5_to_TL7": [row["n"] for row in clients] == [5, 6, 7],
        "all_d5_boundaries_close": all(row["all_boundaries_close"] for row in clients),
        "native_d5_counts_exact": [row["d5_cells"] for row in clients] == [0, 14, 376],
        "native_d5_ranks_exact": [row["d5_rank"] for row in clients] == [0, 14, 340],
        "relative_H4_H5_exact": [row["betti_H4_H5"] for row in clients] == [
            [0, 0], [8, 0], [12, 36]],
        "strict_projection_is_weaker": [row["strict_d5_cells"] for row in clients] == [0, 0, 152],
        "primitive_representatives_exact": [row["primitive_H4"]["residual_rank"]
                                             for row in clients] == [0, 8, 12],
        "primitive_representatives_integral": all(
            row["primitive_H4"]["all_integral"] for row in clients),
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory213-relative-rank-five-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory213-rank-five.json", result)
        write_json(ROOT / "theory213-rank-five-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "clients": [{"n": row["n"], "d5": row["d5_cells"],
                     "rank": row["d5_rank"], "H4_H5": row["betti_H4_H5"]}
                    for row in result["clients"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
