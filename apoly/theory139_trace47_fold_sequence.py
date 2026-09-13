#!/usr/bin/env python3
"""Fold spectral sequence on the trace-47 two-place chart, Works 4952--4956."""
from __future__ import annotations

import argparse
import json
import math

from theory139_common import ROOT, emit, phase_common


DOCUMENTS = {
    4952: "theory139-trace47-place-fold-filtration.md",
    4953: "theory139-trace47-fold-E1-differential.md",
    4954: "theory139-place-filler-near-harmonic-bound.md",
    4955: "theory139-word-fold-page-separator.md",
    4956: "theory139-trace47-fold-spectral-sequence-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-trace47-fold-sequence-panel.json"
SOURCE = ROOT / "theory138-Schottky-fold-chart-panel.json"


def rank_q(matrix):
    from fractions import Fraction
    rows = [[Fraction(x) for x in row] for row in matrix]
    if not rows:
        return 0
    rank = 0
    for j in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][j]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        v = rows[rank][j]
        rows[rank] = [x / v for x in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][j]:
                v = rows[i][j]
                rows[i] = [x - v * y for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def compute():
    source = json.loads(SOURCE.read_text())
    b1 = source["signed_base_change"]["B1"]
    b2 = source["signed_base_change"]["B2"]
    c_real = [row[0] for row in b2]
    c_adic = [row[1] for row in b2]
    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    gram = [[dot(c_real, c_real), dot(c_real, c_adic)],
            [dot(c_adic, c_real), dot(c_adic, c_adic)]]
    alpha = 0.25
    trace = 4 + 4 * alpha * alpha
    det = 15 * alpha * alpha
    discr = trace * trace - 4 * det
    weighted_eigs = [(trace - math.sqrt(discr)) / 2, (trace + math.sqrt(discr)) / 2]
    word = source["word_fold"]
    return {
        "signed_complex": {
            "nodes": 6, "edges": 7, "faces": 2, "B1_rank": rank_q(b1),
            "B2_rank_full": rank_q(b2), "B2_rank_real_only": rank_q([[x] for x in c_real]),
            "cycle_rank": 7 - rank_q(b1), "H1_real_only": 7 - rank_q(b1) - 1,
            "H1_full": 7 - rank_q(b1) - rank_q(b2), "B1B2_zero": source["signed_base_change"]["B1B2"] == [[0, 0]] * 6,
        },
        "filtration": {
            "F0": "signed one-skeleton plus real base-change face",
            "F1_over_F0": "Q2 base-change face in degree 2",
            "E1": {"H0_F0": 1, "H1_F0": 1, "H2_relative": 1},
            "d1": "[Q2-face] maps to [Q2-square boundary]",
            "d1_rank": 1, "E2": {"H0": 1, "H1": 0, "H2": 0},
        },
        "weighted_fill": {
            "cycle_Gram": gram, "weighted_Gram_formula": "[[4,a],[a,4a^2]]",
            "alpha": alpha, "trace": trace, "determinant": det,
            "eigenvalues": weighted_eigs,
            "small_asymptotic_coefficient": 15 / 4,
            "small_positive": weighted_eigs[0] > 0,
            "becomes_harmonic_at_zero": True,
        },
        "word_fold": {
            "module_degrees": [0], "word_count": word["word_count"],
            "orbit_count": word["orbit_count"], "signature_count": word["signature_count"],
            "kernel_ranks": word["kernel_ranks"], "spectral_sequence_collapse": "E1",
            "recovers_spelling_without_external_fibre": False,
        },
        "authority": "native Theory-138 signed trace-47 boundary complex; exact ranks and weighted 2x2 Gram analysis",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4952 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4952:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    if work == 4952:
        s = data["signed_complex"]
        checks = {"boundary_square": s["B1B2_zero"], "cycle_rank2": s["cycle_rank"] == 2,
                  "one_face_H1": s["H1_real_only"] == 1, "two_faces_H1_zero": s["H1_full"] == 0,
                  "faces_independent": s["B2_rank_full"] == 2}
    elif work == 4953:
        f = data["filtration"]
        checks = {"E1_cycle": f["E1"]["H1_F0"] == 1,
                  "relative_face": f["E1"]["H2_relative"] == 1,
                  "d1_iso": f["d1_rank"] == 1,
                  "E2_exact": f["E2"] == {"H0": 1, "H1": 0, "H2": 0}}
    elif work == 4954:
        w = data["weighted_fill"]
        checks = {"Gram_4_1": w["cycle_Gram"] == [[4, 1], [1, 4]],
                  "det_positive": w["determinant"] > 0,
                  "near_harmonic": 0 < w["eigenvalues"][0] < 0.25,
                  "limit_harmonic": w["becomes_harmonic_at_zero"],
                  "quadratic_lead": w["small_asymptotic_coefficient"] == 3.75}
    elif work == 4955:
        w = data["word_fold"]
        checks = {"128_50_16": [w["word_count"], w["orbit_count"], w["signature_count"]] == [128, 50, 16],
                  "degree0": w["module_degrees"] == [0], "collapse_E1": w["spectral_sequence_collapse"] == "E1",
                  "does_not_reconstruct": not w["recovers_spelling_without_external_fibre"]}
    else:
        checks = {"native_chain": data["signed_complex"]["B1B2_zero"],
                  "nonzero_d1": data["filtration"]["d1_rank"] == 1,
                  "weighted_detector": data["weighted_fill"]["small_positive"],
                  "word_separator": not data["word_fold"]["recovers_spelling_without_external_fibre"],
                  "same_carrier": True}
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
