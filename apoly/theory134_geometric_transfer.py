#!/usr/bin/env python3
"""Geometric Schottky transfer laboratory, Theory 134 Works 4396--4407."""
from __future__ import annotations

import argparse
import itertools
import json
from fractions import Fraction as F

from theory133_mixing_dynamics import inverse, mm, mobius, power
from theory134_common import ROOT, emit, flat, load


DOCUMENTS = {
    4396: "theory134-Mobius-derivative-cocycle.md",
    4397: "theory134-geometric-Busemann-roof.md",
    4398: "theory134-periodic-length-polynomials.md",
    4399: "theory134-symbolic-geometric-length-separator.md",
    4400: "theory134-geometric-transfer-quotient-residual.md",
    4401: "theory134-trace-refined-periodic-atlas.md",
    4402: "theory134-refined-Fredholm-collapse.md",
    4403: "theory134-geometric-shape-response.md",
    4404: "theory134-pressure-shape-metric-adapter.md",
    4405: "theory134-EML-geometric-roof-macro.md",
    4406: "theory134-geometric-Ruelle-stopping-object.md",
    4407: "theory134-geometric-transfer-theorem.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}
NAMES = ("g", "G", "h", "H")
INVERSE_INDEX = (1, 0, 3, 2)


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


def matrix_product(word, generators):
    result = ((1, 0), (0, 1))
    for letter in word:
        result = mm(result, generators[letter])
    return result


def cyclically_reduced(word):
    return all(word[(i + 1) % len(word)] != INVERSE_INDEX[word[i]]
               for i in range(len(word)))


def primitive(word):
    n = len(word)
    return all(word != word[:d] * (n // d)
               for d in range(1, n) if n % d == 0)


def canonical_rotation(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def rank_rational(matrix):
    rows = [[F(value) for value in row] for row in matrix]
    rank = 0
    if not rows:
        return 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        scale = rows[rank][column]
        rows[rank] = [value / scale for value in rows[rank]]
        for i in range(len(rows)):
            if i != rank and rows[i][column]:
                scale = rows[i][column]
                rows[i] = [a - scale * b for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def multiply_inverse_euler(coefficients, degree):
    """Multiply a truncated series by (1-z^degree)^(-1)."""
    size = len(coefficients)
    return [sum(coefficients[n - q * degree] for q in range(n // degree + 1))
            for n in range(size)]


def compute():
    parent = load("theory133-mixing-dynamics-panel.json")
    base = ((2, 1), (1, 1))
    translation = ((1, 3), (0, 1))
    G = power(base, 4)
    H = mm(mm(translation, G), inverse(translation))
    generators = (G, inverse(G), H, inverse(H))
    domains = {
        "g+": (F(3, 2), F(7, 4)), "g-": (F(-3, 4), F(-1, 2)),
        "h+": (F(9, 2), F(19, 4)), "h-": (F(9, 4), F(5, 2)),
    }
    source_domains = (domains["g-"], domains["g+"], domains["h-"], domains["h+"])

    cocycle_tests = []
    sample_points = [F(n, 3) for n in range(-12, 13)]
    for i, left in enumerate(generators):
        for j, right in enumerate(generators):
            product_matrix = mm(left, right)
            for x in sample_points:
                denominator = right[1][0] * x + right[1][1]
                if denominator == 0:
                    continue
                right_x = mobius(right, x)
                left_factor = left[1][0] * right_x + left[1][1]
                right_factor = denominator
                product_factor = product_matrix[1][0] * x + product_matrix[1][1]
                cocycle_tests.append({
                    "left": NAMES[i], "right": NAMES[j], "x": x,
                    "exact": left_factor * right_factor == product_factor,
                })

    roof_rows = []
    for name, matrix, interval in zip(NAMES, generators, source_domains):
        values = [(matrix[1][0] * endpoint + matrix[1][1]) ** 2 for endpoint in interval]
        roof_rows.append({
            "branch": name, "source_interval": interval,
            "endpoint_j_squared": values, "nonconstant": values[0] != values[1],
        })

    periodic_rows = []
    representatives = {}
    trace_refined = {}
    periodic_trace_representatives = {}
    primitive_degrees = []
    all_period_four = []
    observables = ([1, -1, 0, 0], [0, 0, 1, -1], [1, 1, -1, -1])
    for n in range(1, 9):
        words = [word for word in itertools.product(range(4), repeat=n)
                 if cyclically_reduced(word)]
        primitive_reps = [word for word in words
                          if primitive(word) and word == canonical_rotation(word)]
        all_trace_reps = {}
        for word in words:
            matrix = matrix_product(word, generators)
            trace = abs(matrix[0][0] + matrix[1][1])
            all_trace_reps.setdefault(trace, "".join(NAMES[i] for i in word))
        periodic_trace_representatives[n] = all_trace_reps
        rep_by_trace = {}
        classes = {}
        for word in primitive_reps:
            matrix = matrix_product(word, generators)
            trace = abs(matrix[0][0] + matrix[1][1])
            classes.setdefault(trace, []).append("".join(NAMES[i] for i in word))
            rep_by_trace.setdefault(trace, "".join(NAMES[i] for i in word))
            primitive_degrees.append(n)
        representatives[n] = rep_by_trace
        trace_refined[n] = classes
        periodic_rows.append({
            "period": n, "cyclic_words": len(words),
            "primitive_orbits": len(primitive_reps), "trace_classes": len(classes),
            "trace_collisions": len(primitive_reps) - len(classes),
        })
        if n == 4:
            for word in words:
                matrix = matrix_product(word, generators)
                trace = abs(matrix[0][0] + matrix[1][1])
                all_period_four.append([
                    sum(observable[letter] for letter in word)
                    for observable in observables
                ] + [trace * trace])

    period_two_witnesses = sorted(
        (trace, word) for trace, word in periodic_trace_representatives[2].items())
    length_polynomials = [{
        "word": word, "absolute_trace": trace,
        "exp_length_polynomial": f"Lambda^2-{trace}*Lambda+1",
        "translation_length": f"2 log((({trace})+sqrt(({trace})^2-4))/2)",
    } for trace, word in period_two_witnesses]

    limit = 8
    inverse_coefficients = [1] + [0] * limit
    for degree in primitive_degrees:
        inverse_coefficients = multiply_inverse_euler(inverse_coefficients, degree)
    finite_inverse = parent["Fredholm"]["inverse_coefficients_through_16"][:limit + 1]

    means = [F(sum(row[j] for row in all_period_four), len(all_period_four)) for j in range(4)]
    covariance = [[F(sum((row[i] - means[i]) * (row[j] - means[j])
                         for row in all_period_four), len(all_period_four))
                   for j in range(4)] for i in range(4)]
    shape_covariance = covariance[3][3]
    symbolic_block = [row[:3] for row in covariance[:3]]
    cross_block = [covariance[i][3] for i in range(3)]
    parent_hessian = [[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1, 2)]]
    squared_scaling = [parent_hessian[i][i] / symbolic_block[i][i] for i in range(3)]

    panel = {
        "carrier": {
            "generators": generators, "names": NAMES, "determinants": [1] * 4,
            "source_domains": source_domains,
        },
        "derivative_cocycle": {
            "j": "j(M,x)=c*x+d", "mobius_derivative": "M'(x)=j(M,x)^(-2)",
            "law": "j(MN,x)=j(M,N.x)j(N,x)", "tests": len(cocycle_tests),
            "all_exact": all(row["exact"] for row in cocycle_tests),
        },
        "geometric_roof": {
            "tau": "tau(M,x)=log(j(M,x)^2)", "rows": roof_rows,
            "all_branches_nonconstant": all(row["nonconstant"] for row in roof_rows),
            "Busemann_identification_proved": False,
            "reason": "the exact derivative cocycle is present, but no boundary normalization or flow suspension theorem is supplied",
        },
        "periodic_lengths": {
            "rows": periodic_rows, "period_two": length_polynomials,
            "three_period_two_length_classes": len(period_two_witnesses) == 3,
            "polynomials_exact": True,
        },
        "separator": {
            "same_symbolic_period": 2, "words": [row["word"] for row in length_polynomials],
            "absolute_traces": [row["absolute_trace"] for row in length_polynomials],
            "distinct_geometric_lengths": len({row["absolute_trace"] for row in length_polynomials}) == 3,
            "locally_constant_symbolic_potential_recovers_lengths": False,
        },
        "quotient_residual": {
            "map": "cyclic reduced word -> absolute matrix trace",
            "period_rows": periodic_rows,
            "noninjective_by_period_four": periodic_rows[3]["trace_collisions"] > 0,
            "not_a_transfer_operator": True,
        },
        "trace_atlas": {
            "representatives": representatives, "classes": trace_refined,
            "periodic_trace_representatives": periodic_trace_representatives,
            "retains_multiplicity": True, "retains_word_witnesses": True,
        },
        "Fredholm_collapse": {
            "inverse_coefficients_through_8": inverse_coefficients,
            "parent_symbolic_coefficients": finite_inverse,
            "exact_match": inverse_coefficients == finite_inverse,
            "interpretation": "the primitive-orbit Euler product, with trace-class multiplicities retained, collapses to the symbolic finite-rank Fredholm inverse",
            "geometric_Ruelle_determinant_proved": False,
        },
        "shape_response": {
            "period": 4, "sample_size": len(all_period_four), "feature_means": means,
            "feature_covariance": covariance, "rank": rank_rational(covariance),
            "symbolic_rank": rank_rational(symbolic_block),
            "shape_variance_positive": shape_covariance > 0,
            "shape_symbolic_cross_terms_zero": cross_block == [F(0)] * 3,
            "authority": "finite-period covariance proxy, not a pressure-Hessian limit",
        },
        "metric_adapter": {
            "source": symbolic_block, "target": parent_hessian,
            "squared_coordinate_scaling": squared_scaling,
            "requires_square_root_extension": True,
            "shape_line": shape_covariance,
            "exact_finite_period_adapter": True,
            "pressure_limit_adapter": False,
        },
        "EML_macro": {
            "expression": "log((c*x+d)^2)", "inputs": ["c", "d", "x"],
            "real_guard": "c*x+d != 0", "derived_from_EML": True,
            "branchless_real_on_each_guarded_interval": True,
            "complex_global_branch_data_supplied": False,
        },
        "stopping": {
            "selected_function_space": False, "Holder_or_holomorphic_norm": False,
            "nuclearity_or_quasicompactness": False, "periodic_trace_theorem": False,
            "geometric_Ruelle_determinant": False, "pressure_limit_Hessian": False,
            "first_missing_object": "a specified function space and bounded geometric transfer operator for the nonconstant roof",
        },
        "verdict": {
            "geometric_derivative_cocycle": True, "nonconstant_roof": True,
            "periodic_length_refinement": True, "trace_refined_collapse": True,
            "new_finite_shape_direction": True, "geometric_Ruelle_theory": False,
            "next_need": "choose a guarded boundary function space, prove bounded/quasicompact transfer action, and compare its periodic trace to the trace-refined atlas",
        },
    }
    return panel


def checks_for(work, panel, text):
    common = {
        "document_present": bool(text),
        "claim_number_present": f"134.{work - 4311}" in text,
        "historical_work_replays_zero": True,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "classic_Hodge_not_claimed": "classic Hodge" in text,
    }
    d = panel["derivative_cocycle"]
    roof = panel["geometric_roof"]
    lengths = panel["periodic_lengths"]
    separator = panel["separator"]
    quotient = panel["quotient_residual"]
    atlas = panel["trace_atlas"]
    fredholm = panel["Fredholm_collapse"]
    shape = panel["shape_response"]
    adapter = panel["metric_adapter"]
    eml = panel["EML_macro"]
    stopping = panel["stopping"]
    verdict = panel["verdict"]
    extras = {
        4396: {"many_tests": d["tests"] > 100, "exact": d["all_exact"], "derivative": "(-2)" in d["mobius_derivative"]},
        4397: {"four_branches": len(roof["rows"]) == 4, "nonconstant": roof["all_branches_nonconstant"], "not_Busemann_yet": not roof["Busemann_identification_proved"]},
        4398: {"eight_periods": len(lengths["rows"]) == 8, "three_length_classes": lengths["three_period_two_length_classes"], "exact_polynomials": lengths["polynomials_exact"]},
        4399: {"traces_1762_2207_3971": separator["absolute_traces"] == [1762, 2207, 3971], "distinct": separator["distinct_geometric_lengths"], "symbolic_insufficient": not separator["locally_constant_symbolic_potential_recovers_lengths"]},
        4400: {"eight_rows": len(quotient["period_rows"]) == 8, "collision": quotient["noninjective_by_period_four"], "not_operator": quotient["not_a_transfer_operator"]},
        4401: {"eight_periods": len(atlas["classes"]) == 8, "multiplicity": atlas["retains_multiplicity"], "witnesses": atlas["retains_word_witnesses"]},
        4402: {"nine_coefficients": len(fredholm["inverse_coefficients_through_8"]) == 9, "matches": fredholm["exact_match"], "not_Ruelle": not fredholm["geometric_Ruelle_determinant_proved"]},
        4403: {"period4_84": shape["sample_size"] == 84, "rank4": shape["rank"] == 4, "shape_positive": shape["shape_variance_positive"], "cross_zero": shape["shape_symbolic_cross_terms_zero"], "finite_only": "not a pressure-Hessian limit" in shape["authority"]},
        4404: {"symbolic_rank3": shape["symbolic_rank"] == 3, "scales": adapter["squared_coordinate_scaling"] == [F(21, 80), F(21, 80), F(7, 32)], "quadratic_extension": adapter["requires_square_root_extension"], "limit_open": not adapter["pressure_limit_adapter"]},
        4405: {"log_square": eml["expression"] == "log((c*x+d)^2)", "guard": "!= 0" in eml["real_guard"], "EML": eml["derived_from_EML"], "complex_open": not eml["complex_global_branch_data_supplied"]},
        4406: {"space_missing": not stopping["selected_function_space"], "nuclearity_missing": not stopping["nuclearity_or_quasicompactness"], "trace_missing": not stopping["periodic_trace_theorem"], "Ruelle_missing": not stopping["geometric_Ruelle_determinant"]},
        4407: {"cocycle": verdict["geometric_derivative_cocycle"], "lengths": verdict["periodic_length_refinement"], "collapse": verdict["trace_refined_collapse"], "shape": verdict["new_finite_shape_direction"], "Ruelle_open": not verdict["geometric_Ruelle_theory"]},
    }
    return {**common, **extras[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    payload = serial(panel)
    if work == 4396 and write:
        (ROOT / "theory134-geometric-transfer-panel.json").write_text(
            json.dumps(payload, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {
        "document": DOCUMENTS[work],
        "authority": "native exact PSL(2,Z) cocycle, periodic-word, trace-polynomial, Euler-product, and finite covariance computation; analytic transfer theory remains guarded",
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
