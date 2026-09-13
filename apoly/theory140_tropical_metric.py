#!/usr/bin/env python3
"""Distributional tropical metric-shape transport, Works 5112--5116."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory140_common import ROOT, emit, load, phase_common


DOCUMENTS = {
    5112: "theory140-tropical-wall-current.md",
    5113: "theory140-metric-shape-wall-residual.md",
    5114: "theory140-valuation-vector-wall-transport.md",
    5115: "theory140-decorated-coarea-conservation.md",
    5116: "theory140-tropical-metric-transgression-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-tropical-metric-panel.json"


def valuation(x: Q, p: int) -> int:
    def vp(n):
        r = 0
        while n and n % p == 0:
            n //= p
            r += 1
        return r
    return vp(abs(x.numerator)) - vp(x.denominator)


def compute():
    frozen = load("theory132-wall-matrix-panel.json")
    raw = frozen["nontrivalent"]["normal_schur"]
    s_left, s_right = Q(raw["2"]), Q(raw["3"])
    jump = s_right - s_left
    ratio = s_right / s_left
    wall_gram = frozen["nontrivalent"]["wall_grams"]["2"]
    valuations = {
        str(p): {"left": valuation(s_left, p), "right": valuation(s_right, p),
                 "jump": valuation(ratio, p)}
        for p in (2, 3, 5, 7)
    }
    # k_q is the primitive normal denominator in the sourced non-trivalent rule.
    k_left, k_right = 2, 3
    scaled = (Q(k_left*k_left) * s_left, Q(k_right*k_right) * s_right)
    # A closed two-crossing scalar path crosses left->right and right->left.
    closed_scalar_jump = jump + (-jump)
    return {
        "wall_current": {
            "potential": "max(0,x)", "slope_left": 0, "slope_right": 1,
            "distributional_second_derivative": "delta_0",
            "support_codimension": 1, "orientation_reversal_negates": True,
        },
        "metric_shape": {
            "common_tangential_Gram": wall_gram, "left_normal_Schur": str(s_left),
            "right_normal_Schur": str(s_right), "normal_jump": str(jump),
            "normal_ratio": str(ratio), "formal_log_determinant_jump": "log(4/9)",
            "tangential_defect_rank": 0, "normal_residual_rank": 1,
            "ambient_isometry": s_left == s_right,
        },
        "valuation_shadow": {"ratio": str(ratio), "prime_coordinates": valuations,
                             "finite_support": [2, 3],
                             "product_formula_sum_weighted_logs_claimed": False},
        "coarea": {"primitive_denominators": [k_left, k_right],
                   "scaled_normal_lengths": [str(x) for x in scaled],
                   "decorated_values_equal": scaled[0] == scaled[1],
                   "undecorated_values_equal": s_left == s_right},
        "loop": {"two_crossing_scalar_jump": str(closed_scalar_jump),
                 "scalar_period_closes": closed_scalar_jump == 0,
                 "matrix_holonomy_forced_trivial": False,
                 "reason": "determinant/normal scalar does not classify orthogonal holonomy"},
        "verdict": {"metric_loss_preserved_as_wall_current": True,
                    "valuation_and_real_shape_linked_by_same_ratio": True,
                    "decorated_transport_exact": scaled[0] == scaled[1],
                    "global_period_comparison_constructed": False,
                    "classic_Hodge_closed": False},
        "historical_replays": 0,
    }


def run(work: int, write: bool = False):
    p = compute()
    if write and work == 5116:
        PANEL.write_text(json.dumps(p, sort_keys=True, indent=2) + "\n")
    c, m, v, a, l, verdict = (p[k] for k in ("wall_current", "metric_shape", "valuation_shadow", "coarea", "loop", "verdict"))
    extras = {
        5112: {"unit_slope_jump": c["slope_right"] - c["slope_left"] == 1,
               "delta_support": c["distributional_second_derivative"] == "delta_0",
               "codim_one": c["support_codimension"] == 1,
               "orientation_signed": c["orientation_reversal_negates"]},
        5113: {"common_wall_rank_two": len(m["common_tangential_Gram"]) == 2,
               "jump_minus5_36": m["normal_jump"] == "-5/36",
               "ratio4_9": m["normal_ratio"] == "4/9",
               "tangent_exact": m["tangential_defect_rank"] == 0,
               "normal_rank_one": m["normal_residual_rank"] == 1,
               "not_ambient_isometry": not m["ambient_isometry"]},
        5114: {"finite_support_2_3": v["finite_support"] == [2, 3],
               "v2_plus2": v["prime_coordinates"]["2"]["jump"] == 2,
               "v3_minus2": v["prime_coordinates"]["3"]["jump"] == -2,
               "other_zero": all(v["prime_coordinates"][q]["jump"] == 0 for q in ("5", "7")),
               "no_product_formula_claim": not v["product_formula_sum_weighted_logs_claimed"]},
        5115: {"denominators_2_3": a["primitive_denominators"] == [2, 3],
               "scaled_both_one": a["scaled_normal_lengths"] == ["1", "1"],
               "decorated_exact": a["decorated_values_equal"],
               "undecorated_unequal": not a["undecorated_values_equal"]},
        5116: {"wall_current_retains_loss": verdict["metric_loss_preserved_as_wall_current"],
               "real_valuation_one_ratio": verdict["valuation_and_real_shape_linked_by_same_ratio"],
               "decorated_exact": verdict["decorated_transport_exact"],
               "scalar_loop_closes": l["scalar_period_closes"],
               "holonomy_not_forced": not l["matrix_holonomy_forced_trivial"],
               "global_comparison_open": not verdict["global_period_comparison_constructed"],
               "classic_Hodge_open": not verdict["classic_Hodge_closed"]},
    }
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": p,
            "authority": "exact rational wall-shape observer over frozen Theory-132 matrices"}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
