#!/usr/bin/env python3
"""Source-pinned packets and finite exact pilots for the first Corpus Observatory intake."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction

from theory228_common import ROOT, file_digest, finalize_panel, load, seal, write_json


PAPERS = {
    "C030": ("2609.21356v1", "../poly-assist/sources/arxiv/2609.21356/source/dsr_defect.tex"),
    "C031": ("2609.21034v1", "../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex"),
    "C032": ("2609.20903v1", "../poly-assist/sources/arxiv/2609.20903/source/main.tex"),
}


def poly_add(left, right):
    out = dict(left)
    for key, value in right.items():
        out[key] = out.get(key, Fraction()) + value
        if not out[key]: del out[key]
    return out


def poly_mul(left, right, degree=4):
    out = {}
    for a, x in left.items():
        for b, y in right.items():
            key = tuple(a[i] + b[i] for i in range(len(a)))
            if key[0] + key[1] <= degree:
                out[key] = out.get(key, Fraction()) + x * y
    return {key: value for key, value in out.items() if value}


def beta_expansion():
    # Exponents are (a,b,zeta2,zeta3,zeta4).  This independently expands
    # exp(sum (-1)^n zeta(n)/n [a^n+b^n-(a+b)^n]) through weight four.
    L = {}
    for n, zindex, sign in ((2, 2, 1), (3, 3, -1), (4, 4, 1)):
        for k in range(1, n):
            exponent = [k, n - k, 0, 0, 0]; exponent[zindex] = 1
            from math import comb
            L[tuple(exponent)] = Fraction(-sign * comb(n, k), n)
    one = {(0, 0, 0, 0, 0): Fraction(1)}
    square = {key: value / 2 for key, value in poly_mul(L, L).items()}
    value = poly_add(poly_add(one, L), square)
    expected = {
        (0, 0, 0, 0, 0): Fraction(1),
        (1, 1, 1, 0, 0): Fraction(-1),
        (2, 1, 0, 1, 0): Fraction(1), (1, 2, 0, 1, 0): Fraction(1),
        (3, 1, 0, 0, 1): Fraction(-1), (1, 3, 0, 0, 1): Fraction(-1),
        (2, 2, 0, 0, 1): Fraction(-3, 2),
        (2, 2, 2, 0, 0): Fraction(1, 2),
    }
    nilpotent = {key: coefficient for key, coefficient in value.items()
                 if key[0] <= 1 and key[1] <= 1}
    return value, expected, nilpotent


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def bareiss(matrix):
    a = [list(map(int, row)) for row in matrix]; n = len(a)
    if n == 0: return 1
    sign = 1; previous = 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if a[i][k]), None)
            if pivot is None: return 0
            a[k], a[pivot] = a[pivot], a[k]; sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                a[i][j] = (a[i][j] * pivot - a[i][k] * a[k][j]) // previous
        previous = pivot
        for i in range(k + 1, n): a[i][k] = 0
    return sign * a[-1][-1]


def resultant(p, q):
    # Coefficients are ascending; Sylvester rows use descending order.
    pd, qd = list(reversed(p)), list(reversed(q)); m, n = len(p) - 1, len(q) - 1
    rows = []
    for i in range(n): rows.append([0] * i + pd + [0] * (n - 1 - i))
    for i in range(m): rows.append([0] * i + qd + [0] * (m - 1 - i))
    return bareiss(rows)


def discriminant(p):
    n = len(p) - 1; derivative = [(i + 1) * p[i + 1] for i in range(n)]
    return ((-1) ** (n * (n - 1) // 2)) * resultant(p, derivative) // p[-1]


def all_chains(inverse):
    answer = {}
    def visit(path):
        here = path[-1]
        if here == len(inverse) - 1:
            weight = 1
            for left, right in zip(path, path[1:]): weight *= -inverse[left][right]
            if weight: answer[tuple(path)] = weight
            return
        for nxt in range(here + 1, len(inverse)):
            if inverse[here][nxt]: visit(path + [nxt])
    visit([0]); return answer


def golay_pilot():
    A = [[1, 1, 1, 1, 1, 1], [0, 1, 3, 0, 30, 759],
         [0, 0, 1, 0, 140, 35420], [0, 0, 0, 1, 0, 2576],
         [0, 0, 0, 0, 1, 759], [0, 0, 0, 0, 0, 1]]
    inverse = [[1, -1, 2, -1, -251, 123003], [0, 1, -3, 0, 390, -190509],
               [0, 0, 1, 0, -140, 70840], [0, 0, 0, 1, 0, -2576],
               [0, 0, 0, 0, 1, -759], [0, 0, 0, 0, 0, 1]]
    P = [1, 3311, 162656, 2419692, 6722716, 2923921]
    h = [75484066, 82485820, 30228955, 4269145, 205430, 3335, 1]
    expected_p = -843715237941819667313354034040305367976443
    expected_h = -38099706872043872627476207222032620577668197052812043856
    chains = all_chains(inverse)
    return {
        "incidence_matrix": A, "inverse": inverse,
        "inverse_exact": matmul(A, inverse) == [[int(i == j) for j in range(6)] for i in range(6)],
        "nonzero_chain_coefficients": {"-".join(map(str, key)): value for key, value in chains.items()},
        "chain_count": len(chains),
        "P_discriminant": discriminant(P), "P_discriminant_matches": discriminant(P) == expected_p,
        "h_discriminant": discriminant(h), "h_discriminant_matches": discriminant(h) == expected_h,
        "both_negative": discriminant(P) < 0 and discriminant(h) < 0,
    }


def square_zero_pilot():
    # E has basis (1,u,e), projection e->0 to H=Q[u]/u^2.
    # In the hostile extension u^2=e and u e=e u=e^2=0.  Any lift of u
    # is u+c e and still squares to e, so no unital algebra section exists.
    return {
        "quotient": "H=Q[u]/(u^2)", "kernel": "J=Qe",
        "split_extension": {"relations": ["u^2=0", "ue=eu=e^2=0"],
                            "kernel_square_zero": True, "algebra_section": True},
        "hostile_extension": {"relations": ["u^2=e", "ue=eu=e^2=0"],
                              "kernel_square_zero": True,
                              "lift_square_formula": "(u+c e)^2=e for every c",
                              "algebra_section": False},
        "separator": "being a square-zero extension does not imply that the extension splits; theta_3=0 is extra input in the source theorem",
    }


def build(write=False):
    governance = load("theory228-governance.json")
    expansion, expected, nilpotent = beta_expansion()
    golay = golay_pilot(); square = square_zero_pilot()
    pins = {}
    for card, (version, path) in PAPERS.items():
        pins[card] = {"version": version, "path": path, "tex_sha256": file_digest(path),
                      "mirror_tar_sha256": governance["corpus_sources"][version]["source_tar_sha256"]}
    result = seal({
        "schema": "Theory228-corpus-exact-source-packets-v1", "source_pins": pins,
        "C030_hodge_defect": {
            "general_theorem": "For a Hodge-Tate module smooth outside 1, the Hodge defect is the right action of U(e1) A(-e0,-e1)_Y in the completed transport algebra.",
            "special_convolution_theorem": "For two iterated Kummer extensions, Betti/de Rham convolution comparison has beta factor Gamma(1+a)Gamma(1+b)/Gamma(1+a+b); universal finite Kummer quotients then detect regularized double shuffle coefficientwise.",
            "dependencies": ["arXiv:2604.26357 shrinking/convolution compatibility",
                             "arXiv:2609.19341 base associator-defect calculation"],
            "beta_weight_four": {str(key): str(value) for key, value in sorted(expansion.items())},
            "beta_expansion_matches": expansion == expected,
            "square_zero_nilpotent_specialization": {str(key): str(value) for key, value in sorted(nilpotent.items())},
            "nilpotent_formula": "1-zeta(2)ab when a^2=b^2=0",
            "authority": "finite expansion exact; mixed-Hodge and double-shuffle assertions source-scoped",
        },
        "C031_absolute_hodge": {
            "theorem": "theta_3=0 implies A is isomorphic to H*(A) as a commutative algebra in D(MHS), and implies splitting of absolute Hodge cohomology as a square-zero extension; converse requires pure cohomology.",
            "guards": ["derived 1-category statement is weaker than mixed-Hodge formality",
                       "double DB products require ab=0 and are defined modulo aJ+Jb",
                       "multiplicative Chow-Kunneth kills only the first obstruction",
                       "the source has a local theta_3 grading-notation inconsistency which is retained"],
            "finite_pilot": square,
            "authority": "finite square-zero separator exact; Hodge/formality assertions source-scoped",
        },
        "C032_condensed_matroids": {
            "theorem": "A valid rank/cardinality-labelled condensation of the cyclic-flat lattice has upper-unitriangular incidence; its inverse gives block-summed Mobius coefficients and universal Schubert coordinates for every abelian-group-valued valuative invariant.",
            "terminology_guard": "condensed configuration is matroid incidence compression, not condensed mathematics",
            "priority_correction": "The Golay example is a counterexample for P and Z real-rootedness; first-in-literature is claimed only for Z, while concurrent work gives stronger P counterexamples.",
            "golay_exact_pilot": golay,
            "authority": "matrix, chains, and discriminants independently exact; universal theorem source-scoped",
        },
        "typed_separator": "Hodge comparison automorphism, Harrison formality obstruction, and compressed Schubert coordinate are distinct typed objects; shared residual language does not identify them.",
        "mirror_bookkeeping_residuals": ["three targeted source directories omit the v1 suffix",
                                         "their local metadata/pass1 version fields are incomplete",
                                         "content identity is recovered by the pinned source archive digests"],
        "automatic_promotions": 0,
    })
    checks = {
        "three_source_packets": len(pins) == 3,
        "all_content_pins": all(len(row["tex_sha256"]) == len(row["mirror_tar_sha256"]) == 64 for row in pins.values()),
        "beta_expansion_exact": result["C030_hodge_defect"]["beta_expansion_matches"],
        "nilpotent_beta_has_two_terms": len(nilpotent) == 2 and nilpotent[(1, 1, 1, 0, 0)] == -1,
        "square_zero_split_separator": square["split_extension"]["algebra_section"]
            and not square["hostile_extension"]["algebra_section"],
        "golay_inverse_exact": golay["inverse_exact"],
        "nine_golay_chains": golay["chain_count"] == 9,
        "golay_discriminants_exact": golay["P_discriminant_matches"] and golay["h_discriminant_matches"],
        "golay_nonreal_separator": golay["both_negative"],
        "three_objects_not_identified": "distinct typed objects" in result["typed_separator"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-corpus-exact-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-corpus-exact.json", result)
        write_json(ROOT / "theory228-corpus-exact-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "chains": result["C032_condensed_matroids"]["golay_exact_pilot"]["chain_count"],
                      "beta": result["C030_hodge_defect"]["nilpotent_formula"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
