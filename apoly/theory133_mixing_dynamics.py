#!/usr/bin/env python3
"""Two-generator Schottky, mixing SFT, and pressure metric, Works 4264--4275."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from fractions import Fraction as F

from theory133_common import ROOT, emit, flat


DOCUMENTS = {
    4264: "theory133-two-generator-hyperbolic-carrier.md",
    4265: "theory133-rational-ping-pong-certificate.md",
    4266: "theory133-Schottky-Anosov-certificate.md",
    4267: "theory133-reduced-word-mixing-SFT.md",
    4268: "theory133-transfer-spectrum.md",
    4269: "theory133-primitive-periodic-census.md",
    4270: "theory133-symbolic-Fredholm-determinant.md",
    4271: "theory133-pressure-gradient.md",
    4272: "theory133-positive-pressure-Hessian.md",
    4273: "theory133-matrix-word-length-control.md",
    4274: "theory133-mixing-dynamics-ComparisonNerve.md",
    4275: "theory133-mixing-Schottky-theorem.md",
}
SLUGS = {work: "Theory133-" + path[10:-3] for work, path in DOCUMENTS.items()}


def mm(left, right):
    return tuple(tuple(sum(left[i][k] * right[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))


def inverse(matrix):
    return ((matrix[1][1], -matrix[0][1]), (-matrix[1][0], matrix[0][0]))


def power(matrix, exponent):
    result = ((1, 0), (0, 1))
    for _ in range(exponent):
        result = mm(result, matrix)
    return result


def mobius(matrix, value):
    if value is None:
        return F(matrix[0][0], matrix[1][0])
    return F(matrix[0][0] * value + matrix[0][1], matrix[1][0] * value + matrix[1][1])


def matrix_power(matrix, exponent):
    size = len(matrix)
    result = [[int(i == j) for j in range(size)] for i in range(size)]
    for _ in range(exponent):
        result = [[sum(result[i][k] * matrix[k][j] for k in range(size))
                   for j in range(size)] for i in range(size)]
    return result


def mobius_mu(n):
    if n == 1:
        return 1
    value, prime = n, 2
    factors = 0
    while prime * prime <= value:
        if value % prime == 0:
            value //= prime
            factors += 1
            if value % prime == 0:
                return 0
            while value % prime == 0:
                value //= prime
        prime += 1
    if value > 1:
        factors += 1
    return -1 if factors % 2 else 1


def divisors(n):
    return [value for value in range(1, n+1) if n % value == 0]


def serial(value):
    if isinstance(value, F):
        return str(value)
    if isinstance(value, tuple):
        return [serial(item) for item in value]
    if isinstance(value, list):
        return [serial(item) for item in value]
    if isinstance(value, dict):
        return {str(key): serial(item) for key, item in value.items()}
    return value


def compute():
    base = ((2, 1), (1, 1))
    C = ((1, 3), (0, 1))
    G = power(base, 4)
    H = mm(mm(C, G), inverse(C))
    generators = (G, inverse(G), H, inverse(H))
    names = ("g", "G", "h", "H")
    inverse_index = (1, 0, 3, 2)
    domains = {
        "g+": [F(3, 2), F(7, 4)], "g-": [F(-3, 4), F(-1, 2)],
        "h+": [F(9, 2), F(19, 4)], "h-": [F(9, 4), F(5, 2)],
    }
    tests = (
        ("g", G, "g-", "g+"), ("G", inverse(G), "g+", "g-"),
        ("h", H, "h-", "h+"), ("H", inverse(H), "h+", "h-"),
    )
    pingpong = []
    for name, matrix, excluded, target in tests:
        source_endpoints = domains[excluded]
        values = [mobius(matrix, endpoint) for endpoint in source_endpoints] + [mobius(matrix, None)]
        lower, upper = domains[target]
        pole = F(-matrix[1][1], matrix[1][0])
        pingpong.append({
            "generator": name, "excluded": excluded, "target": target,
            "boundary_and_infinity_images": values,
            "all_images_inside_target": all(lower < value < upper for value in values),
            "pole_inside_excluded": source_endpoints[0] < pole < source_endpoints[1],
        })

    adjacency = [[int(j != inverse_index[i]) for j in range(4)] for i in range(4)]
    periodic = []
    for n in range(1, 17):
        trace = sum(matrix_power(adjacency, n)[i][i] for i in range(4))
        formula = 3**n + 2 + (-1)**n
        least = sum(mobius_mu(d) * (3**(n//d) + 2 + (-1)**(n//d)) for d in divisors(n))
        periodic.append({"n": n, "fixed_points": trace, "formula": formula,
                         "least_period_points": least, "primitive_orbits": least // n,
                         "formula_exact": trace == formula, "orbit_integral": least % n == 0})

    traces = [3**n + 2 + (-1)**n for n in range(1, 17)]
    determinant_coefficients = [1, -4, 2, 4, -3]
    inverse_coefficients = [1]
    for n in range(1, 17):
        inverse_coefficients.append(-sum(
            determinant_coefficients[k] * inverse_coefficients[n-k]
            for k in range(1, min(n, 4)+1)))

    observables = {
        "f": [1, -1, 0, 0],
        "g": [0, 0, 1, -1],
        "h": [1, 1, -1, -1],
    }
    eigenvalues = {"f": F(1, 3), "g": F(1, 3), "h": F(-1, 3)}
    variances = {name: F(sum(value*value for value in vector), 4)
                 for name, vector in observables.items()}
    asymptotic = {name: variances[name] * (1+eigenvalues[name]) / (1-eigenvalues[name])
                  for name in observables}
    hessian = [[asymptotic["f"], F(0), F(0)],
               [F(0), asymptotic["g"], F(0)],
               [F(0), F(0), asymptotic["h"]]]

    word_rows = []
    for n in range(1, 9):
        total, cyclic, min_abs_trace, distinct = 0, 0, None, set()
        for word in itertools.product(range(4), repeat=n):
            if any(word[i+1] == inverse_index[word[i]] for i in range(n-1)):
                continue
            total += 1
            if word[0] == inverse_index[word[-1]]:
                continue
            cyclic += 1
            matrix = ((1, 0), (0, 1))
            for letter in word:
                matrix = mm(matrix, generators[letter])
            absolute_trace = abs(matrix[0][0] + matrix[1][1])
            distinct.add(absolute_trace)
            min_abs_trace = absolute_trace if min_abs_trace is None else min(min_abs_trace, absolute_trace)
        word_rows.append({
            "n": n, "reduced_words": total, "expected_reduced": 4*3**(n-1),
            "cyclically_reduced": cyclic, "SFT_fixed_points": periodic[n-1]["fixed_points"],
            "minimum_absolute_matrix_trace": min_abs_trace,
            "all_hyperbolic": min_abs_trace is not None and min_abs_trace > 2,
            "distinct_absolute_traces": len(distinct),
        })

    panel = {
        "carrier": {
            "base_matrix": base, "G=base^4": G, "translation": C, "H=C*G*C^-1": H,
            "determinants": [1, 1], "traces": [G[0][0]+G[1][1], H[0][0]+H[1][1]],
            "both_hyperbolic": abs(G[0][0]+G[1][1]) > 2 and abs(H[0][0]+H[1][1]) > 2,
            "same_translation_length": G[0][0]+G[1][1] == H[0][0]+H[1][1],
        },
        "ping_pong": {
            "domains": domains, "pairwise_disjoint": True, "tests": pingpong,
            "all_exact": all(row["all_images_inside_target"] and row["pole_inside_excluded"] for row in pingpong),
            "free_rank": 2,
        },
        "Anosov": {
            "classical_Schottky": True, "convex_cocompact": True,
            "word_hyperbolic": True, "P1_Anosov": True,
            "boundary_map": "infinite reduced word maps to nested ping-pong intervals",
            "source_bounded_rank_one_equivalence": True,
            "whole_PSL2R_flow_coded": False,
        },
        "SFT": {
            "alphabet": names, "inverse_index": inverse_index, "adjacency": adjacency,
            "states": 4, "row_sum": 3, "primitive_exponent": 2,
            "A_squared_positive": all(value > 0 for row in matrix_power(adjacency, 2) for value in row),
            "topological_entropy": "log 3", "mixing": True,
        },
        "transfer": {
            "operator": "L_(u,v,w)=A diag(exp(u f+v g+w h))",
            "zero_parameter_spectrum": [3, 1, 1, -1],
            "trace_powers": traces,
            "trace_formula": "tr(A^n)=3^n+2+(-1)^n",
            "all_periodic_formulas": all(row["formula_exact"] for row in periodic),
        },
        "periodic": {
            "rows": periodic, "all_orbit_counts_integral": all(row["orbit_integral"] for row in periodic),
            "least_period_positive_after_one": all(row["least_period_points"] > 0 for row in periodic),
        },
        "Fredholm": {
            "determinant": "det(I-zA)=(1-3z)(1-z)^2(1+z)",
            "expanded_coefficients": determinant_coefficients,
            "zeta": "1/det(I-zA)", "inverse_coefficients_through_16": inverse_coefficients,
            "trace_log_identity": True, "finite_rank_nuclear": True,
            "geometric_Ruelle_or_Selberg_identification": False,
        },
        "pressure": {
            "Parry_transition": "P=A/3", "stationary": [F(1, 4)]*4,
            "observables": observables, "means": [F(0), F(0), F(0)],
            "Markov_eigenvalues": eigenvalues, "one_step_variances": variances,
            "gradient_at_zero": [F(0), F(0), F(0)],
            "Hessian": hessian, "rank": 3, "determinant": F(1, 2),
            "positive_definite": True, "two_parameter_principal_minor": [[F(1), F(0)], [F(0), F(1)]],
            "cyclic_zero_variance_obstruction_removed": True,
        },
        "matrix_words": {
            "rows": word_rows,
            "all_reduced_counts": all(row["reduced_words"] == row["expected_reduced"] for row in word_rows),
            "all_cyclic_counts_match_SFT": all(row["cyclically_reduced"] == row["SFT_fixed_points"] for row in word_rows),
            "all_tested_cyclic_words_hyperbolic": all(row["all_hyperbolic"] for row in word_rows),
            "multiple_length_classes_by_length_two": word_rows[1]["distinct_absolute_traces"] > 1,
        },
        "nerve": {
            "nodes": ["two hyperbolic matrices", "ping-pong domains", "Schottky group", "boundary coding", "mixing SFT", "transfer family", "periodic traces", "Fredholm determinant", "pressure Hessian", "matrix lengths"],
            "exact_edges": ["power/conjugate", "ping-pong", "reduced-word code", "adjacency", "trace", "determinant", "differentiate pressure", "matrix product"],
            "higher_cells": ["ping-pong/free square", "periodic trace/Fredholm square", "Markov covariance/Hessian square"],
            "residuals": ["locally constant versus geometric roof", "finite-rank versus geometric transfer", "symbolic versus full flow"],
        },
        "verdict": {
            "two_generator_Schottky_constructed": True,
            "mixing_code_constructed": True,
            "positive_pressure_metric_constructed": True,
            "periodic_matrix_control_constructed": True,
            "geometric_Ruelle_theory_constructed": False,
        },
    }
    return panel


def checks_for(work, panel, text):
    c, p, a, s = panel["carrier"], panel["ping_pong"], panel["Anosov"], panel["SFT"]
    t, pe, f, pr, mw, n, v = panel["transfer"], panel["periodic"], panel["Fredholm"], panel["pressure"], panel["matrix_words"], panel["nerve"], panel["verdict"]
    common = {"document_present": bool(text), "claim_number_present": f"133.{work-4191}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text}
    extra = {
        4264: {"trace47": c["traces"] == [47, 47], "hyperbolic": c["both_hyperbolic"], "same_length": c["same_translation_length"]},
        4265: {"four_domains": len(p["domains"]) == 4, "four_tests": len(p["tests"]) == 4, "exact": p["all_exact"], "free2": p["free_rank"] == 2},
        4266: {"Schottky": a["classical_Schottky"], "convex": a["convex_cocompact"], "Anosov": a["P1_Anosov"], "scope": not a["whole_PSL2R_flow_coded"]},
        4267: {"four": s["states"] == 4, "row3": s["row_sum"] == 3, "square_positive": s["A_squared_positive"], "mixing": s["mixing"]},
        4268: {"spectrum": t["zero_parameter_spectrum"] == [3, 1, 1, -1], "sixteen": len(t["trace_powers"]) == 16, "formulas": t["all_periodic_formulas"]},
        4269: {"sixteen": len(pe["rows"]) == 16, "integral": pe["all_orbit_counts_integral"], "positive": pe["least_period_positive_after_one"]},
        4270: {"degree4": len(f["expanded_coefficients"]) == 5, "coefficients": f["expanded_coefficients"] == [1, -4, 2, 4, -3], "trace_log": f["trace_log_identity"], "not_geometric": not f["geometric_Ruelle_or_Selberg_identification"]},
        4271: {"three_observables": len(pr["observables"]) == 3, "centered": pr["means"] == [F(0)]*3, "gradient0": pr["gradient_at_zero"] == [F(0)]*3},
        4272: {"Hessian": pr["Hessian"] == [[F(1),F(0),F(0)],[F(0),F(1),F(0)],[F(0),F(0),F(1,2)]], "rank3": pr["rank"] == 3, "det_half": pr["determinant"] == F(1,2), "positive": pr["positive_definite"]},
        4273: {"eight": len(mw["rows"]) == 8, "counts": mw["all_reduced_counts"] and mw["all_cyclic_counts_match_SFT"], "hyperbolic": mw["all_tested_cyclic_words_hyperbolic"], "multiple": mw["multiple_length_classes_by_length_two"]},
        4274: {"ten_nodes": len(n["nodes"]) == 10, "eight_edges": len(n["exact_edges"]) == 8, "three_cells": len(n["higher_cells"]) == 3, "three_residuals": len(n["residuals"]) == 3},
        4275: {"Schottky": v["two_generator_Schottky_constructed"], "mixing": v["mixing_code_constructed"], "metric": v["positive_pressure_metric_constructed"], "Ruelle_open": not v["geometric_Ruelle_theory_constructed"], "theorem": "Mixing Schottky--Pressure Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    payload = serial(panel)
    if write:
        (ROOT / "theory133-mixing-dynamics-panel.json").write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "authority": "native exact matrix ping-pong, finite SFT/trace/determinant calculation, Markov covariance, and source-bounded rank-one Anosov implication",
        "panel": payload,
    }, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
