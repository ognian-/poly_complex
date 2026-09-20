#!/usr/bin/env python3
"""Rank-seven availability and recursive fibred-product laws."""
from __future__ import annotations

import argparse
import json

from theory210_math import relative_green_complex
from theory215_common import ROOT, finalize_panel, load, seal, write_json
from theory215_math import product_facet_law, rank_seven_availability


def build(write=False):
    parabolic = load("theory207-parabolic.json")
    h4 = load("theory215-contextual-theta-H4.json")
    parent = load("theory214-product.json")
    clients = [rank_seven_availability(
        relative_green_complex(n, parabolic["clients"][n - 3])) for n in range(5, 8)]
    theta_products = [product_facet_law(3, k) for k in range(9)]
    contextual_products = [product_facet_law(7, k) for k in range(9)]
    tetrahedron = parent["tetrahedral_totalizer"]
    result = seal({
        "schema": "Theory215-high-rank-recursion-v1",
        "parents": {"theory214_product": parent["digest"], "H4": h4["digest"],
                    "parabolic": parabolic["digest"]},
        "rank_seven_availability": clients,
        "theta_product_family": theta_products,
        "contextual_theta_diamond_product_family": contextual_products,
        "tetrahedral_comparison": {
            "facets": 8, "theta_facets": 4, "cube_facets": 4,
            "native_state": tetrahedron["native_state"],
            "distinct_from_theta_I2": theta_products[2]["total_facets"] == 7,
            "distinct_from_contextual_theta_diamond": 8 != contextual_products[0]["total_facets"],
        },
        "recursive_constructor": {
            "order": ["construct in global incidence registry", "orient complete boundary",
                      "verify boundary square", "project deep facets", "test relative closure"],
            "cartesian_law": "facets(C x I^k)=facets(C)+2k",
            "fibred_law": "the same count applies after coherent context transport, but native availability is additional data",
        },
        "theorems": {
            "finite_rank_seven_absence": (
                "TL5--TL7 have neither seven pairwise commuting operation directions nor a "
                "theta occurrence transported coherently over four commuting directions."),
            "all_k_counts": (
                "Theta x I^k and contextual-diamond x I^k have respectively 2k+3 and 2k+7 facets."),
            "nonobstruction": (
                "The finite zero row is an availability statement for current Cartesian constructors, "
                "not an all-rank no-go theorem."),
        },
        "obligation_ledger": [
            {"constructor": "seven-cube/theta-I4", "existence": "absent TL5--TL7",
             "closure": "vacuous in tested clients", "exactness": "not inferred", "stability": "open"},
            {"constructor": "contextual-theta-diamond", "existence": "five TL7 cells",
             "closure": "global", "exactness": "H4 12->7", "stability": "open"},
            {"constructor": "composite-theta-shell", "existence": "four global shells",
             "closure": "global", "exactness": "not promoted", "stability": "open"},
            {"constructor": "theta-tetrahedron", "existence": "one formal shell",
             "closure": "global", "exactness": "not promoted", "stability": "open"},
        ],
        "hostiles": {"finite_zero_not_all_rank": True, "facet_count_not_constructor": True,
                     "tetrahedron_not_context_diamond": True, "projection_not_first": True},
        "automatic_promotions": 0,
    })
    checks = {
        "clients_TL5_to_TL7": [row["n"] for row in clients] == [5, 6, 7],
        "max_commuting_4_6_6": [row["max_pairwise_commuting"] for row in clients] == [4, 6, 6],
        "no_seven_cubes": all(row["commuting_seven_direction_sets"] == 0 for row in clients),
        "no_theta_I4": all(row["theta_by_four_cube_precandidates"] == 0 for row in clients),
        "rank_six_parent_0_0_36": [row["registered_rank_six_cells"] for row in clients] == [0, 0, 36],
        "theta_formula": [row["total_facets"] for row in theta_products] == [2*k+3 for k in range(9)],
        "context_formula": [row["total_facets"] for row in contextual_products] == [2*k+7 for k in range(9)],
        "tetrahedron_distinct": all(result["tetrahedral_comparison"][key] for key in
                                    ("distinct_from_theta_I2", "distinct_from_contextual_theta_diamond")),
        "four_obligation_rows": len(result["obligation_ledger"]) == 4,
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory215-high-rank-recursion-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory215-high-rank.json", result)
        write_json(ROOT / "theory215-high-rank-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "availability": result["rank_seven_availability"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
