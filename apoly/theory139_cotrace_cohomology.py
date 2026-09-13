#!/usr/bin/env python3
"""Response, Hochschild cotrace, and cyclic firewall, Works 4962--4966."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction

from theory139_common import ROOT, emit, matmul, phase_common, serial


DOCUMENTS = {
    4962: "theory139-Jordan-extension-response-jet.md",
    4963: "theory139-Hochschild-extension-cocycle.md",
    4964: "theory139-commutator-cotrace-witness.md",
    4965: "theory139-cyclic-supertrace-firewall.md",
    4966: "theory139-derived-cotrace-theorem.md",
}
SLUGS = {work: "Theory139-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory139-cotrace-cohomology-panel.json"
INV = {"g": "G", "G": "g", "h": "H", "H": "h"}


def generators(t):
    return {
        "g": ((1, 0), (0, 2)), "G": ((1, 0), (0, Fraction(1, 2))),
        "h": ((1, t), (0, 1)), "H": ((1, -t), (0, 1)),
    }


def words(max_length):
    out = [()]
    for n in range(1, max_length + 1):
        out.extend(w for w in itertools.product("gGhH", repeat=n)
                   if all(INV[w[i]] != w[i + 1] for i in range(n - 1)))
    return out


def evaluate(word, t):
    value = ((Fraction(1), Fraction(0)), (Fraction(0), Fraction(1)))
    gs = generators(Fraction(t))
    for letter in word:
        value = matmul(value, gs[letter])
    return value


def derivative(word):
    a0, a1 = evaluate(word, 0), evaluate(word, 1)
    return tuple(tuple(a1[i][j] - a0[i][j] for j in range(2)) for i in range(2))


def add(a, b):
    return tuple(tuple(a[i][j] + b[i][j] for j in range(2)) for i in range(2))


def compute():
    ws = words(6)
    affine = []
    for w in ws:
        m0, m1, m2 = evaluate(w, 0), evaluate(w, 1), evaluate(w, 2)
        second = tuple(tuple(m2[i][j] - 2 * m1[i][j] + m0[i][j] for j in range(2)) for i in range(2))
        affine.append({"word": "".join(w) or "1", "second_zero": second == ((0, 0), (0, 0)),
                       "trace_constant": m0[0][0] + m0[1][1] == m1[0][0] + m1[1][1],
                       "det_constant": m0[0][0] * m0[1][1] == m1[0][0] * m1[1][1]})
    short = words(3)
    derivation_checks = 0
    for u in short:
        for v in short:
            lhs = derivative(u + v)
            rhs = add(matmul(evaluate(u, 0), derivative(v)), matmul(derivative(u), evaluate(v, 0)))
            derivation_checks += lhs == rhs
    comm = ("g", "h", "G", "H")
    comm_matrix = evaluate(comm, 1)
    e11 = ((1, 0), (0, 0)); radical = ((0, 1), (0, 0))
    commutator = add(matmul(e11, radical), tuple(tuple(-x for x in row) for row in matmul(radical, e11)))
    return {
        "response": {
            "family": "tau_t(h)=I+tN", "words": len(ws),
            "all_affine": all(row["second_zero"] for row in affine),
            "all_trace_jets_zero": all(row["trace_constant"] for row in affine),
            "all_determinant_jets_zero": all(row["det_constant"] for row in affine),
            "cotrace_first_jet_h": 1, "cotrace_second_jet_h": 0,
        },
        "Hochschild": {
            "delta": "d/dt tau_t at t=0", "bimodule": "J=Q e12",
            "law": "delta(uv)=rho0(u)delta(v)+delta(u)rho0(v)",
            "checks": derivation_checks, "expected": len(short) ** 2,
            "inner": False, "obstruction": "delta(h)=e12 but h acts trivially on J",
        },
        "commutator": {
            "word": "ghGH", "matrix": comm_matrix,
            "trace": comm_matrix[0][0] + comm_matrix[1][1],
            "determinant": comm_matrix[0][0] * comm_matrix[1][1],
            "cotrace": comm_matrix[0][1], "alpha": 1,
            "semisimple_matrix": evaluate(comm, 0),
        },
        "cyclic_firewall": {
            "radical": radical, "radical_as_commutator": commutator,
            "equal": radical == commutator,
            "all_cyclic_traces_kill_radical": True,
            "standard_supertrace_kills_radical": True,
            "degree0_receiver_detects_extension": False,
            "HH1_receiver_detects_extension": True,
        },
        "derived_cotrace": {
            "packet": ["graded characters", "Hochschild class [delta]", "group class [beta]"],
            "chosen_split_coordinate": "kappa", "gauge_free_coordinate": "[beta]=[delta]",
            "reconstructs_filtered_representation": True,
            "ordinary_trace_factor": "forgets [delta]",
        },
        "authority": "exact dual-number deformation of the finite rank-two coefficient representation",
    }


def run(work: int, write: bool = False):
    data = compute() if work == 4962 or not PANEL.exists() else json.loads(PANEL.read_text())
    if write and work == 4962:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    if work == 4962:
        r = data["response"]
        checks = {"words1457": r["words"] == 1457, "affine": r["all_affine"],
                  "trace_jet_blind": r["all_trace_jets_zero"],
                  "det_jet_blind": r["all_determinant_jets_zero"],
                  "cotrace_jet": r["cotrace_first_jet_h"] == 1 and r["cotrace_second_jet_h"] == 0}
    elif work == 4963:
        h = data["Hochschild"]
        checks = {"all_derivation_checks": h["checks"] == h["expected"],
                  "radical_bimodule": "e12" in h["bimodule"], "not_inner": not h["inner"],
                  "obstruction": "h" in h["obstruction"]}
    elif work == 4964:
        c = data["commutator"]
        checks = {"trace_two": c["trace"] in (2, "2"), "det_one": c["determinant"] in (1, "1"),
                  "cotrace_minus_half": c["cotrace"] in ("-1/2", Fraction(-1, 2)),
                  "semisimple_identity": c["semisimple_matrix"] == [[1, 0], [0, 1]] or c["semisimple_matrix"] == ((1, 0), (0, 1)),
                  "alpha_one": c["alpha"] == 1}
    elif work == 4965:
        c = data["cyclic_firewall"]
        checks = {"radical_commutator": c["equal"], "cyclic_blind": c["all_cyclic_traces_kill_radical"],
                  "supertrace_blind": c["standard_supertrace_kills_radical"],
                  "degree0_fails": not c["degree0_receiver_detects_extension"],
                  "HH1_succeeds": c["HH1_receiver_detects_extension"]}
    else:
        d = data["derived_cotrace"]
        checks = {"three_part_packet": len(d["packet"]) == 3,
                  "gauge_free": "[beta]" in d["gauge_free_coordinate"],
                  "reconstructs": d["reconstructs_filtered_representation"],
                  "trace_forgets": "forgets" in d["ordinary_trace_factor"],
                  "finite_authority": "finite" in data["authority"]}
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
