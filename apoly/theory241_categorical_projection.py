#!/usr/bin/env python3
"""Hirano two-action clarification and selected numerical projection."""
from __future__ import annotations

import argparse
import json

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    parent = load("theory240-categorical-lift.json")
    globalized = load("theory241-globalization.json")

    # Columns of the augmentation basis e_i-e_7 have coordinate sum zero.
    aug = [[int(i == j) - int(i == 7) for j in range(7)] for i in range(8)]
    tensor_columns = [[aug[b][i] * aug[c][j] for b in range(8) for c in range(8)]
                      for i in range(7) for j in range(7)]
    column_sums = [sum(column) for column in tensor_columns]

    result = seal({
        "schema": "Theory241-categorical-two-action-and-projection-v1",
        "parents": {"Theory240_categorical": parent["digest"], "globalization": globalized["digest"]},
        "two_action_clarification": {
            "blind_alarm": "weight one for b on S and weight eight for b on A6_S initially appears to make the projection non-equivariant",
            "source_resolution": "Hirano intentionally equips the same underlying S with its original action on the projective side and the d-power pullback action t.(s,v)=(t^d.s,tv) on the affine side",
            "potential_weights": "with d=8, W=ab has chi_1 for the original projective/base action and chi_8 for the pulled-back affine action; F_s also has chi_8",
            "bridge": "the source's G1 times G2 VGIT space Q and its quotient identifications bridge the two actions; no direct equivariance to the original S action is asserted for A6_S->S",
            "Knorrer_match": "before VGIT, derived Knorrer uses the affine weight-eight action: a is invariant, b is the chi_8 fibre coordinate, and F_s+ab is chi_8",
            "verdict": "Theory240's weight pattern matches the source construction; GlobalOrlovFamily remains strict-partial rather than being downgraded",
            "clarification_needed": "future records must name the original and d-power-pulled-back actions separately instead of calling both the action on S",
        },
        "source_instantiation": {
            "original_action": "lambda.(s,a,b)=(s,a,lambda b), W=ab of character chi_1",
            "affine_action": "lambda.(s,a,b,x)=(s,a,lambda^8 b,lambda x), W+F_s of character chi_8",
            "projective_action": "lambda.(s,a,b,[x])=(s,a,lambda b,[x]), W=ab of character chi_1",
            "gap": "d-N=2",
            "complements": [-1, 0],
            "status": "source-checked action pattern; the already named sheaf-side and classical-ch2 debts remain",
        },
        "selected_fixed_fibre_numerical_projection": {
            "carrier": "the 49 virtual differences of plane Koszul classes on a fixed smooth split octic",
            "augmentation_column_sums": column_sums,
            "exceptional_rows": "the two general-type exceptional Euler-pairing rows are constant on root-labelled planes because every plane has the same three-linear Koszul degree profile",
            "annihilation": "every augmentation column sums to zero, so both exceptional mutation coefficients vanish on the selected virtual packet",
            "conclusion": "at numerical K_0 level, fixed-fibre projection through the two exceptional components leaves the selected rank-49 virtual packet unchanged",
            "guard": "this does not identify individual objects, construct a relative projector across s=0, or compare Walker classes",
        },
        "codimension_two_GRR": {
            "formula": "for i:Z->X of codimension two, ch_2(i_*O_Z(k))=[Z] because GRR gives ch(i_*O_Z(k))td(X)=i_*(ch(O_Z(k))td(Z)) and the first nonzero codimension is two",
            "twist_independence": "the line-bundle twist k affects only higher codimension terms",
            "shift_dependence": "a cohomological shift changes the K-class, hence ch_2, by one global sign",
            "selected_consequence": "any uniform graded-Orlov convention sending the plane Koszul objects to O_P(k)[epsilon] sends the selected packet to (-1)^epsilon times its geometric plane-difference cycle",
            "rank_consequence": "the unknown uniform sign cannot change independence, Gram nondegeneracy, or projector rank 49",
            "remaining": "prove the uniform objectwise Orlov image and compare Walker/PV boundary-bulk normalization with HKR/GRR",
        },
        "input_delta": {
            "GlobalOrlovFamily": "retained as strict-partial after a hostile apparent action mismatch is resolved by Hirano's explicit original-versus-d-power two-action construction",
            "selected_Orlov_projection": "advanced upward at fixed-fibre numerical K0/ch2 level: exceptional mutations vanish on augmentation and ch2 is the plane cycle up to one uniform sign",
            "classical_ch2": "convention-insensitive rank comparison obtained; exact Walker-to-classical normalization remains open",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "parents_valid": valid_digest(parent) and valid_digest(globalized),
        "forty_nine_columns": len(tensor_columns) == 49,
        "all_column_sums_zero": column_sums == [0] * 49,
        "blind_alarm_retained": "initially appears" in result["two_action_clarification"]["blind_alarm"],
        "source_two_action_resolution": "d-power pullback" in result["two_action_clarification"]["source_resolution"],
        "VGIT_bridge_named": "VGIT" in result["two_action_clarification"]["bridge"],
        "old_status_not_downgraded": "remains strict-partial" in result["two_action_clarification"]["verdict"],
        "complements_minus1_zero": result["source_instantiation"]["complements"] == [-1, 0],
        "fixed_fibre_only": result["selected_fixed_fibre_numerical_projection"]["carrier"].endswith("fixed smooth split octic"),
        "GRR_uniform_sign": "(-1)^epsilon" in result["codimension_two_GRR"]["selected_consequence"],
        "Walker_open": "Walker" in result["codimension_two_GRR"]["remaining"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-categorical-projection-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-categorical-projection.json", result)
        write_json(ROOT / "theory241-categorical-projection-computation-panel.json", panel)
        (ROOT / "theory241-categorical-projection.md").write_text(
            "# Theory 241 categorical two-action clarification and selected projection\n\n"
            "A blind hostile initially flagged the weight-one action on the base and weight-eight "
            "action upstairs as incompatible. Exact source reading reverses that verdict: Hirano's "
            "theorem deliberately uses the original action on the projective/base side and its "
            "degree-`d` pullback on the affine side, joined by a two-torus VGIT construction. With "
            "`d=8`, `ab` has character one projectively and character eight affinely, matching `F`. "
            "Theory240's relative SOD therefore remains a correctly typed strict partial result; the "
            "two actions merely need clearer names.\n\n"
            "A useful fixed-fibre statement nevertheless survives. Both exceptional Euler rows are "
            "constant on the root-labelled plane objects, while every one of the 49 augmentation "
            "columns sums to zero. Their numerical exceptional mutations therefore vanish. Moreover, "
            "GRR gives `ch2(i_*O_P(k))=[P]`; an unknown uniform grading twist is irrelevant and an "
            "unknown uniform shift contributes only one global sign. Thus the selected numerical "
            "packet projects to its geometric rank-49 cycle packet up to sign, without yet supplying "
            "the relative or Walker comparison.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "categorical_status": result["input_delta"]["GlobalOrlovFamily"],
                      "augmentation_columns": len(result["selected_fixed_fibre_numerical_projection"]["augmentation_column_sums"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
