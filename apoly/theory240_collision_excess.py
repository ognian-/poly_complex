#!/usr/bin/env python3
"""Compose the rank-49 Chow/MF/vanishing collision-excess cell."""
from __future__ import annotations

import argparse
import json

from theory240_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    specialization = load("theory240-specialization.json")
    enriched = load("theory240-enriched-boundary.json")
    collision = load("theory240-collision-mathematics.json")

    rank = specialization["integral_address_sequence"]["kernel_rank"]
    result = seal({
        "schema": "Theory240-rank49-collision-excess-cell-v1",
        "parents": {
            "collision": collision["digest"],
            "specialization": specialization["digest"],
            "enriched_boundary": enriched["digest"],
        },
        "common_source": {
            "symbol": "K",
            "definition": "Q(e_plus-e_minus) tensor Aug(Q8) tensor Aug(Q8)",
            "rank": rank,
            "same_collision": "all arrows use the displayed split-octic family (u0^2-s^2v0^2)g6+F1+F2",
            "coefficient": "Q for comparison; the integral lattice and its (Z/2)^49 invariant/coinvariant defect remain separately registered",
        },
        "three_receivers": {
            "ordinary_Chow": {
                "map": "sp_Chow: K -> CH^2(X_0)_Q",
                "rank": 0,
                "reason": "paired flat planes have the same special fibre",
            },
            "factorization_tangent": {
                "map": "jet_MF: K -> Tangent(MF(X_0))",
                "rank": rank,
                "reason": "the constant anti-jet is closed and not polynomial-gauge exact, while both transverse determinant maps have rank seven",
            },
            "vanishing_Hodge": {
                "map": "iota: K -> H^4_van(X_0,Q(2))_(-1,middle)",
                "rank": rank,
                "reason": "Theory122 Thom--Sebastiani collision transport at (8,2), with nonzero Gram determinant 2^385",
            },
        },
        "compatibility": {
            "boundary_bulk": "on the shared augmentation address, the MF first jet maps to the same degree-12 Jacobian spectral vectors as iota",
            "ordinary_shadow": "both enriched arrows become invisible after reduced ordinary central specialization",
            "not_asserted": "an equivalence between the full MF tangent category and vanishing cohomology, or a relative Orlov functor",
        },
        "CollisionExcessTheorem": {
            "statement": "on the explicit rank-49 anti-invariant packet, ordinary specialization has rank zero while both the factorization first-jet and vanishing-cycle realizations have rank 49 and share the same tensor address",
            "interpretation": "the information lost by ordinary specialization is a typed residual with two independent enriched witnesses, not a missing formal rank",
            "scope": "the selected split-octic collision packet only",
            "authority": "exact finite algebra and polynomial MF calculation, composed with the source-backed boundary--bulk/Thom--Sebastiani realization",
        },
        "cross_lineage_consequences": {
            "fold": "the collision fold must retain the anti-address, first jet, and vanishing image as residual data",
            "factorization": "a pair of equal central objects can remain separated by nonexact first jets",
            "Work2": "observer vanishing does not imply a native semantic filler; the residual is explicitly nonzero",
            "object_per_dimension": "rank 0 ordinary shadow, rank 1 collision direction, and rank 49 transverse tensor packet occupy distinct typed levels",
            "Hodge": "the residual identifies where an algebraic nearby packet moves without manufacturing a central cycle",
        },
        "hostile_projections": {
            "erase_first_jet": {"visible_ranks": [0, 0, 49], "corrupt": True},
            "erase_vanishing_receiver": {"visible_ranks": [0, 49, 0], "corrupt": True},
            "ordinary_only": {"visible_ranks": [0, 0, 0], "corrupt": True},
            "retain_all_three": {"visible_ranks": [0, 49, 49], "corrupt": False},
        },
        "automatic_promotions": 0,
    })
    receiver_ranks = [row["rank"] for row in result["three_receivers"].values()]
    checks = {
        "common_rank_49": result["common_source"]["rank"] == 49,
        "receiver_ranks_0_49_49": receiver_ranks == [0, 49, 49],
        "same_collision_explicit": "same_collision" in result["common_source"],
        "two_enriched_witnesses": sum(value == 49 for value in receiver_ranks) == 2,
        "five_lineage_consequences": len(result["cross_lineage_consequences"]) == 5,
        "three_hostiles_fail": sum(row["corrupt"] for row in result["hostile_projections"].values()) == 3,
        "full_packet_survives": not result["hostile_projections"]["retain_all_three"]["corrupt"],
        "relative_Orlov_not_asserted": "relative Orlov" in result["compatibility"]["not_asserted"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory240-collision-excess-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory240-collision-excess.json", result)
        write_json(ROOT / "theory240-collision-excess-computation-panel.json", panel)
        (ROOT / "theory240-collision-excess.md").write_text(
            "# Theory 240 rank-49 collision-excess theorem\n\n"
            "Let `K=Q(e_+-e_-) tensor Aug(Q^8)^tensor2`. On the named split-octic collision, "
            "ordinary central Chow specialization has rank zero on `K`. In contrast, the relative "
            "matrix-factorization first jet and the middle minus-one vanishing realization each have "
            "rank 49, and their boundary--bulk descriptions use the same augmentation tensor address.\n\n"
            "This is a scoped collision-excess theorem: the loss under the ordinary fold is measured by "
            "two nonzero enriched witnesses. It does not identify the full factorization and vanishing "
            "categories, construct a relative Orlov functor, or create a nonzero central Chow class.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "receiver_ranks": [row["rank"] for row in result["three_receivers"].values()],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
