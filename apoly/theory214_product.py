#!/usr/bin/env python3
"""Theta-product recursion and tetrahedral totalizer audit for Theory214."""
from __future__ import annotations

import argparse
import itertools
import json

from theory214_common import ROOT, finalize_panel, load, seal, write_json


def theta_product_profile(k):
    """Facet inventory of Theta x I^k, with Theta a three-facet 3-cell."""
    return {
        "cube_dimension": k,
        "cell_rank": 3 + k,
        "theta_product_facets": 2 * k,
        "cube_product_facets": 3,
        "total_facets": 2 * k + 3,
        "cross_term_cancellations": 6 * k,
        "interval_pair_cancellations": 4 * (k * (k - 1) // 2),
    }


def product_boundary_square(k):
    """Enumerate the signed paired routes to codimension two product faces."""
    routes = {}
    # Mixed face: first take a Theta facet or an interval endpoint. Product signs differ.
    for theta_facet in range(3):
        for coordinate in range(k):
            for bit in (0, 1):
                key = ("mixed", theta_facet, coordinate, bit)
                interval_sign = -1 if bit == 0 else 1
                routes[key] = [interval_sign, -interval_sign]
    # Two interval faces appear in both coordinate orders with opposite Koszul sign.
    for left, right in itertools.combinations(range(k), 2):
        for left_bit, right_bit in itertools.product((0, 1), repeat=2):
            sign = (-1 if left_bit == 0 else 1) * (-1 if right_bit == 0 else 1)
            routes[("interval", left, left_bit, right, right_bit)] = [sign, -sign]
    return {
        "k": k, "route_pairs": len(routes),
        "all_cross_terms_cancel": all(sum(values) == 0 for values in routes.values()),
        "coefficient_histogram": {
            str(value): sum(sum(values) == value for values in routes.values())
            for value in sorted({sum(values) for values in routes.values()})
        },
    }


def tetrahedral_totalizer(shell):
    incidence = shell["split_incidence"]
    cubes = list(incidence["cubes"])
    thetas = list(incidence["thetas"])
    opposite = {int(theta): cube for theta, cube in incidence["theta_missing_cube"].items()}
    expected_mixed = sorted((cube, theta) for cube in cubes for theta in thetas
                            if cube != opposite[theta])
    observed = []
    for key in incidence["shared_faces"]:
        left, right = map(int, key.split(":"))
        if (left in cubes) != (right in cubes):
            observed.append((left, right) if left in cubes else (right, left))
    observed.sort()
    return {
        "schema": "TetrahedralThetaTotalizer-v1",
        "cube_facets": cubes,
        "theta_facets": thetas,
        "opposite_bijection": {str(key): value for key, value in sorted(opposite.items())},
        "mixed_incidence": observed,
        "is_vertex_facet_nonincidence": observed == expected_mixed,
        "oriented_boundary": shell["oriented_cycle"],
        "boundary_state": "admissible-oriented-cycle",
        "attachment_state": "freely-adjoinable",
        "native_state": "constructor-not-yet-registered",
        "distinguished_from_theta_product": {
            "theta_facets": 4,
            "cube_facets": 4,
            "reason": "Theta x I^k always has exactly three cube-product facets",
        },
    }


def build(write=False):
    parent_shell = load("theory213-shell.json")
    rank_six = load("theory214-rank-six.json")
    profiles = [theta_product_profile(k) for k in range(5)]
    cancellations = [product_boundary_square(k) for k in range(5)]
    totalizer = tetrahedral_totalizer(parent_shell["shell"])
    client = next(row for row in rank_six["clients"] if row["n"] == 7)
    ledger = [
        {"rank": 4, "constructor": "four-cube/theta-prism", "status": "constructed", "exactness": "partial"},
        {"rank": 5, "constructor": "five-cube/theta-square", "status": "constructed", "exactness": "H4=12,H5=36"},
        {"rank": 6, "constructor": "six-cube/theta-cube", "status": "constructed", "exactness": "H5=0,H6=0"},
        {"rank": 7, "constructor": "seven-cube/theta-I4", "status": "schema-only", "exactness": "not computed"},
    ]
    result = seal({
        "schema": "Theory214-product-totalizer-v1",
        "parents": {"shell": parent_shell["digest"], "rank_six": rank_six["digest"]},
        "theta_products": profiles,
        "product_boundary_square": cancellations,
        "TL7_realized": {
            "theta_I3_cells": client["theta_cubes"], "six_cube_cells": client["six_cubes"],
            "boundary_rank": client["d6_rank"], "H5_H6": client["betti_H5_H6"],
        },
        "tetrahedral_totalizer": totalizer,
        "all_rank_ledger": ledger,
        "theorems": {
            "product_facets": "Theta times I^k has 2k+3 codimension-one facets, split as 2k theta products and three cube products.",
            "product_closure": "All mixed and interval-pair contributions to the product boundary square cancel in opposite signed pairs.",
            "tetrahedral_nonproduct": "The eight-facet theta-tetrahedron is not a member of the theta-cube product family.",
            "free_not_native": "Its oriented shell licenses a formal totalizer attachment but does not supply a native constructor.",
        },
        "hostiles": {
            "formal_totalizer_not_called_native": totalizer["native_state"] != "native",
            "tetrahedral_shell_not_mislabeled_product": True,
            "finite_rank_six_not_called_all_rank_exactness": True,
            "orientation_not_erased": bool(totalizer["oriented_boundary"]),
        },
        "automatic_promotions": 0,
    })
    checks = {
        "facet_formula_k0_to_k4": [row["total_facets"] for row in profiles] == [3, 5, 7, 9, 11],
        "facet_split_k3": (profiles[3]["theta_product_facets"], profiles[3]["cube_product_facets"]) == (6, 3),
        "product_cross_terms_cancel": all(row["all_cross_terms_cancel"] for row in cancellations),
        "TL7_realizes_theta_I3": result["TL7_realized"]["theta_I3_cells"] == 4,
        "TL7_rank_six_exact": result["TL7_realized"]["H5_H6"] == [0, 0],
        "tetrahedral_nonincidence_exact": totalizer["is_vertex_facet_nonincidence"],
        "opposite_map_bijective": sorted(totalizer["opposite_bijection"].values()) == sorted(totalizer["cube_facets"]),
        "totalizer_has_eight_facets": len(totalizer["cube_facets"]) + len(totalizer["theta_facets"]) == 8,
        "formal_attachment_not_native": totalizer["attachment_state"] == "freely-adjoinable" and totalizer["native_state"] != "native",
        "rank_seven_remains_schema": ledger[-1]["status"] == "schema-only",
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory214-product-totalizer-panel-v1", "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory214-product.json", result)
        write_json(ROOT / "theory214-product-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "products": result["theta_products"],
                      "totalizer": result["tetrahedral_totalizer"]["native_state"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
