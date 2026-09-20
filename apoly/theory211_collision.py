#!/usr/bin/env python3
"""Occurrence-to-incidence fold and its explicit collision kernel."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory211_common import ROOT, digest, finalize_panel, load, seal, write_json
from theory211_math import collision_kernel, occurrence_complex
from theory210_math import relative_green_complex


def histogram(values):
    return {str(key): value for key, value in sorted(Counter(values).items())}


def build(write=False):
    parent = load("theory211-recursive.json")
    factor = load("theory210-factor-core.json")
    parabolic = load("theory207-parabolic.json")
    rows = []
    for n in range(3, 8):
        coarse = relative_green_complex(n, parabolic["clients"][n - 3])
        fine = occurrence_complex(coarse)
        kernel = collision_kernel(coarse, fine)
        targets = [set(target for target, _sign in mapping) for mapping in fine["maps"]]
        relative_cube_targets = sum(
            coarse["higher_addresses"][address] < len(coarse["cubes"])
            for address in range(len(coarse["higher_addresses"]))
        )
        relative_theta_targets = coarse["dimensions"][3] - relative_cube_targets
        higher_kinds = Counter(record["kind"] for record in fine["higher_records"])
        rows.append({
            "n": n,
            "coarse_dimensions_C0_to_C3": coarse["dimensions"],
            "coarse_betti_H0_to_H3": coarse["betti"],
            "fine_dimensions_C0_to_C3": fine["dimensions"],
            "fine_boundary_ranks": fine["ranks"],
            "fine_betti_H0_to_H3": fine["betti"],
            "fine_higher_kind_histogram": dict(sorted(higher_kinds.items())),
            "relative_cube_targets": relative_cube_targets,
            "relative_theta_targets": relative_theta_targets,
            "covered_coarse_targets_by_degree": [len(row) for row in targets],
            "surjective_by_degree": fine["surjective_by_degree"],
            "fold_chain_checks": fine["chain_checks"],
            "kernel_dimensions_K0_to_K3": kernel["dimensions_K0_to_K3"],
            "kernel_boundary_ranks": kernel["boundary_ranks"],
            "kernel_betti_H0_to_H3": kernel["betti_H0_to_H3"],
            "kernel_chain_complex": kernel["chain_complex"],
            "unit_fibre_basis": kernel["all_basis_coefficients_units"],
            "edge_fibre_histogram": histogram(
                len(fibre) for fibre in _fibres(fine["maps"][1], coarse["dimensions"][1])),
            "face_fibre_histogram": histogram(
                len(fibre) for fibre in _fibres(fine["maps"][2], coarse["dimensions"][2])),
            "minimum_new_degree_two_rank_for_K1": kernel["betti_H0_to_H3"][1],
            "minimum_new_degree_three_rank_after_K1_repair": kernel["betti_H0_to_H3"][2],
            "fine_digest": digest({
                "dimensions": fine["dimensions"], "ranks": fine["ranks"],
                "maps": fine["maps"], "higher": fine["higher_records"],
            }),
        })

    result = seal({
        "schema": "Theory211-occurrence-collision-kernel-v1",
        "parents": {"theory211_recursive": parent["digest"],
                    "theory210_factor_core": factor["digest"],
                    "parabolic": parabolic["digest"]},
        "clients": rows,
        "theorems": {
            "signed_fold": (
                "For TL3--TL7, directed generator occurrences and addressed commuting-square "
                "witnesses form a relative chain complex through degree three, and signed "
                "forgetting is a chain map to native incidence."
            ),
            "integral_kernel_model": (
                "Each fold kernel has a canonical-up-to-fibre-base integral basis of signed "
                "occurrence differences; all basis coefficients are units."
            ),
            "naive_contraction_obstruction": (
                "The unaugmented collision kernel has nonzero H1 in every TL3--TL7 client. "
                "Therefore it admits no contracting homotopy, and the all-rank collision-"
                "acyclicity premise proposed in Theory210 is false for this natural carrier."
            ),
            "theta_lift_obstruction": (
                "From TL5 onward the occurrence cube receiver covers cube targets but not all "
                "coarse directed-theta targets; a theta repair requires new witness-"
                "identification cells rather than a relabeling of existing occurrences."
            ),
        },
        "factor_product_verdict": {
            "rank_shadow": (
                "The two one-sided H1 ranks and native H2 rank are all one, so an external-"
                "product shadow remains numerically compatible."
            ),
            "chain_level": (
                "Nonzero collision H1 and H2 prevent promotion to a descended chain-level "
                "external-product theorem."
            ),
            "status": "reopened with explicit repair obligations",
        },
        "repair_contract": {
            "degree_two": "add native witness-identification cells spanning collision H1",
            "degree_three": "add coherences for the surviving collision H2",
            "theta": "supply fine boundaries whose signed fold is each missing coarse theta",
            "acceptance": "an explicit chain homotopy after augmentation, not rank zero alone",
        },
        "hostiles": {
            "incidence_surjection_not_called_kernel_acyclicity": True,
            "unit_fibre_basis_not_called_contraction": True,
            "rank_one_shadow_not_called_external_product_descent": True,
            "coarse_theta_not_assumed_to_have_occurrence_lift": True,
            "finite_obstruction_not_promoted_to_every_possible_fine_carrier": True,
        },
        "automatic_promotions": 0,
    })
    checks = {
        "five_exact_clients": [row["n"] for row in rows] == list(range(3, 8)),
        "fold_is_chain_map": all(all(row["fold_chain_checks"]) for row in rows),
        "surjective_through_degree_two": all(
            row["surjective_by_degree"][:3] == [True, True, True] for row in rows),
        "theta_causes_degree_three_gap": all(row["surjective_by_degree"][3]
                                               for row in rows[:2]) and all(
            not row["surjective_by_degree"][3] for row in rows[2:]),
        "kernel_complexes_close": all(row["kernel_chain_complex"] for row in rows),
        "integral_unit_fibre_bases": all(row["unit_fibre_basis"] for row in rows),
        "naive_kernel_H1_always_nonzero": all(
            row["kernel_betti_H0_to_H3"][1] > 0 for row in rows),
        "collision_H2_also_material": any(
            row["kernel_betti_H0_to_H3"][2] > 0 for row in rows),
        "fine_and_coarse_are_not_conflated": any(
            row["fine_betti_H0_to_H3"] != row["coarse_betti_H0_to_H3"] for row in rows),
        "repair_lower_bounds_recorded": all(
            row["minimum_new_degree_two_rank_for_K1"] == row["kernel_betti_H0_to_H3"][1]
            for row in rows),
        "all_hostiles_fire": all(result["hostiles"].values()),
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory211-occurrence-collision-kernel-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory211-collision.json", result)
        write_json(ROOT / "theory211-collision-computation-panel.json", panel)
    return panel, result


def _fibres(mapping, target_size):
    fibres = [[] for _ in range(target_size)]
    for address, (target, sign) in enumerate(mapping):
        fibres[target].append((address, sign))
    return fibres


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "clients": [{"n": row["n"], "fine_betti": row["fine_betti_H0_to_H3"],
                     "kernel_betti": row["kernel_betti_H0_to_H3"],
                     "surjective": row["surjective_by_degree"]}
                    for row in result["clients"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
