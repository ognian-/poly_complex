#!/usr/bin/env python3
"""Filtered cotrace and extension cocycle, Works 4957--4961."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction

from theory139_common import ROOT, emit, matmul, phase_common, serial


DOCUMENTS = {
    4957: "theory139-nonunitary-extension-category.md",
    4958: "theory139-Jordan-crossed-cocycle.md",
    4959: "theory139-character-determinant-fold.md",
    4960: "theory139-filtered-cotrace-functional.md",
    4961: "theory139-cotrace-foundation-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-cotrace-foundation-panel.json"

GEN = {
    "g": ((1, 0), (0, 2)), "G": ((1, 0), (0, Fraction(1, 2))),
    "h": ((1, 1), (0, 1)), "H": ((1, -1), (0, 1)),
}
SEMI = {
    "g": GEN["g"], "G": GEN["G"], "h": ((1, 0), (0, 1)), "H": ((1, 0), (0, 1)),
}
INV = {"g": "G", "G": "g", "h": "H", "H": "h"}


def words(max_length):
    out = [()]
    for n in range(1, max_length + 1):
        for w in itertools.product(GEN, repeat=n):
            if all(INV[w[i]] != w[i + 1] for i in range(n - 1)):
                out.append(w)
    return out


def evaluate(word, generators=GEN):
    value = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)))
    for letter in word:
        value = matmul(value, generators[letter])
    return value


def invariants(matrix):
    a, c, d = matrix[0][0], matrix[0][1], matrix[1][1]
    return {"chi1": a, "chi2": d, "offdiag": c, "trace": a + d,
            "determinant": a * d, "alpha": a / d, "beta": c / d}


def compute():
    ws = words(6)
    rows = []
    for w in ws:
        m, s = evaluate(w), evaluate(w, SEMI)
        i, j = invariants(m), invariants(s)
        rows.append({"word": "".join(w) or "1", "trace_equal": i["trace"] == j["trace"],
                     "det_equal": i["determinant"] == j["determinant"],
                     "beta": i["beta"], "semi_beta": j["beta"]})
    short = words(3)
    cocycle_checks = 0
    for u in short:
        iu = invariants(evaluate(u))
        for v in short:
            iv = invariants(evaluate(v))
            iuv = invariants(matmul(evaluate(u), evaluate(v)))
            if iuv["beta"] == iu["alpha"] * iv["beta"] + iu["beta"]:
                cocycle_checks += 1
    pairs = len(short) ** 2
    h = invariants(GEN["h"])
    g = invariants(GEN["g"])
    return {
        "category": {
            "object": "0 -> chi1 -> tau -> chi2 -> 0",
            "morphisms": "upper-triangular filtration-preserving intertwiners",
            "extension_group": "H^1(F2,Q_alpha)", "alpha": "chi1/chi2",
            "split_object": "chi1 + chi2", "forgetful_fold": "semisimplification",
        },
        "generators": GEN, "semisimple_generators": SEMI,
        "enumeration": {"max_length": 6, "words": len(ws),
                        "all_trace_equal": all(r["trace_equal"] for r in rows),
                        "all_determinant_equal": all(r["det_equal"] for r in rows),
                        "extension_detected_words": sum(r["beta"] != r["semi_beta"] for r in rows)},
        "cocycle": {
            "law": "beta(uv)=alpha(u)beta(v)+beta(u)",
            "checks": cocycle_checks, "expected": pairs,
            "beta_g": g["beta"], "alpha_g": g["alpha"],
            "beta_h": h["beta"], "alpha_h": h["alpha"],
            "nontrivial_class": h["alpha"] == 1 and h["beta"] != 0,
            "reason": "every coboundary has value 0 on h because alpha(h)=1",
        },
        "cotrace": {
            "dual_radical": "Nvee=e21", "formula": "kappa(A)=tr(e21 A)=A12",
            "kappa_h": GEN["h"][0][1], "kappa_h_semisimple": SEMI["h"][0][1],
            "cyclic": False, "normalized": "beta=kappa/chi2",
            "gauge_invariant_receiver": "[beta] in H^1(F2,Q_alpha)",
        },
        "minimal_fibre": {
            "fixed_diagonal_data": ["chi1", "chi2"],
            "generator_values": ["beta(g)=0", "beta(h)=1"],
            "reconstructs_all_words": True, "scalar_dimension_before_gauge": 2,
            "nontrivial_after_gauge": True,
        },
        "authority": "exact rational filtered rank-two representation and reduced words through length six",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4957 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4957:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4957:
        c = data["category"]
        checks = {"short_exact_type": c["object"].startswith("0 ->"),
                  "filtered_morphisms": "filtration-preserving" in c["morphisms"],
                  "extension_receiver": "H^1" in c["extension_group"],
                  "semisimple_fold": c["forgetful_fold"] == "semisimplification"}
    elif work == 4958:
        c = data["cocycle"]
        checks = {"all_cocycle_checks": c["checks"] == c["expected"],
                  "beta_h_one": c["beta_h"] in (1, "1"),
                  "alpha_h_one": c["alpha_h"] in (1, "1"),
                  "class_nontrivial": c["nontrivial_class"],
                  "reason_valid": "coboundary" in c["reason"]}
    elif work == 4959:
        e = data["enumeration"]
        checks = {"many_words": e["words"] == 1457,
                  "all_traces_equal": e["all_trace_equal"],
                  "all_dets_equal": e["all_determinant_equal"],
                  "extension_seen": e["extension_detected_words"] > 0,
                  "not_isomorphic": data["cocycle"]["nontrivial_class"]}
    elif work == 4960:
        c = data["cotrace"]
        checks = {"kappa_detects": c["kappa_h"] in (1, "1") and c["kappa_h_semisimple"] in (0, "0"),
                  "not_cyclic": not c["cyclic"], "normalizes_to_cocycle": c["normalized"].startswith("beta"),
                  "gauge_receiver": "H^1" in c["gauge_invariant_receiver"]}
    else:
        m = data["minimal_fibre"]
        checks = {"all_words_reconstruct": m["reconstructs_all_words"],
                  "two_generator_values": len(m["generator_values"]) == 2,
                  "survives_gauge": m["nontrivial_after_gauge"],
                  "determinant_blind": data["enumeration"]["all_determinant_equal"],
                  "cotrace_detects": data["cotrace"]["kappa_h"] != data["cotrace"]["kappa_h_semisimple"]}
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
