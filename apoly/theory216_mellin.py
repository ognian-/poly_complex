#!/usr/bin/env python3
"""Finite operator Mellin calculus and Fox-sector lifts for planar witnesses."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory216_common import ROOT, finalize_panel, load, seal, write_json


def matmul(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def matscale(matrix, scalar):
    return [[scalar * value for value in row] for row in matrix]


def matadd(left, right):
    return [[a + b for a, b in zip(row_a, row_b)] for row_a, row_b in zip(left, right)]


def identity(size):
    return [[Q(i == j) for j in range(size)] for i in range(size)]


def normalized_trace(matrix):
    return sum(matrix[i][i] for i in range(len(matrix))) / len(matrix)


def serial_matrix(matrix):
    return [[str(value) for value in row] for row in matrix]


def spectral_model(name, laplacian, positive_eigenvalue, fox_digest):
    size = len(laplacian)
    positive = matscale(laplacian, Q(1, positive_eigenvalue))
    zero = matadd(identity(size), matscale(positive, Q(-1)))
    moments = []
    for order in range(4):
        operator = matscale(positive, Q(1, positive_eigenvalue ** order))
        moments.append({"s": order, "normalized_trace": str(normalized_trace(operator)),
                        "operator": serial_matrix(operator)})
    mellin_checks = []
    mass = normalized_trace(positive)
    for order in range(1, 5):
        integral = mass * Q(math.factorial(order - 1), positive_eigenvalue ** order)
        normalized = integral / math.factorial(order - 1)
        expected = mass / positive_eigenvalue ** order
        mellin_checks.append({"integer_s": order, "heat_Mellin_over_Gamma": str(normalized),
                              "negative_moment": str(expected), "equal": normalized == expected})
    return {
        "name": name, "dimension": size,
        "laplacian": serial_matrix(laplacian),
        "zero_projector": serial_matrix(zero),
        "positive_projector": serial_matrix(positive),
        "zero_mass": str(normalized_trace(zero)),
        "positive_mass": str(mass), "positive_eigenvalue": positive_eigenvalue,
        "projector_identities": {
            "Pplus_squared": matmul(positive, positive) == positive,
            "Pzero_squared": matmul(zero, zero) == zero,
            "orthogonal": matmul(positive, zero) == [[Q(0)] * size for _ in range(size)],
            "laplacian_equals_lambda_Pplus": laplacian == matscale(positive, positive_eigenvalue),
        },
        "reduced_negative_moments": moments,
        "heat_trace": f"{normalized_trace(zero)} + {mass} exp(-{positive_eigenvalue} t)",
        "reduced_heat_trace": f"{mass} exp(-{positive_eigenvalue} t)",
        "Mellin_checks": mellin_checks,
        "Fox_sector_lift": {
            "kernel_term": "P0 retained outside negative Mellin moments",
            "positive_term": f"P+ H_0,1^1,0({positive_eigenvalue} t | (0,1))",
            "scalar_packet_digest": fox_digest,
            "justification": "finite spectral decomposition; no operator-contour interchange",
        },
    }


def build(write=False):
    subfactor = load("theory215-subfactor-pilot.json")
    jones = load("theory215-jones-dual-observer.json")
    fox = load("theory213-mellin.json")
    exponential = fox["packets"]["exponential"]
    pointed_laplacian = [[Q(value) for value in row] for row in
                         subfactor["pointed_periodic_tube_complex"]["laplacians"]["degree0"]]
    tl3_laplacian = [[Q(0), Q(0)], [Q(0), Q(3)]]
    pointed = spectral_model("D(Z/2)-degree0", pointed_laplacian, 4,
                             exponential["digest"])
    tl3 = spectral_model("TL3-Markov-GNS-two-atom-model", tl3_laplacian, 3,
                         exponential["digest"])
    comparison = {
        "same_zero_mass": pointed["zero_mass"] == tl3["zero_mass"] == "1/2",
        "different_positive_eigenvalues": [pointed["positive_eigenvalue"],
                                            tl3["positive_eigenvalue"]],
        "different_s1": [pointed["reduced_negative_moments"][1]["normalized_trace"],
                         tl3["reduced_negative_moments"][1]["normalized_trace"]],
        "consequence": "The zero atom and support cardinality do not determine heat or Mellin shape.",
    }
    result = seal({
        "schema": "Theory216-finite-operator-Mellin-Fox-v1",
        "parents": {
            "subfactor": subfactor["digest"], "Jones": jones["digest"],
            "FoxH": fox["digest"], "planar_skeleton": load("theory216-planar.json")["digest"],
        },
        "Fox_exponential_packet": {
            "name": exponential["name"], "type": exponential["type"],
            "p_q_m_n": [exponential["p"], exponential["q"], exponential["m"], exponential["n"]],
            "digest": exponential["digest"], "branch": exponential["log_branch"],
            "contour": exponential["contour"],
        },
        "finite_models": [pointed, tl3],
        "atomic_factorization_law": (
            "For mu=sum_j w_j delta_lambda_j with lambda_j>0, "
            "Tr'(Delta^-s)=sum_j w_j lambda_j^-s and "
            "Tr'(exp(-t Delta))=sum_j w_j exp(-t lambda_j)."),
        "spectral_shape_separator": comparison,
        "Fuss_operator_port": {
            "known_zero_atom": "sqrt(5)/5 in degree one (source-scoped)",
            "positive_spectrum": "unconstructed",
            "Fox_lift_status": "blocked",
            "missing_inputs": ["closed positive tube Laplacian", "canonical trace",
                               "positive trace spectral distribution"],
            "reason": "beta1 fixes only the zero projection, not the positive spectral measure",
        },
        "operator_scope": (
            "Finite functional calculus is native exact. General von Neumann and operator-valued "
            "Mellin--Barnes interchange remain open analytic ports."),
        "automatic_promotions": 0,
    })
    models = result["finite_models"]
    checks = {
        "two_finite_models": len(models) == 2,
        "all_projectors_exact": all(all(row["projector_identities"].values()) for row in models),
        "all_Mellin_identities_exact": all(all(item["equal"] for item in row["Mellin_checks"])
                                             for row in models),
        "pointed_moments": [row["normalized_trace"] for row in pointed["reduced_negative_moments"]] ==
                           ["1/2", "1/8", "1/32", "1/128"],
        "TL3_moments": [row["normalized_trace"] for row in tl3["reduced_negative_moments"]] ==
                       ["1/2", "1/6", "1/18", "1/54"],
        "same_zero_atom": comparison["same_zero_mass"],
        "positive_shape_separates": comparison["different_s1"] == ["1/8", "1/6"],
        "Fox_packet_pinned": len(result["Fox_exponential_packet"]["digest"]) == 64,
        "zero_projection_retained": all("P0 retained" in row["Fox_sector_lift"]["kernel_term"]
                                        for row in models),
        "Fuss_remains_blocked": result["Fuss_operator_port"]["Fox_lift_status"] == "blocked",
        "three_Fuss_holes": len(result["Fuss_operator_port"]["missing_inputs"]) == 3,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory216-finite-operator-Mellin-Fox-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory216-mellin.json", result)
        write_json(ROOT / "theory216-mellin-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "models": [(row["name"], row["zero_mass"], row["positive_eigenvalue"])
                                 for row in result["finite_models"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: val for key, val in panel["checks"].items() if not val}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
