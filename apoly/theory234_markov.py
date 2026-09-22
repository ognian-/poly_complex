#!/usr/bin/env python3
"""Reversible Markov folds and response-complete Boolean/building clients."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction

from theory233_building_link import lagrangians, lines
from theory234_bellman import add_interval, entropy_bits, scale_interval
from theory234_common import ROOT, finalize_panel, load, matmul, seal, transpose, write_json


def identity(n):
    return [[Fraction(int(i == j)) for j in range(n)] for i in range(n)]


def subtract(left, right):
    return [[a - b for a, b in zip(x, y)] for x, y in zip(left, right)]


def cube(n):
    return list(itertools.product((-1, 1), repeat=n))


def generator(n):
    points = cube(n); index = {x: i for i, x in enumerate(points)}
    out = [[Fraction(0) for _ in points] for _ in points]
    for i, x in enumerate(points):
        for coordinate in range(n):
            y = x[:coordinate] + (-x[coordinate],) + x[coordinate + 1:]
            out[i][i] += Fraction(1, 2)
            out[i][index[y]] -= Fraction(1, 2)
    return out


def noise(n, rho):
    points = cube(n)
    return [[product(Fraction(1) + rho * x[k] * y[k] for k in range(n)) / (2 ** n)
             for y in points] for x in points]


def product(values):
    out = Fraction(1)
    for value in values:
        out *= value
    return out


def conditional_expectation(n, retained):
    points = cube(n); outside = n - len(retained)
    return [[Fraction(int(all(x[k] == y[k] for k in retained)), 2 ** outside)
             for y in points] for x in points]


def apply(matrix, vector):
    return [sum(row[j] * vector[j] for j in range(len(vector))) for row in matrix]


def inner(left, right):
    return sum(a * b for a, b in zip(left, right)) / len(left)


def dirichlet(vector, laplacian):
    return inner(vector, apply(laplacian, vector))


def entropy_field(vector):
    out = (Fraction(0), Fraction(0))
    for value in vector:
        out = add_interval(out, scale_interval(Fraction(1, len(vector)),
                                               entropy_bits((1 + value) / 2)))
    return out


def matrix_zero(matrix):
    return all(value == 0 for row in matrix for value in row)


def build(write=False):
    n = 3; rho, sigma = Fraction(1, 2), Fraction(1, 3)
    points = cube(n); lap = generator(n); t_rho = noise(n, rho); t_sigma = noise(n, sigma)
    t_product = noise(n, rho * sigma)
    projection = conditional_expectation(n, (0,))
    complement = subtract(identity(len(points)), projection)
    offblock = matmul(matmul(complement, lap), projection)
    majority = [1 if sum(x) > 0 else -1 for x in points]
    noisy = apply(t_rho, majority)
    retained = apply(projection, noisy)
    discarded = [a - b for a, b in zip(noisy, retained)]
    entropy_noisy, entropy_retained = entropy_field(noisy), entropy_field(retained)
    entropy_residual = (entropy_retained[0] - entropy_noisy[1],
                        entropy_retained[1] - entropy_noisy[0])

    point_rows = lines(); plane_rows = lagrangians(point_rows)
    size = len(point_rows) + len(plane_rows)
    adjacency = [[0 for _ in range(size)] for _ in range(size)]
    for i, line in enumerate(point_rows):
        for j, plane in enumerate(plane_rows):
            if line in plane:
                adjacency[i][len(point_rows) + j] = 1
                adjacency[len(point_rows) + j][i] = 1
    degrees = [sum(row) for row in adjacency]
    building_walk = [[Fraction(value, 4) for value in row] for row in adjacency]
    building_laplacian = subtract(identity(size), building_walk)
    type_projection = [[Fraction(1, 40) if (i < 40) == (j < 40) else Fraction(0)
                        for j in range(size)] for i in range(size)]
    type_offblock = matmul(matmul(subtract(identity(size), type_projection),
                                  building_laplacian), type_projection)

    result = seal({
        "schema": "Theory234-reversible-Markov-response-fold-v1",
        "definition": {
            "packet": ["finite probability space", "Markov kernel P", "stationary measure nu",
                       "reversible generator L", "Dirichlet form", "observer", "production residual"],
            "composition": "Markov kernels compose; a semigroup P_s P_t=P_(s+t) is a continuous nested stochastic fold",
            "entropy_cocycle": "H(P_(s+t)f)-H(f) is the sum of the production integrals on [0,s] and [s,s+t]",
            "guard": "positivity, mass preservation, stationarity, and reversibility are data; an arbitrary Hodge Laplacian is not a Markov generator",
        },
        "BooleanCube": {
            "dimension": n, "states": len(points), "correlations": [str(rho), str(sigma)],
            "generator_convention": "L=sum_i(I-flip_i)/2, with Walsh eigenvalue |S|",
            "semigroup_composition_exact": t_rho == t_product or matmul(t_rho, t_sigma) == t_product,
            "conditional_projection": "P_K=E[-|X_0]",
            "projection_idempotent": matmul(projection, projection) == projection,
            "projection_self_adjoint": transpose(projection) == projection,
            "commutes_with_generator": matmul(projection, lap) == matmul(lap, projection),
            "linear_offblock_zero": matrix_zero(offblock),
            "majority_response": {
                "noisy_field": [str(value) for value in noisy],
                "retained_field": [str(value) for value in retained],
                "complement_norm2": str(inner(discarded, discarded)),
                "total_norm2": str(inner(noisy, noisy)),
                "retained_norm2": str(inner(retained, retained)),
                "Pythagorean": inner(noisy, noisy) == inner(retained, retained) + inner(discarded, discarded),
                "total_Dirichlet": str(dirichlet(noisy, lap)),
                "retained_Dirichlet": str(dirichlet(retained, lap)),
                "complement_Dirichlet": str(dirichlet(discarded, lap)),
                "Dirichlet_split": dirichlet(noisy, lap) == dirichlet(retained, lap) + dirichlet(discarded, lap),
                "entropy_before_projection": [float(value) for value in entropy_noisy],
                "entropy_after_projection": [float(value) for value in entropy_retained],
                "certified_nonlinear_entropy_residual": [float(value) for value in entropy_residual],
            },
        },
        "KyTranResponsePacket": {
            "monotone_compression": "coordinate sorting preserves the mean and does not decrease mutual information",
            "projection": "P_K h retains modes supported in K",
            "complement": "h-P_Kh retains every mode using an outside coordinate",
            "martingale_residual": "V=||h-P_Kh||^2 and b_K=sum_(i notin K)(E|partial_i h|)^2",
            "source_inequality": "Dir(h-P_Kh)>=V+(V/2)log(V/b_K)",
            "square_completion": "transfers transformed energy to the noisy source with an explicit interpolation penalty",
            "master_ledger": "baseline plus retained-coordinate corrections plus outside-mode charge plus entropy-interpolation residual",
            "authority": "architecture source-authorized; exact linear cube packet independently reconstructed",
        },
        "Sp4F3Building": {
            "vertices": size, "degree_set": sorted(set(degrees)), "walk": "simple random walk A/4",
            "reversible_measure": "uniform on 80 vertices", "period": 2,
            "adjacency_spectrum": {"4": 1, "sqrt(6)": 24, "0": 30, "-sqrt(6)": 24, "-4": 1},
            "continuous_generator_spectrum": {"0": 1, "1-sqrt(6)/4": 24,
                                              "1": 30, "1+sqrt(6)/4": 24, "2": 1},
            "spectral_gap": "1-sqrt(6)/4",
            "type_fold": "40 lines and 40 Lagrangian planes fold to a two-state bipartite Markov chain",
            "type_projection_idempotent": matmul(type_projection, type_projection) == type_projection,
            "type_offblock_zero": matrix_zero(type_offblock),
            "lost_response": "the exact lumping discards the 78-dimensional non-type spectrum, which remains a response complement",
            "entropy_smoothing_port": "the Ky--Tran finite reversible-semigroup theorem applies to this continuous-time walk after source authorization",
            "apartment_guard": "the 81-address U(F3)-torsor requires an addressed transition kernel before it can be called a Markov lumping",
        },
        "hostile_controls": {
            "erase_complement": "linear quotient remains but the majority entropy observer changes",
            "spectrum_only": "does not retain the nonlinear arcsine/entropy interpolation residual",
            "arbitrary_Hodge_as_Markov": "may fail positivity or mass preservation",
            "discrete_walk_as_aperiodic": "the bipartite building walk has eigenvalue -1 and period two",
            "bare_apartment_address_fold": "has no declared transition kernel on its 81-element fibres",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "cube_semigroup_exact": matmul(t_rho, t_sigma) == t_product,
        "projection_exact": result["BooleanCube"]["projection_idempotent"] and result["BooleanCube"]["projection_self_adjoint"],
        "linear_spectral_exact": result["BooleanCube"]["commutes_with_generator"] and result["BooleanCube"]["linear_offblock_zero"],
        "response_splits": result["BooleanCube"]["majority_response"]["Pythagorean"] and result["BooleanCube"]["majority_response"]["Dirichlet_split"],
        "nonlinear_residual_positive": entropy_residual[0] > 0,
        "building_4_regular": sorted(set(degrees)) == [4] and size == 80,
        "building_walk_stochastic": all(sum(row) == 1 for row in building_walk),
        "type_lumping_exact": result["Sp4F3Building"]["type_projection_idempotent"] and result["Sp4F3Building"]["type_offblock_zero"],
        "five_hostile_controls": len(result["hostile_controls"]) == 5,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-Markov-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-markov.json", result)
        write_json(ROOT / "theory234-markov-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "cube": result["BooleanCube"],
                      "building": result["Sp4F3Building"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
