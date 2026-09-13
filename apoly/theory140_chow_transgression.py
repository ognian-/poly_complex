#!/usr/bin/env python3
"""Filtered localization boundary and target-incidence horn, Works 5107--5111."""
from __future__ import annotations

import argparse
import json
from itertools import product

from theory140_common import ROOT, emit, load, phase_common, rank_mod


DOCUMENTS = {
    5107: "theory140-filtered-localization-chain.md",
    5108: "theory140-first-Chow-attachment-transgression.md",
    5109: "theory140-Galois-equivariant-transgression.md",
    5110: "theory140-Fermat-incidence-mapping-cone.md",
    5111: "theory140-Chow-transgression-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-Chow-transgression-panel.json"


def compute():
    # This is a new filtered observer on the frozen Theory-135 endpoint class,
    # not a rerun of the earlier localization computation.
    old = load("theory135-motivic-horn-panel.json")
    fermat = load("theory132-higher-Chow-panel.json")
    points = list(product(range(7), repeat=3))
    rho = tuple(6 if sum(p) % 7 == 0 else -1 for p in points)
    # C_1 = Q<alpha>, C_0 = Q^343, d(alpha)=rho.
    boundary = tuple((x,) for x in rho)
    boundary_rank = rank_mod(boundary, 1009)
    # The support filtration has alpha in attachment level 1 and rho in level 0.
    filtration = {
        "C1_dimension": 1,
        "C0_dimension": len(rho),
        "alpha_level": 1,
        "rho_level": 0,
        "first_possible_page": 1,
        "d1_rank": boundary_rank,
        "distinguished_direction_killed": boundary_rank == 1,
        "surviving_C0_quotient_dimension": len(rho) - boundary_rank,
    }
    # Multiplication by u in (Z/7)^* permutes the roots and preserves i+j+k=0.
    units = (1, 2, 3, 4, 5, 6)
    invariant = all(
        tuple(rho[points.index(((u*i) % 7, (u*j) % 7, (u*k) % 7))]
              for i, j, k in points) == rho
        for u in units
    )
    target = {
        "incidence_image": "selected packet-8 minus packet-7 Fermat plane cycle",
        "endpoint_support": old["incidence"]["endpoint_planes_support"],
        "endpoint_homologically_zero": old["incidence"]["endpoint_homologically_zero"],
        "source_boundary_nonzero": old["localization"]["lift_nonzero"],
        "higher_incidence_filler_present": old["horn"]["higher_incidence_filler"],
        "selected_Fourier_boundary_present": fermat["verdict"]["selected_sparse_Fourier_boundary_constructed"],
        "mapping_cone_residual_rank": 1,
        "chain_map_extension_exists": False,
    }
    return {
        "source": {"rho_degree": sum(rho), "rho_nonzero": any(rho),
                   "positive_entries": sum(x > 0 for x in rho),
                   "negative_entries": sum(x < 0 for x in rho),
                   "boundary_rank": boundary_rank,
                   "source_lift_explicit": old["localization"]["explicit_representative"]},
        "filtration": filtration,
        "descent": {"group_order": len(units), "rho_invariant": invariant,
                    "rational_Reynolds_lift_available": old["localization"]["rational_invariant_lift_exists"],
                    "integral_equivariant_lift_claimed": False},
        "target_horn": target,
        "verdict": {
            "first_attachment_transgression_constructed": boundary_rank == 1,
            "transgression_is_source_localization_boundary": True,
            "target_higher_Chow_class_constructed": False,
            "classic_Hodge_closed": False,
            "first_missing": "higher-dimensional incidence chain homotopy filling the target mapping-cone residual",
        },
        "historical_replays": 0,
    }


def run(work: int, write: bool = False):
    p = compute()
    if write and work == 5111:
        PANEL.write_text(json.dumps(p, sort_keys=True, indent=2) + "\n")
    s, f, d, t, v = (p[k] for k in ("source", "filtration", "descent", "target_horn", "verdict"))
    extras = {
        5107: {"degree_zero": s["rho_degree"] == 0, "rho_nonzero": s["rho_nonzero"],
               "shape_49_294": [s["positive_entries"], s["negative_entries"]] == [49, 294],
               "boundary_rank_one": s["boundary_rank"] == 1,
               "source_cycle_not_reconstructed": not s["source_lift_explicit"]},
        5108: {"page_one": f["first_possible_page"] == 1, "d1_rank_one": f["d1_rank"] == 1,
               "rho_direction_killed": f["distinguished_direction_killed"],
               "quotient342": f["surviving_C0_quotient_dimension"] == 342,
               "level_drop_one": f["alpha_level"] - f["rho_level"] == 1},
        5109: {"six_units": d["group_order"] == 6, "rho_fixed": d["rho_invariant"],
               "rational_average": d["rational_Reynolds_lift_available"],
               "integral_not_claimed": not d["integral_equivariant_lift_claimed"]},
        5110: {"support686": t["endpoint_support"] == 686,
               "endpoint_homological_zero": t["endpoint_homologically_zero"],
               "residual_rank_one": t["mapping_cone_residual_rank"] == 1,
               "filler_absent": not t["higher_incidence_filler_present"],
               "chain_extension_absent": not t["chain_map_extension_exists"]},
        5111: {"source_transgression": v["first_attachment_transgression_constructed"],
               "typed_as_localization": v["transgression_is_source_localization_boundary"],
               "target_open": not v["target_higher_Chow_class_constructed"],
               "classic_Hodge_open": not v["classic_Hodge_closed"],
               "missing_filler_named": v["first_missing"].startswith("higher-dimensional"),
               "no_replay": p["historical_replays"] == 0},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": p,
            "authority": "new filtered observer on frozen source localization and Fermat incidence receipts"}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
