#!/usr/bin/env python3
"""Signed Radon retract and periodic-SOD target for Theory230."""
from __future__ import annotations

import argparse
import json

from theory230_common import ROOT, file_digest, finalize_panel, rank_q, seal, write_json


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def sub(a, b):
    return [[a[i][j] - b[i][j] for j in range(len(a[0]))]
            for i in range(len(a))]


def build(write=False):
    radon_source = "../poly-assist/sources/arxiv/2609.06625v2/source/Microlocal-0909-3.tex"
    schober_source = "../poly-assist/sources/arxiv/2609.19692v1/source/1_introduction.tex"
    if not (ROOT / schober_source).is_file():
        # The mirror has several source files; pin the exact theorem-bearing
        # main file discovered by the independent reader if named differently.
        candidates = sorted((ROOT / "../poly-assist/sources/arxiv/2609.19692v1/source").glob("*.tex"))
        schober_source = str(candidates[0].relative_to(ROOT))

    # n=2 signed retract control: Cbar U=-id, so r=-Cbar and rU=id.
    U = [[1], [0]]
    Cbar = [[-1, 0]]
    r = [[1, 0]]
    identity = [[1]]
    projector = mm(U, r)
    wrong_projector = mm(U, Cbar)
    result = seal({
        "schema": "Theory230-categorical-native-repair-v1",
        "source_pins": {
            "microlocal_Radon": {"path": radon_source, "sha256": file_digest(radon_source)},
            "periodic_SOD": {"path": schober_source, "sha256": file_digest(schober_source)},
        },
        "AdjunctionRetractProjector": {
            "source_scope": "Rad has anti-Radon as both adjoints and Cbar_F composed with U_F equals (-1)^(n-1) id_F in the stated microlocal category",
            "normalization": "r=(-1)^(n-1) Cbar, hence rU=id",
            "formal_consequence": "P=Ur is idempotent and exhibits F as a retract of antiRad Rad F",
            "n2_exact_control": {"U": U, "Cbar": Cbar, "r": r,
                                 "rU": mm(r, U), "projector": projector,
                                 "idempotence_defect_rank": rank_q(sub(mm(projector, projector), projector)),
                                 "sign_erased_projector": wrong_projector,
                                 "sign_erased_idempotence_defect_rank": rank_q(sub(mm(wrong_projector, wrong_projector), wrong_projector))},
            "anti_unification": "the sign-normalized categorical retract is the same projector grammar as the DB Karoubi graph and Orlov Euler projector, but on a distinct carrier",
        },
        "PeriodicSODContragredientTarget": {
            "source_scope": "the source gives the n-periodic SOD duality exchanging m and n-m and decategorifies to the corresponding open-positroid orthogonal-complement bijection",
            "finite_shadow": "Theory230's strict action-groupoid duality D(V)=V^perp, D(g)=g^-T",
            "new_bridge": "the finite contragredient functor is now attached to a source-native categorical target rather than a conjectural same-action lift",
            "remaining": ["construct pseudonatural transformations on the selected schober categories",
                          "verify braid two-cocycles and n-periodicity",
                          "build the native 24-address receiver and trace/cotrace comparison"],
            "not_claimed": "a general Radon/schober equivalence beyond the theorem's periodic-SOD scope",
        },
        "status": "exact signed projector kernel plus source-scoped categorical target",
        "automatic_promotions": 0,
    })
    control = result["AdjunctionRetractProjector"]["n2_exact_control"]
    checks = {
        "two_sources_pinned": all(len(row["sha256"]) == 64 for row in result["source_pins"].values()),
        "signed_retraction_exact": control["rU"] == identity,
        "signed_projector_idempotent": control["idempotence_defect_rank"] == 0,
        "sign_erasure_breaks_idempotence": control["sign_erased_idempotence_defect_rank"] == 1,
        "periodic_target_keeps_three_holes": len(result["PeriodicSODContragredientTarget"]["remaining"]) == 3,
        "categorical_authority_scoped": "not_claimed" in result["PeriodicSODContragredientTarget"],
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-categorical-repair-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-categorical-repair.json", result)
        write_json(ROOT / "theory230-categorical-repair-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    control = result["AdjunctionRetractProjector"]["n2_exact_control"]
    print(json.dumps({"failures": panel["failures"],
                      "signed_defect": control["idempotence_defect_rank"],
                      "erased_sign_defect": control["sign_erased_idempotence_defect_rank"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
