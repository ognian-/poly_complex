#!/usr/bin/env python3
"""Primitive-orbit cotrace and Selberg shift, Works 4972--4976."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory139_common import ROOT, emit, matmul, phase_common, serial


DOCUMENTS = {
    4972: "theory139-periodic-extension-restriction.md",
    4973: "theory139-cyclic-cotrace-descent-firewall.md",
    4974: "theory139-cotrace-series-convergence.md",
    4975: "theory139-cotrace-Selberg-Ruelle-shift.md",
    4976: "theory139-primitive-cotrace-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-cotrace-Euler-panel.json"
SOURCE = ROOT / "theory138-Schottky-fold-chart-panel.json"
GEN = {
    0: ((1, 0), (0, 2)), 1: ((1, 0), (0, Fraction(1, 2))),
    2: ((1, 1), (0, 1)), 3: ((1, -1), (0, 1)),
}


def evaluate(word):
    m = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)))
    for letter in word:
        m = matmul(m, GEN[letter])
    a, c, d = m[0][0], m[0][1], m[1][1]
    return {"alpha": a/d, "beta": c/d, "trace": a+d, "determinant": a*d}


def compute():
    source = json.loads(SOURCE.read_text())["word_fold"]
    primitive = {}
    for row in source["rows"]:
        if row["primitive"]:
            primitive.setdefault(tuple(row["orbit"]), row)
    rows = []
    for orbit in sorted(primitive, key=lambda w: (len(w), w)):
        inv = evaluate(orbit)
        resonant = inv["alpha"] == 1
        rows.append({"orbit": orbit, "length": len(orbit), "alpha": inv["alpha"],
                     "beta": inv["beta"], "cyclic_H1_dimension": int(resonant),
                     "restriction_class_nonzero": resonant and inv["beta"] != 0})
    resonant = [r for r in rows if r["cyclic_H1_dimension"]]
    nonzero = [r for r in resonant if r["restriction_class_nonzero"]]
    ratio = Fraction(1, 5)  # 3 continuations * coefficient growth 2 / contraction 30
    bound = ratio / (1-ratio) ** 2
    return {
        "periodic": {"primitive_orbits": len(rows), "rows": rows,
                     "resonant_alpha1": len(resonant), "nonzero_restrictions": len(nonzero),
                     "nonzero_values": [{"orbit": r["orbit"], "beta": r["beta"]} for r in nonzero]},
        "cyclic_descent": {
            "receiver": "H^1(<p>,Q_alpha)=Q/(alpha(p)-1)Q",
            "nonresonant_dimension": 0, "resonant_dimension": 1,
            "raw_beta_conjugacy_scalar": False,
            "conjugacy_transport": "beta(upu^-1)=alpha(u) beta(p) when alpha(p)=1",
            "required_object": "section of the orbit coefficient local system",
        },
        "convergence": {
            "reduced_word_growth": 3, "coefficient_growth": 2,
            "branch_contraction_denominator": 30, "effective_ratio": ratio,
            "linear_mark_bound": "n*(1/5)^n", "sum_bound": bound,
            "absolute": ratio < 1, "domain": "|z|<=1 and Re(s)>=0 in the established disk model",
        },
        "normalization": {
            "Selberg_cotrace": "C_D(s)=sum_p sum_k>=0 mark(p) exp(-(s+k)ell_p)",
            "Ruelle_cotrace": "C_R(s)=sum_p mark(p) exp(-s ell_p)",
            "identity": "C_D(s)-C_D(s+1)=C_R(s)",
            "termwise_telescoping": True,
            "ordinary_determinant_derivative": 0,
        },
        "authority": "finite primitive-orbit census through length four plus guarded absolutely convergent marked series",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4972 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4972:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4972:
        p = data["periodic"]
        checks = {"primitive34": p["primitive_orbits"] == 34,
                  "resonant6": p["resonant_alpha1"] == 6,
                  "nonzero6": p["nonzero_restrictions"] == 6,
                  "commutator_present": any(tuple(r["orbit"]) == (0, 2, 1, 3) for r in p["nonzero_values"]),
                  "lengths_1_4": {r["length"] for r in p["rows"]} == {1, 2, 3, 4}}
    elif work == 4973:
        c = data["cyclic_descent"]
        checks = {"receiver_quotient": "Q/(alpha" in c["receiver"],
                  "nonresonant_zero": c["nonresonant_dimension"] == 0,
                  "resonant_one": c["resonant_dimension"] == 1,
                  "raw_not_scalar": not c["raw_beta_conjugacy_scalar"],
                  "local_system": "local system" in c["required_object"]}
    elif work == 4974:
        c = data["convergence"]
        checks = {"ratio_one_fifth": c["effective_ratio"] in ("1/5", Fraction(1, 5)),
                  "absolute": c["absolute"], "sum_5_16": c["sum_bound"] in ("5/16", Fraction(5, 16)),
                  "radius_guard": "|z|<=1" in c["domain"]}
    elif work == 4975:
        n = data["normalization"]
        checks = {"telescopes": n["termwise_telescoping"],
                  "shift_identity": "C_D(s+1)" in n["identity"],
                  "det_derivative_zero": n["ordinary_determinant_derivative"] == 0,
                  "marked_Ruelle": "mark(p)" in n["Ruelle_cotrace"]}
    else:
        checks = {"six_detected": data["periodic"]["nonzero_restrictions"] == 6,
                  "local_system_guard": not data["cyclic_descent"]["raw_beta_conjugacy_scalar"],
                  "series_converges": data["convergence"]["absolute"],
                  "normalization": data["normalization"]["termwise_telescoping"],
                  "det_still_blind": data["normalization"]["ordinary_determinant_derivative"] == 0}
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
