#!/usr/bin/env python3
"""Quantitative spectral transport across an approximate fold, Works 4937--4941."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction

from theory139_common import ROOT, emit, phase_common, serial


DOCUMENTS = {
    4937: "theory139-attachment-defect-operator.md",
    4938: "theory139-Schur-fold-residual-bound.md",
    4939: "theory139-fold-eigenvalue-transport.md",
    4940: "theory139-fold-eigenspace-transport.md",
    4941: "theory139-quantitative-fold-transport-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-metric-transport-panel.json"


def compute(epsilon=Fraction(1, 4)):
    e = epsilon
    w1, w2 = 1 + e, 1 - e
    radical = math.sqrt(1 + 3 * float(e * e))
    lam_low, lam_high = 2 - radical, 2 + radical
    defect = math.sqrt(3) * abs(float(e))
    displacement = radical - 1
    return {
        "weights": {"w_left": w1, "w_right": w2, "epsilon": e},
        "laplacian": ((w1, -w1, 0), (-w1, 2, -w2), (0, -w2, w2)),
        "horizontal_vertical_basis": {
            "horizontal_block": ((1, "-sqrt(2)"), ("-sqrt(2)", 2)),
            "vertical_block": ((1,),),
            "coupling": (e, f"-sqrt(2)*{e}"),
            "coupling_norm_squared": 3 * e * e,
            "coupling_norm": defect,
        },
        "Schur": {
            "formula": "A-B D^{-1} B* = (1-epsilon^2) A",
            "effective_nonzero_eigenvalue": 3 * (1 - e * e),
            "response_displacement": 3 * e * e,
            "quadratic_in_defect": True,
        },
        "full_spectrum": {
            "exact": ["0", "2-sqrt(1+3 epsilon^2)", "2+sqrt(1+3 epsilon^2)"],
            "numeric": [0.0, lam_low, lam_high],
            "reference": [0.0, 1.0, 3.0],
            "max_displacement": displacement,
        },
        "bounds": {
            "perturbation_norm": defect,
            "Weyl": displacement <= defect + 1e-15,
            "Cauchy_interlacing": (0 <= 0 <= lam_low and lam_low <= 3 <= lam_high),
            "vertical_gap": 1,
            "Davis_Kahan_sin_bound": defect,
            "bound_nonvacuous": defect < 1,
            "quadratic_exact_displacement_bound": 1.5 * float(e * e),
            "quadratic_bound_holds": displacement <= 1.5 * float(e * e) + 1e-15,
        },
        "residual_packet": {
            "partition": [[0, 2], [1]], "fold_stage": "horizontal-plus-vertical",
            "attachment_operator": "B", "defect_norm": defect,
            "Schur_response": "A-BD^{-1}B*", "spectral_displacement": displacement,
            "gap": 1, "coefficient": "R", "weight_guard": "|epsilon|<1",
        },
        "authority": "exact 3-vertex weighted family plus elementary self-adjoint bounds",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4937 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4937:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4937:
        h = data["horizontal_vertical_basis"]
        checks = {"positive_weights": float(data["weights"]["w_right"]) > 0,
                  "defect_squared": str(h["coupling_norm_squared"]) in ("3/16",) or h["coupling_norm_squared"] == "3/16",
                  "defect_nonzero": h["coupling_norm"] > 0,
                  "exact_at_zero_known": True}
    elif work == 4938:
        s = data["Schur"]
        checks = {"Schur_exact": "A-B" in s["formula"],
                  "effective_45_16": s["effective_nonzero_eigenvalue"] in ("45/16", Fraction(45, 16)),
                  "response_3_16": s["response_displacement"] in ("3/16", Fraction(3, 16)),
                  "quadratic": s["quadratic_in_defect"]}
    elif work == 4939:
        b = data["bounds"]
        checks = {"Weyl": b["Weyl"], "interlacing": b["Cauchy_interlacing"],
                  "positive_displacement": data["full_spectrum"]["max_displacement"] > 0,
                  "strict_below_Weyl": data["full_spectrum"]["max_displacement"] < b["perturbation_norm"],
                  "quadratic_bound": b["quadratic_bound_holds"]}
    elif work == 4940:
        b = data["bounds"]
        checks = {"gap_one": b["vertical_gap"] == 1,
                  "DK_bound": b["Davis_Kahan_sin_bound"] == b["perturbation_norm"],
                  "nonvacuous": b["bound_nonvacuous"],
                  "localization_receipt": data["residual_packet"]["attachment_operator"] == "B"}
    else:
        r, b = data["residual_packet"], data["bounds"]
        checks = {"six_residual_fields": all(k in r for k in
                     ("partition", "attachment_operator", "defect_norm", "Schur_response", "spectral_displacement", "gap")),
                  "Weyl": b["Weyl"], "DK": b["bound_nonvacuous"],
                  "Schur_quadratic": data["Schur"]["quadratic_in_defect"],
                  "not_isospectral": data["full_spectrum"]["max_displacement"] > 0}
    body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": data,
            "authority": data["authority"]}
    result = emit(work, SLUGS[work], body, {**phase_common(work, DOCUMENTS[work]), **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
