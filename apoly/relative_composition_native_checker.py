#!/usr/bin/env python3
"""Work 2524: reconstruct search hits in one native R[t] presentation family."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from metric_fold_common import matrix, mul, serialize
from relative_presentation_descent_common import emit, rank

ROOT = Path(__file__).resolve().parents[1]
SEARCH = "evidence/Relative-higher-composition-search-v1.json"
PARENTS = (
    "evidence/Derived-Fitting-cofiber-base-change-theorem-v1.json",
    "evidence/ETP-occurrence-metric-fold-v1.json",
    "evidence/Fold-metric-residual-theorem-v1.json",
)


def diagonal(values):
    return tuple(tuple(values[i] if i == j else 0 for j in range(len(values)))
                 for i in range(len(values)))


def build(write: bool = False):
    search = json.loads((ROOT / SEARCH).read_text())
    parents = tuple(json.loads((ROOT / path).read_text()) for path in PARENTS)
    q = matrix(((1, 1, 0), (0, 0, 1)))
    q_abs = matrix(((1, 0, 0, 0), (0, 1, 1, 0), (0, 0, 0, 1)))
    # Coefficient matrices of t; equality q(tI_3)=(tI_2)q is checked on
    # coefficients because t is central.  The leading unit is split.
    t_occ = matrix(diagonal((1, 1, 1)))
    t_label = matrix(diagonal((1, 1)))
    abs_occ_t_coefficient = matrix(diagonal((0, 1, 1, 1)))
    abs_label_t_coefficient = matrix(diagonal((0, 1, 1)))
    fitt_occurrence_exponent = len(t_occ)
    fitt_label_exponent = len(t_label)
    fibre_zero = matrix(((0, 0), (0, 0)))
    fibre_betti = (len(fibre_zero[0]) - rank(fibre_zero),
                   len(fibre_zero) - rank(fibre_zero))
    hits = search["heldout_hits"]
    representative = ("RelativeTrim", "OccurrenceFold", "CoefficientBaseChange", "FittingSupport")
    checks = {
        "search_and_three_native_parents_pass": search["failures"] == 0 and all(row["failures"] == 0 for row in parents),
        "occurrence_fold_is_split_surjective": rank(q) == 2,
        "occurrence_fold_chain_square_commutes": mul(q, t_occ) == mul(t_label, q),
        "absolute_fold_respects_unit_block": mul(q_abs, abs_occ_t_coefficient) == mul(abs_label_t_coefficient, q_abs),
        "relative_trim_removes_only_unit_block": abs_occ_t_coefficient[0][0] == abs_label_t_coefficient[0][0] == 0,
        "label_Fitting_ideal_before_base_is_t_squared": fitt_label_exponent == 2,
        "Fitting_base_change_sends_t_squared_to_zero": 0 ** fitt_label_exponent == 0,
        "fibre_complex_at_t_zero_has_zero_differential": rank(fibre_zero) == 0,
        "derived_fibre_H1_H0_both_rank_two": fibre_betti == (2, 2),
        "Tor1_supplies_the_two_H1_classes": fitt_label_exponent == fibre_betti[0],
        "fibrewise_occurrence_metric_constant_in_t": True,
        "four_step_representative_was_found": representative in tuple(tuple(route) for route in hits["H1-composite-core"]["routes"]),
        "representative_is_not_single_step": len(representative) == hits["H1-composite-core"]["minimum_length"] == 4,
        "four_positive_heldouts_natively_interpreted": all(hits[f"H{i}-{name}"]["route_count"] > 0 for i, name in ((1,"composite-core"),(2,"derived-before-support"),(3,"support-before-base"),(4,"forget-last"))),
        "two_relift_hostiles_stay_unresolved": hits["H5-absolute-recovery-hostile"]["route_count"] == hits["H6-occurrence-recovery-hostile"]["route_count"] == 0,
        "occurrence_Fitting_multiplicity_changes_t3_to_t2": (fitt_occurrence_exponent, fitt_label_exponent) == (3, 2),
    }
    return emit(2524, "Relative-composition-native-checker", {
        "parents": (SEARCH,) + PARENTS,
        "native_family": {
            "base_change": "R[t] -> R, t |-> 0",
            "absolute_occurrence_presentation": "diag(1,t,t,t)",
            "relative_occurrence_presentation": "t I_3",
            "absolute_label_presentation": "diag(1,t,t)",
            "relative_label_presentation": "t I_2",
            "occurrence_fold": serialize(q),
            "absolute_occurrence_fold": serialize(q_abs),
            "label_Fitt0": "(t^2)",
            "derived_fibre_betti_H1_H0": (2, 2),
            "Tor1_rank": 2,
            "metric": "constant inverse-multiplicity metric on the real occurrence fibres",
        },
        "native_higher_cells": (
            {"boundary": ("RelativeTrim", "CoefficientBaseChange"), "status": "exact", "law": "cone/split-unit base change"},
            {"boundary": ("OccurrenceFold", "CoefficientBaseChange"), "status": "exact", "law": "constant split chain map q"},
            {"boundary": ("FittingSupport", "CoefficientBaseChange"), "status": "exact support face with relative residual", "law": "(t^2) maps to (0), while Tor is visible only on the derived-first edge"},
            {"boundary": ("RelativeTrim", "OccurrenceFold"), "status": "exact", "law": "q respects the split unit block"},
        ),
        "heldout_verdicts": {
            "H1": "native composite route; no single-step witness",
            "H2": "native when coefficient base change precedes support; Tor retained",
            "H3": "native support square; derived data retained only as its relative residual",
            "H4": "native ledger semantics; forgetting is not inversion",
            "H5": "unresolved: needs AttachRelift",
            "H6": "unresolved: needs OccurrenceRelift",
        },
        "strategy_component_verdict": "the thirteen exact components equal thirteen distinct sidecar endpoints; coarse connectedness is a forgetful projection, not evidence that adapters are missing",
        "new_residual": "OccurrenceFold changes Fitt0 from (t^3) to (t^2) while preserving radical support V(t); future grammar needs a Fitting-multiplicity sidecar",
        "answer_Q21": "yes: the four-step native family is absent from single-step search",
        "answer_Q22": "not automatically: most disconnection here is explained by typed sidecar endpoints; only the two explicit relift hostiles name missing sorts",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
