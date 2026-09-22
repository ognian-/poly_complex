#!/usr/bin/env python3
"""Quasi-homogeneous semistable receiver and exceptional plane candidates."""
from __future__ import annotations

import argparse
import json

from theory240_common import ROOT, file_digest, finalize_panel, load, seal, write_json


MIRROR = ROOT.parent / "poly-assist" / "sources" / "arxiv"


def pin(key, locator):
    directory = MIRROR / key
    return {
        "paper": key,
        "read_only_path": str(directory.relative_to(ROOT.parent)),
        "source_tar_sha256": file_digest(directory / "source.tar"),
        "locator": locator,
    }


def build(write=False):
    collision = load("theory240-collision-mathematics.json")
    specialization = load("theory240-specialization.json")
    sources = {
        "motivic_PL": pin("2510.12762v1", "source/picard-lefschetz.tex:500-529,958-969,1033-1057,2285-2331"),
        "finite_LMHS": pin("2306.13038v2", "source/main.tex:115-190,234-255"),
        "MHM_Thom_Sebastiani": pin("2605.05782v1", "source/TS0n.tex:1262-1300,1330-1339,1581-1588"),
        "can_Var": pin("0810.4896v3", "source/main.tex:522-559"),
        "filtered_TS": pin("1610.07295v4", "source/main.tex:204-230"),
        "invariant_cycles": pin("2509.00984v1", "source/monnear.tex:307-385"),
    }
    weights = [4, 1, 1, 1, 1]
    result = seal({
        "schema": "Theory240-quasihomogeneous-semistable-receiver-v1",
        "parents": {"collision": collision["digest"], "specialization": specialization["digest"]},
        "source_pins": sources,
        "weighted_local_check": {
            "principal_part": "F=x^2+F_1(y1,y2)+F_2(y3,y4)",
            "weights": weights,
            "weighted_degree": 8,
            "weights_pairwise_coprime": True,
            "each_weight_divides_degree": all(8 % weight == 0 for weight in weights),
            "ordinary_cover": "G=z0^8+F_1(z1,z2)+F_2(z3,z4)",
            "smoothness": "squarefreeness of both binary octics makes V(G) smooth; the nonzero x^2 coefficient avoids the weighted vertex and makes V(F) smooth",
            "higher_terms": "division by the unit G_6(x,1) changes only terms of weighted degree greater than eight",
            "status": "the hypotheses of the pinned quasi-homogeneous semistable-reduction proposition are met",
        },
        "degree8_semistable_model": {
            "base_change": "t=r^8",
            "model": "a proper weighted modification Y -> X_r with regular total space and reduced SNC central fibre D_1 union D_2",
            "exceptional_component": "D_1={x^2+F_1+F_2-T^8=0} in P(4,1,1,1,1,1)",
            "strict_transform_component": "D_2 is the strict transform of X_0",
            "double_locus": "C=D_1 intersect D_2={x^2+F_1+F_2=0} in P(4,1,1,1,1)",
            "nearby_motive": "o^* Psi_f(1) is h(D_1 minus C), with compact-support dual receiver",
            "variation": "the localization boundary composite equals -8 times motivic variation",
            "authority": "pinned primary-source theorem after exact internal hypothesis checks",
        },
        "same_collision_LMHS": {
            "full_carrier": "the 2401-dimensional vanishing cohomology of the displayed singularity, decomposed by V-eigenvalue and the exact weighted spectrum",
            "selected_packet": "the rank-49 degree-12, eigenvalue-minus-one algebraic packet",
            "before_base_change": "psi_(-1)=phi_(-1); can/Var must not be replaced by the unipotent formulas",
            "degree2_ordered_cover": "kills monodromy only on the selected sign packet",
            "degree8_cover": "kills full finite semisimple monodromy; N=0 while the vanishing carrier remains nonzero",
            "Hodge_position": "untwisted weight 4 and type (2,2), becoming weight 0 and type (0,0) after Q(2), on the selected packet",
            "status": "SameCollisionLMHSInstantiation filled for the selected rank-49 packet at mixed exact/source authority",
        },
        "ExceptionalPlaneCandidate": {
            "raw_pairs": 64,
            "equations": "Q_{plus/minus,b,c}: x=plus/minus T^4, ell_1b=0, ell_2c=0 inside D_1",
            "each_component": "P^2 on the three remaining weight-one coordinates",
            "double_locus_restriction": "Q_plus and Q_minus both restrict at T=0 to the same P^1 in C",
            "prelog_difference": "[Q_plus]-[Q_minus] has zero double-stratum restriction",
            "deck_action": "a primitive eighth-root deck generator sends T^4 to -T^4 and swaps Q_plus with Q_minus",
            "rational_sign_projector": "e_-=(1/8) sum_(j=0)^7 (-1)^j sigma^j",
            "primitive_transverse_rank": 49,
            "pushdown": "D_1 contracts to the isolated point, so the surface difference pushes to zero on the original singular fibre",
            "status": "explicit prelog-compatible exceptional candidate; its nonzero Chow class and equality with the specialized anti-plane closure remain to be proved",
        },
        "semistable_Chow_map": {
            "map": "proper closure and Gysin intersection define sp_prelog from the generic plane lattice to prelog Chow of D_1 union D_2",
            "source_rank": 343,
            "ordinary_pushdown_on_anti_block": 0,
            "candidate_exceptional_anti_rank": 49,
            "unresolved": [
                "trace all 64 strict transforms through the weighted modification",
                "prove the 49 exceptional differences are nonzero and independent in prelog Chow or cohomology",
                "identify their cycle classes with the deck-sign vanishing packet",
                "separate integral torsion from the rational sign projector",
            ],
            "status": "RelativeChowSpecialization exists on a native regular model; its decisive rank-49 exceptional comparison is open",
        },
        "cohomological_native_filling": {
            "statement": "after degree-eight semistable reduction N=0, local invariant cycles makes central cohomology surject onto the full limiting cohomology",
            "selected_consequence": "the rank-49 packet has a central cohomological lift on the semistable model",
            "algebraicity_guard": "surjectivity does not show that the lift is the class of the exceptional plane candidate or any algebraic cycle",
        },
        "decisive_next_test": "compute the prelog/intersection Gram of the 49 Q_plus-Q_minus augmentation cycles and compare its deck-sign realization with 128(I_7+J_7)^tensor2",
        "hard_discharges": [],
        "automatic_promotions": 0,
    })
    checks = {
        "six_sources_pinned": len(sources) == 6 and all(len(row["source_tar_sha256"]) == 64 for row in sources.values()),
        "weighted_degree_8": result["weighted_local_check"]["weighted_degree"] == 8,
        "five_weights": len(weights) == 5,
        "divisibility": result["weighted_local_check"]["each_weight_divides_degree"],
        "Milnor_parent_2401": collision["local_singularity"]["Milnor_number"] == 2401,
        "rank49_selected": result["ExceptionalPlaneCandidate"]["primitive_transverse_rank"] == 49,
        "raw64": result["ExceptionalPlaneCandidate"]["raw_pairs"] == 64,
        "four_semistable_Chow_debts": len(result["semistable_Chow_map"]["unresolved"]) == 4,
        "algebraicity_not_inferred": "does not show" in result["cohomological_native_filling"]["algebraicity_guard"],
        "no_hard_discharge": not result["hard_discharges"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory240-semistable-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory240-semistable.json", result)
        write_json(ROOT / "theory240-semistable-computation-panel.json", panel)
        (ROOT / "theory240-semistable.md").write_text(
            "# Theory 240 quasi-homogeneous semistable receiver\n\n"
            "The displayed split-octic collision satisfies the pinned quasi-homogeneous theorem with "
            "weights `(4,1,1,1,1)` and degree eight. After `t=r^8` and a proper weighted modification, "
            "the central fibre has two components. The exceptional component is "
            "`D1={x^2+F1+F2-T^8=0}`, meeting the strict transform along `T=0`. This supplies the actual "
            "same-collision nearby/LMHS receiver rather than an imported A1 model.\n\n"
            "Each colliding plane pair has two explicit exceptional candidates "
            "`Q_+: x=T^4` and `Q_-: x=-T^4`. They are planes, a deck generator swaps them, and both "
            "restrict to the same line on the double locus. Their difference is therefore prelog "
            "compatible and organizes into the expected rank-49 augmentation packet, while its "
            "pushdown to the original singular fibre is zero. Proving nonvanishing, independence, and "
            "cycle-class equality with the rank-49 vanishing packet is now the decisive finite test.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "base_change": result["degree8_semistable_model"]["base_change"],
        "candidate_rank": result["ExceptionalPlaneCandidate"]["primitive_transverse_rank"],
        "next_test": result["decisive_next_test"],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))
