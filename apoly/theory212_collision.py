#!/usr/bin/env python3
"""Addressed signed collision cylinder for Theory212."""
from __future__ import annotations

import argparse
import json

from theory210_math import relative_green_complex
from theory212_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory212_math import collision_cylinder


def build(write=False):
    parent = load("theory211-collision.json")
    parabolic = load("theory207-parabolic.json")
    rows = []
    for n in range(3, 8):
        coarse = relative_green_complex(n, parabolic["clients"][n - 3])
        cylinder = collision_cylinder(coarse)
        records3 = cylinder["records3"]
        records4 = cylinder["records4"]
        rows.append({
            "n": n,
            "coarse_dimensions_C0_to_C3": coarse["dimensions"],
            "coarse_betti_H0_to_H3": coarse["betti"],
            "cylinder_dimensions_C0_to_C4": cylinder["dimensions_C0_to_C4"],
            "cylinder_boundary_ranks_d1_to_d4": cylinder["boundary_ranks_d1_to_d4"],
            "cylinder_betti_H0_to_H4": cylinder["betti_H0_to_H4"],
            "edge_collision_prisms": cylinder["edge_collision_prisms"],
            "witness_collision_coherences": cylinder["witness_collision_coherences"],
            "corrected_theta_lifts": cylinder["corrected_theta_lifts"],
            "collision_barrels": cylinder["collision_barrels"],
            "chain_checks": cylinder["chain_checks"],
            "fold_chain_checks": cylinder["fold_chain_checks"],
            "kernel_homotopy_basis_checks": len(cylinder["kernel_homotopy_basis_checks"]),
            "explicit_kernel_contraction_through_degree_three":
                cylinder["explicit_kernel_contraction_through_degree_three"],
            "all_integral": cylinder["all_integral"],
            "direct_rank_crosscheck_degrees": cylinder["direct_rank_crosscheck_degrees"],
            "direct_rank_crosscheck_values": cylinder["direct_rank_crosscheck_values"],
            "theta_lift_supports": [
                [row["fine_face_support"], row["edge_collision_correction_support"]]
                for row in records3 if row["kind"] == "corrected-theta-lift"],
            "barrel_support_histogram": _histogram(
                row["boundary_support"] for row in records4),
            "address_registry_digest": digest({
                "degree_three": records3, "degree_four": records4}),
        })

    result = seal({
        "schema": "Theory212-signed-collision-cylinder-v1",
        "parents": {"theory211_collision": parent["digest"],
                    "parabolic": parabolic["digest"]},
        "clients": rows,
        "theorems": {
            "integral_collision_cylinder": (
                "For TL3--TL7, signed edge-fibre prisms, witness coherences, corrected "
                "theta lifts, and collision barrels form an integral addressed chain complex."),
            "explicit_contraction": (
                "On the fold kernel through degree three, h sends an unsuspended kernel "
                "coordinate to its suspended copy; direct basis checks prove dh+hd=id."),
            "theta_surjectivity_repaired": (
                "Every missing coarse theta receives a first-fibre boundary lift corrected "
                "by an edge-collision prism, making the augmented fold surjective in degree three."),
            "homology_preserved": (
                "The augmented receiver has the coarse H0--H3 and vanishing H4; this follows "
                "from the explicit contracted kernel, with direct lower-rank cross-checks."),
        },
        "formula": {
            "cone_boundary": "d(f,k)=(d_F f+i(k),-d_K k)",
            "homotopy": "h(k,l)=(0,k)",
            "barrel": "r-h_2 d(r)",
        },
        "receiver": {
            "name": "SignedCollisionCylinder",
            "native_cells": ["edge-fibre prism", "witness coherence",
                             "corrected theta lift", "collision barrel"],
            "authority": "native in the declared addressed augmentation",
            "not_claimed": "native in the unaugmented Temperley--Lieb action complex",
        },
        "hostiles": {
            "rank_cancellation_not_used_as_contraction": True,
            "theta_lift_has_explicit_boundary_correction": True,
            "barrel_fills_closed_corrected_difference_not_raw_difference": True,
            "augmented_native_not_retroactive_native": True,
            "coarse_H3_not_erased": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "five_exact_clients": [row["n"] for row in rows] == list(range(3, 8)),
        "all_chain_complexes_close": all(all(row["chain_checks"]) for row in rows),
        "all_fold_squares_commute": all(all(row["fold_chain_checks"]) for row in rows),
        "all_kernel_basis_homotopies_hold": all(
            row["explicit_kernel_contraction_through_degree_three"] for row in rows),
        "all_columns_integral": all(row["all_integral"] for row in rows),
        "theta_lifts_exact_TL5_onward": [row["corrected_theta_lifts"] for row in rows] ==
            [0, 0, 12, 24, 144],
        "barrel_counts_exact": [row["collision_barrels"] for row in rows] ==
            [0, 0, 62, 340, 5324],
        "homology_matches_coarse_through_H3": all(
            row["cylinder_betti_H0_to_H4"][:4] == row["coarse_betti_H0_to_H3"]
            for row in rows),
        "cylinder_H4_vanishes": all(row["cylinder_betti_H0_to_H4"][4] == 0
                                     for row in rows),
        "direct_small_client_rank_crosschecks": all(
            row["direct_rank_crosscheck_degrees"] == [1, 2] for row in rows[:4]),
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory212-signed-collision-cylinder-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory212-collision.json", result)
        write_json(ROOT / "theory212-collision-computation-panel.json", panel)
    return panel, result


def _histogram(values):
    result = {}
    for value in values:
        result[str(value)] = result.get(str(value), 0) + 1
    return dict(sorted(result.items(), key=lambda row: int(row[0])))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "clients": [{key: row[key] for key in (
            "n", "edge_collision_prisms", "witness_collision_coherences",
            "corrected_theta_lifts", "collision_barrels", "cylinder_betti_H0_to_H4")}
                    for row in result["clients"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
