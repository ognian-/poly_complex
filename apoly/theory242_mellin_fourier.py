#!/usr/bin/env python3
"""Exact phase-Fourier/Gamma observer on the selected split-octic local packet.

This checks the finite character algebra and exponent bookkeeping.  The Gamma
integral and the oriented difference-ray/slice construction are proved in
theory242-mellin-fourier.md.  A Gamma packet is not silently promoted to a
Fox H function or to a global octic period.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def root_sum8(exponent: int) -> int:
    """Exact sum of all eighth roots raised to an integer power."""
    return 8 if exponent % 8 == 0 else 0


def modes():
    return [(a, b) for a in range(7) for b in range(7)]


def build(write: bool = False):
    parent = load("theory240-collision-mathematics.json")
    selected = modes()
    degree12 = [
        (a, b, c, d)
        for a in range(7) for b in range(7)
        for c in range(7) for d in range(7)
        if a + b + c + d == 12
    ]
    gram = [
        [root_sum8(a - c) * root_sum8(b - d) for c, d in selected]
        for a, b in selected
    ]
    diagonal = all(gram[i][j] == (64 if i == j else 0)
                   for i in range(49) for j in range(49))
    averages = [root_sum8(a + 1) * root_sum8(b + 1) for a, b in selected]
    inverse_laplace_exponent = Fraction(5, 2) - 1
    # For y1^a y2^(6-a) y3^b y4^(6-b) dx dy1...dy4,
    # every Gamma product has the same total scaling degree 5/2.
    tuples = [
        {
            "a": a, "b": b,
            "gamma_arguments": ["1/2", f"{a+1}/8", f"{7-a}/8",
                                f"{b+1}/8", f"{7-b}/8"],
            "phase_frequencies_mod8": [a + 1, b + 1],
            "sum_gamma_arguments": "5/2",
        }
        for a, b in selected
    ]
    result = seal({
        "schema": "Theory242-local-Mellin-Fourier-observer-v1",
        "parent_collision_digest": parent["digest"],
        "potential": "f=x^2+y1^8+y2^8+y3^8+y4^8",
        "selected_space": "U=span{y1^a y2^(6-a) y3^b y4^(6-b): 0<=a,b<=6} subset Jac(f)_12",
        "selected_dimension": len(selected),
        "whole_middle_band_dimension": len(degree12),
        "analytic_observer": "L_mn(P;lambda)=integral over product of oriented adjacent-ray differences (x: R_+ - R_-; yi: zeta8^mi R_+-zeta8^(mi+1) R_+) of P(y) exp(-lambda f) dx dy1...dy4, with m1=m,m3=n,m2=m4=0",
        "domain": "Re(lambda)>0; oriented rays and a fixed branch of lambda^(-5/2)",
        "coefficient_formula": "L_mn(P;lambda)=Gamma(1/2)/8^4*lambda^(-5/2)*sum_ab c_ab*product_i[(1-zeta8^ki)*Gamma(ki/8)]*zeta8^(m(a+1)+n(b+1)), ki=(a+1,7-a,b+1,7-b)",
        "Fourier_inverse": "(1/64)*sum_mn zeta8^(-m(a+1)-n(b+1))*L_mn(P;1)=c_ab*Gamma(1/2)/8^4*product_i[(1-zeta8^ki)*Gamma(ki/8)]",
        "fourier_gram_diagonal": 64,
        "fourier_gram_offdiagonal": 0,
        "fourier_rank_on_selected_space": 49 if diagonal else None,
        "phase_average_rank_on_selected_space": 0 if not any(averages) else None,
        "mode_packets": tuples,
        "inverse_laplace_density": "J_mn(P;t)=L_mn(P;1)*t^(3/2)/Gamma(5/2) on t>0; it is the Gelfand-Leray period on the difference-ray slice delta_mn(t) of f=t",
        "inverse_laplace_exponent": str(inverse_laplace_exponent),
        "monodromy_of_density": "-1 under t -> exp(2*pi*i)t; on t=s^2 it is odd in s",
        "finite_fibre_cycle_guard": "the alternating adjacent-ray product has cancelling coordinate-boundary faces; its f=t slice is a compact oriented middle cycle; this is local to the analytic Brieskorn-Pham model",
        "fox_h_status": "Gamma-factor/Mellin pilot only; no native Fox H contour or global-octic comparison is inferred",
        "authority": "exact finite character algebra and elementary product-Gamma/Gelfand-Leray slice argument; no global period transport",
        "hostile_controls": {
            "erase_phase_labels": "average is identically zero on U, losing all 49 directions",
            "erase_gamma_factors": "character rank survives but amplitudes and period normalization are wrong",
            "identify_full_minus_one_eigenspace": "selected rank 49 is strictly smaller than middle -1 rank 231 and total -1 rank 301",
            "single_quadrant_only": "has uncancelled coordinate-boundary faces and is not the closed finite-fibre cycle",
            "claim_global_octic_period": "requires transport from the local normal form and comparison with global cohomology",
            "claim_FoxH": "requires a genuine contour integral with ordered Gamma blocks and branch/convergence guards",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "parent_valid": valid_digest(parent),
        "middle_band_231": len(degree12) == 231,
        "selected_49": len(selected) == 49,
        "selected_parent_49": parent["cycle_monodromy"]["anti_invariant_rank"] == 49,
        "orthogonality": diagonal,
        "phase_average_zero": not any(averages),
        "positive_gamma_arguments": all(0 < x < 1 for a, b in selected
                                        for x in ((a+1)/8, (7-a)/8, (b+1)/8, (7-b)/8)),
        "nonzero_difference_ray_factors": all(k % 8 != 0 for a, b in selected
                                               for k in (a+1, 7-a, b+1, 7-b)),
        "exponent_3_over_2": inverse_laplace_exponent == Fraction(3, 2),
        "selected_spectrum_3_over_2": parent["same_collision_packet"]["filtered_position"].find("3/2") >= 0,
        "no_fox_promotion": result["fox_h_status"].startswith("Gamma-factor/Mellin pilot only"),
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory242-Mellin-Fourier-check-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory242-mellin-fourier.json", result)
        write_json(ROOT / "theory242-mellin-fourier-check.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "selected_rank": result["fourier_rank_on_selected_space"],
                      "folded_rank": result["phase_average_rank_on_selected_space"],
                      "inverse_laplace_exponent": result["inverse_laplace_exponent"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
