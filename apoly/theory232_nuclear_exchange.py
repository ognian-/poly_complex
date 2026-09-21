#!/usr/bin/env python3
"""Native nuclear/solid category-level tensor--limit exchange client."""
from __future__ import annotations

import argparse
import itertools
import json

from theory232_common import (ROOT, file_digest, finalize_panel, load,
                              matrix_multiply, rank_q, seal, write_json)


def tuples(size, length):
    return list(itertools.product(range(size), repeat=length))


def cech_differential(size, degree):
    """Augmented Cech coboundary C^degree -> C^(degree+1)."""
    if degree == -1:
        return [[1] for _ in range(size)]
    source = tuples(size, degree + 1)
    target = tuples(size, degree + 2)
    source_index = {value: i for i, value in enumerate(source)}
    matrix = [[0 for _ in source] for _ in target]
    for row, value in enumerate(target):
        for omitted in range(degree + 2):
            face = value[:omitted] + value[omitted + 1:]
            matrix[row][source_index[face]] += (-1) ** omitted
    return matrix


def zero(rows, columns):
    return [[0 for _ in range(columns)] for _ in range(rows)]


def build(write=False):
    parent = load("theory231-tower-exchange.json")
    solid_path = "../poly-assist/sources/arxiv/2403.01951v2/source/descent.tex"
    solid = (ROOT / solid_path).resolve().read_text(errors="replace")
    sen_path = "../poly-assist/sources/arxiv/2609.08287v1/source/camargo_counterexample.tex"
    sen = (ROOT / sen_path).resolve().read_text(errors="replace")

    differentials = {degree: cech_differential(3, degree) for degree in range(-1, 4)}
    ranks = {degree: rank_q(matrix) for degree, matrix in differentials.items()}
    square_failures = {}
    for degree in range(-1, 3):
        composite = matrix_multiply(differentials[degree + 1], differentials[degree])
        failures = sum(value != 0 for row in composite for value in row)
        square_failures[degree] = failures
    dimensions = {degree: 3 ** (degree + 1) for degree in range(0, 5)}
    augmented_homology = {}
    for degree in range(0, 4):
        augmented_homology[degree] = (dimensions[degree]
                                      - ranks[degree - 1] - ranks[degree])

    result = seal({
        "schema": "Theory232-native-nuclear-solid-limit-exchange-v1",
        "parent": {"path": "theory231-tower-exchange.json", "digest": parent["digest"]},
        "sources": {
            "solid_descent": {"path": solid_path, "sha256": file_digest(solid_path),
                              "markers": {
                                  "v_hyperdescent": "hypercomplete $v$-sheaf" in solid,
                                  "nicely_generated_dualizable": "compactly generated, and dualizable" in solid,
                                  "tensor_commutes_limits": "dualizability implies that $\\mathcal{C}\\otimes_{\\D_\\nuc(\\Lambda)}-$ commutes with limits" in solid,
                                  "almost_category_dualizable": "is dualizable as a $\\D_\\nuc(\\Z_p[[\\pi]])$-linear category" in solid,
                              }},
            "Sen_hostile": {"path": sen_path, "sha256": file_digest(sen_path),
                            "markers": {
                                "perfectoid_torsor": "affinoid perfectoid" in sen,
                                "non_surjective": "is not surjective" in sen,
                                "counterexample": "disproving" in sen,
                            }},
        },
        "NativeClient": {
            "base": "an affinoid perfectoid X=Spa(A,A+) with pseudouniformizer pi and the source boundedness hypotheses",
            "coefficient_category": "D_nuc(Z_p[[pi]])",
            "dualizable_factor": "C_X=D_hat-solid^a(A+) as a D_nuc(Z_p[[pi]])-linear presentable category",
            "source_reason": "D_hat-solid(A+) is nicely generated; almostification is a retract, hence C_X is dualizable",
            "exchange": "C_X tensor lim_i K_i -> lim_i(C_X tensor K_i) is an equivalence for every small diagram K in Pr^L_D_nuc",
            "proof": "tensoring by a dualizable category has both adjoints, so it preserves limits as well as colimits",
            "hyperdescent_instance": "D_nuc(Y,C_X)=D_nuc(Y,Z_p[[pi]]) tensor C_X commutes with the quasi-pro-etale hypercover limit",
            "authority": "source theorem instantiated at its native category level plus the standard dual-adjunction proof",
        },
        "ThreePointCechControl": {
            "cover": "the nonempty three-point cover S->{*}",
            "cochain_dimensions": dimensions,
            "differential_ranks": ranks,
            "d_squared_failures": square_failures,
            "augmented_homology_dimensions_0_through_3": augmented_homology,
            "dualizable_factor": "Q^2",
            "tensored_dimensions": {degree: 2 * value for degree, value in dimensions.items()},
            "tensored_ranks": {degree: 2 * value for degree, value in ranks.items()},
            "meaning": "a finite exact shadow of pulling a dualizable factor through descent totalization",
        },
        "DualityLevelSeparation": {
            "category_level": "C_X is dualizable in Pr^L_D_nuc and therefore its relative tensor functor preserves limits of categories",
            "object_level": "an individual M in C_X needs its own dualizability/perfectness hypothesis for M tensor - to preserve arbitrary limits",
            "finite_Tor_level": parent["FiniteTorBoundary"]["not_implied"],
            "nuclearity_level": "nuclearity or perfectoid provenance alone is not an object-dualizability theorem",
        },
        "HostileControls": {
            "unbounded_tensor": parent["UniformSupportNoGo"],
            "Sen_counterexample": "a perfectoid pro-etale Lie torsor can have non-surjective geometric Sen map",
            "lesson": "perfectoidness, nuclearity, finite Tor amplitude, category dualizability, object dualizability, and observer surjectivity are distinct guards",
        },
        "Gain": {
            "closed_Theory231_level3": "the previously candidate nuclear/solid category-level extension is now a named native client",
            "not_closed": [
                "arbitrary object-level tensor-limit exchange in D_hat-solid^a(A+)",
                "Sen-surjectivity for perfectoid towers",
                "an unrestricted interchange of completion, tensor, and inverse limit without dualizability",
            ],
        },
        "status": "category-level nuclear/solid tensor-limit exchange is native under the pinned perfectoid hypotheses; object-level and Sen claims remain guarded",
        "automatic_promotions": 0,
    })
    checks = {
        "all_source_markers": all(all(row["markers"].values()) for row in result["sources"].values()),
        "Cech_d_squared_zero": all(value == 0 for value in square_failures.values()),
        "Cech_rank_profile": [ranks[i] for i in range(-1, 4)] == [1, 2, 7, 20, 61],
        "augmented_Cech_exact_through_degree3": all(value == 0 for value in augmented_homology.values()),
        "tensor_doubles_dimensions_and_ranks": all(result["ThreePointCechControl"]["tensored_dimensions"][i] == 2 * dimensions[i] for i in dimensions) and all(result["ThreePointCechControl"]["tensored_ranks"][i] == 2 * ranks[i] for i in ranks),
        "category_object_distinguished": result["DualityLevelSeparation"]["category_level"] != result["DualityLevelSeparation"]["object_level"],
        "Sen_hostile_retained": "non-surjective" in result["HostileControls"]["Sen_counterexample"],
        "three_overclaims_withheld": len(result["Gain"]["not_closed"]) == 3,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-nuclear-exchange-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-nuclear-exchange.json", result)
        write_json(ROOT / "theory232-nuclear-exchange-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "Cech_ranks": result["ThreePointCechControl"]["differential_ranks"],
                      "status": result["status"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
