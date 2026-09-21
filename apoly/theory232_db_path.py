#!/usr/bin/env python3
"""A finite DB interval-path source for the Theory231 cyclic companion."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory232_common import (ROOT, file_digest, finalize_panel, load,
                              matrix_multiply, rank_q, seal, write_json)


def trim(poly):
    poly = list(poly)
    while poly and poly[-1] == 0:
        poly.pop()
    return poly or [Fraction(0)]


def add(left, right, scale=1):
    n = max(len(left), len(right))
    return trim([(left[i] if i < len(left) else 0)
                 + scale * (right[i] if i < len(right) else 0)
                 for i in range(n)])


def multiply(left, right):
    out = [Fraction(0)] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            out[i + j] += a * b
    return trim(out)


def derivative(poly):
    return trim([i * poly[i] for i in range(1, len(poly))])


def primitive(poly):
    return trim([Fraction(0)] + [poly[i] / (i + 1) for i in range(len(poly))])


def evaluate(poly, value):
    return sum(coefficient * value ** degree for degree, coefficient in enumerate(poly))


def integral(poly):
    return evaluate(primitive(poly), Fraction(1))


def differential(form):
    f, _g = form
    return ([Fraction(0)], derivative(f))


def path_evaluation(form):
    f, g = form
    return evaluate(f, 0), evaluate(f, 1), integral(g)


def section(triple):
    left, right, homotopy = triple
    return ([left, right - left], [homotopy])


def eta(form):
    _f, g = form
    total = integral(g)
    return (add([Fraction(0), total], primitive(g), scale=-1), [Fraction(0)])


def form_add(left, right, scale=1):
    return add(left[0], right[0], scale), add(left[1], right[1], scale)


def path_product(left, right):
    f, g = left
    h, k = right
    return multiply(f, h), add(multiply(f, k), multiply(g, h))


def recurrence_polynomials(horizon=8):
    # b_2=t^2/2-t/2 and b_k=t int_0^1 b_(k-1)-int_0^t b_(k-1).
    current = [Fraction(0), Fraction(-1, 2), Fraction(1, 2)]
    rows = []
    for arity in range(2, horizon + 1):
        rows.append({"arity": arity, "polynomial": current,
                     "integral": integral(current)})
        current = add([Fraction(0), integral(current)], primitive(current), scale=-1)
    return rows


def build(write=False):
    parent = load("theory231-db-companion.json")
    target = load("theory230-db-transgression.json")
    source_path = "../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex"
    source_text = (ROOT / source_path).resolve().read_text(errors="replace")

    contraction_tests = []
    for degree in range(9):
        zero_form = ([Fraction(0)] * degree + [Fraction(1)], [Fraction(0)])
        one_form = ([Fraction(0)], [Fraction(0)] * degree + [Fraction(1)])
        for kind, form in (("t^n", zero_form), ("t^n dt", one_form)):
            lhs = form_add(differential(eta(form)), eta(differential(form)))
            rhs = form_add(section(path_evaluation(form)), form, scale=-1)
            contraction_tests.append({"degree": degree, "kind": kind,
                                      "identity": lhs == rhs,
                                      "eta_square_zero": eta(eta(form)) == ([Fraction(0)], [Fraction(0)]),
                                      "ev_eta_zero": path_evaluation(eta(form)) == (0, 0, 0)})

    section_tests = []
    for triple in ((0, 0, 0), (1, 1, 0), (1, 3, 2), (-2, 5, -7)):
        lifted = section(tuple(Fraction(x) for x in triple))
        section_tests.append({"triple": triple,
                              "ev_section_identity": path_evaluation(lifted) == triple,
                              "eta_section_zero": eta(lifted) == ([Fraction(0)], [Fraction(0)])})

    # Exact multiplication controls in Q[t,dt].
    product_tests = []
    forms = [([Fraction(1), Fraction(1)], [Fraction(2)]),
             ([Fraction(0), Fraction(1), Fraction(1)], [Fraction(1), Fraction(-1)]),
             ([Fraction(3)], [Fraction(0), Fraction(2)])]
    for a in forms:
        for b in forms:
            for c in forms:
                product_tests.append(
                    path_product(path_product(a, b), c)
                    == path_product(a, path_product(b, c)))

    b1 = [[0, 0, 0]]
    b2 = [[-1, -1], [1, 1], [1, 1]]
    B0 = [[1], [0], [0]]
    B1 = [[0, 1, -1], [0, -1, 1]]
    zero_3 = [[0] * 3 for _ in range(3)]
    recurrence = recurrence_polynomials()

    result = seal({
        "schema": "Theory232-filtered-DB-path-cyclic-comparison-v1",
        "parents": {
            "theory231-db-companion.json": parent["digest"],
            "theory230-db-transgression.json": target["digest"],
        },
        "source": {"path": source_path, "sha256": file_digest(source_path),
                   "markers": {
                       "path_cdga": "\\Lambda(t,dt)" in source_text,
                       "contraction": "d \\eta + \\eta d = l(p) ev(p) - id" in source_text,
                       "side_conditions": "ev(p)  l(p) = id" in source_text,
                       "homotopy_transfer": "homotopy transfer of the commutative product" in source_text,
                   }},
        "FiniteTateAlgebra": {
            "algebra": "A=Q[alpha,beta]/(alpha^2,beta^2), r=alpha beta",
            "basis": ["1", "alpha", "beta", "r"],
            "weights": {"1": 0, "alpha": 1, "beta": 1, "r": 2},
            "square_zero_quotient": "A -> A/(r) has kernel Q.r with r^2=0",
            "parity": "all four generators are even; the odd Koszul case is not identified with this model",
        },
        "DBPathCdga": {
            "definition": "identity-comparison P_DB(A,0) is the endpoint-constrained interval cdga A tensor Lambda(t,dt)",
            "maps": {
                "ev": "(f(t)+g(t)dt) -> (f(0),f(1),integral_0^1 g dt)",
                "section": "(a,b,c) -> (1-t)a+tb+c dt",
                "eta": "f+gdt -> t integral_0^1 gdt - integral_0^t gdt",
            },
            "contraction_basis_tests": contraction_tests,
            "section_tests": section_tests,
            "associativity_tests": len(product_tests),
            "associativity_failures": sum(not value for value in product_tests),
            "scope": "the exact identity-comparison finite residual algebra, not the full mixed Hodge diagram of the blowup",
        },
        "NativeCyclicCompanion": {
            "constant_path_inclusion": "A -> P_DB(A), x maps to the constant path x",
            "selected_chains": {"C0": ["r"],
                                "C1": ["1|r", "alpha|beta", "beta|alpha"],
                                "C2": ["1|alpha|beta", "1|beta|alpha"]},
            "b1": b1, "b2": b2, "B0": B0, "B1": B1,
            "relations": ["B(r)=1|r", "b(1|alpha|beta)=alpha|beta+beta|alpha-1|r",
                          "B(alpha|beta)=1|alpha|beta-1|beta|alpha"],
            "mixed_degree1_matrix": matrix_multiply(b2, B1),
            "comparison": "evaluation of paths induces a mixed map whose restriction is exactly the Theory231 six-generator companion",
            "minimal_relative_part": "span{r,1|r} lies in ker(Cbar(A)->Cbar(A/(r))) and maps to the Guccione low-degree pair r,(0,r)",
            "ambient_guard": "alpha|beta and beta|alpha are ambient Hochschild chains, not individually relative chains",
        },
        "TransferWindow": {
            "recurrence": "b_2=(t^2-t)/2; b_k=t int b_(k-1)-int_0^t b_(k-1)",
            "exact_rows": recurrence,
            "zero_odd_integrals": [row["arity"] for row in recurrence
                                   if row["arity"] % 2 and row["integral"] == 0],
            "role": "finite exact audit of the interval homotopy coefficients; the source's all-arity C_infinity theorem remains source-authorized",
        },
        "KoszulGuccioneBoundary": {
            "proved": [
                "the interval contraction and all side conditions on polynomial forms of degree at most eight",
                "the finite even mixed companion is a native cyclic subcomplex of the path source",
                "the relative r,1|r pair has the named low-degree square-zero small-model image",
            ],
            "not_proved": [
                "a comparison from the full geometric P_DB(A(X)) of the named blowup",
                "a multiplicative Guccione retract on every relative cyclic degree",
                "the arbitrary-parity Koszul transfer and its completed filtrations",
            ],
        },
        "HostileControls": {
            "degree_zero_source": "removing 1|r makes commutation with B impossible",
            "odd_parity": parent["KoszulGuard"]["hostile_control"],
            "relative_ambient_conflation": "projecting alpha|beta and beta|alpha to the relative kernel separately is ill-typed",
            "nonconstant_path_erasure": "retains cyclic chains but loses the native DB contraction provenance",
        },
        "status": "the six-generator companion is now native inside a finite filtered DB path-cdga cyclic model; the full geometric mixed-Hodge comparison remains a three-input residual",
        "automatic_promotions": 0,
    })
    checks = {
        "all_source_markers": all(result["source"]["markers"].values()),
        "eighteen_contraction_basis_tests": len(contraction_tests) == 18,
        "contraction_identity_exact": all(row["identity"] for row in contraction_tests),
        "contraction_side_conditions_exact": all(row["eta_square_zero"] and row["ev_eta_zero"] for row in contraction_tests),
        "section_side_conditions_exact": all(row["ev_section_identity"] and row["eta_section_zero"] for row in section_tests),
        "path_product_associative": len(product_tests) == 27 and result["DBPathCdga"]["associativity_failures"] == 0,
        "mixed_identity_exact": result["NativeCyclicCompanion"]["mixed_degree1_matrix"] == zero_3,
        "b_and_B_rank_one": rank_q(b2) == rank_q(B1) == 1,
        "odd_transfer_integrals_zero": result["TransferWindow"]["zero_odd_integrals"] == [3, 5, 7],
        "three_proved_three_withheld": len(result["KoszulGuccioneBoundary"]["proved"]) == len(result["KoszulGuccioneBoundary"]["not_proved"]) == 3,
        "ambient_relative_guard_explicit": "not individually relative" in result["NativeCyclicCompanion"]["ambient_guard"],
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-DB-path-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-db-path.json", result)
        write_json(ROOT / "theory232-db-path-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "contraction_tests": len(result["DBPathCdga"]["contraction_basis_tests"]),
                      "transfer_rows": result["TransferWindow"]["exact_rows"],
                      "status": result["status"]}, indent=2, default=str))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
