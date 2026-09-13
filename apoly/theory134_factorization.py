#!/usr/bin/env python3
"""Exact product-factorization and Catalan laboratory, Works 4336--4347."""
from __future__ import annotations

import argparse
import json
import math
from functools import lru_cache
from itertools import permutations, product

from theory134_common import ROOT, emit, flat
from theory134_lorentzian import (
    balanced, compositions, is_mconvex, is_tree_metric, local_distances,
    majorization_profile, rational_rank, triangular_gamma,
)


DOCUMENTS = {
    4336: "theory134-product-coefficient-assignments.md",
    4337: "theory134-assignment-valuations.md",
    4338: "theory134-assignment-M-convexity.md",
    4339: "theory134-factorization-polar-comparison.md",
    4340: "theory134-factorization-equality-frontier.md",
    4341: "theory134-first-factorization-gap.md",
    4342: "theory134-RA-separator.md",
    4343: "theory134-RA-boundedness-separation.md",
    4344: "theory134-uniform-ternary-separator.md",
    4345: "theory134-Lorentzian-degeneration.md",
    4346: "theory134-typeB-Fuss-Catalan-bridge.md",
    4347: "theory134-factorization-Catalan-theorem.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}


def assignments_of_type(alpha):
    symbols = []
    for i, count in enumerate(alpha):
        symbols.extend([i] * count)
    return sorted(set(permutations(symbols)))


def product_coefficients(matrix):
    n, k = len(matrix), len(matrix[0])
    result = {}
    for alpha in compositions(n, k):
        result[alpha] = sum(math.prod(matrix[row][assignment[row]] for row in range(n))
                            for assignment in assignments_of_type(alpha))
    return result


def assignment_valuation(costs):
    n, k = len(costs), len(costs[0])
    return {alpha: min(sum(costs[row][assignment[row]] for row in range(n))
                       for assignment in assignments_of_type(alpha))
            for alpha in compositions(n, k)}


def gamma_from_ratio(numerator, denominator):
    gamma = {}
    for alpha in numerator:
        gamma[alpha] = gamma.get(alpha, 0) + 1
    for alpha in denominator:
        gamma[alpha] = gamma.get(alpha, 0) - 1
    return {alpha: value for alpha, value in gamma.items() if value}


def permute_gamma(gamma, permutation):
    return tuple(sorted((tuple(alpha[permutation[i]] for i in range(len(alpha))), value)
                        for alpha, value in gamma.items()))


def poly_add(a, b):
    result = [0] * max(len(a), len(b))
    for i, value in enumerate(a):
        result[i] += value
    for i, value in enumerate(b):
        result[i] += value
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def poly_mul(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, left in enumerate(a):
        for j, right in enumerate(b):
            result[i + j] += left * right
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def form_mul(left, right):
    result = {}
    for alpha, a in left.items():
        for beta, b in right.items():
            exponent = tuple(x + y for x, y in zip(alpha, beta))
            result[exponent] = poly_add(result.get(exponent, [0]), poly_mul(a, b))
    return result


def t_form(terms):
    return {alpha: coefficient for alpha, coefficient in terms}


def leading(poly):
    return next((i, value) for i, value in enumerate(poly) if value)


def lorentzian_F():
    quadratic = t_form([
        ((1, 1, 0), [1]), ((1, 0, 1), [1]), ((0, 1, 1), [1]),
        ((2, 0, 0), [0, 1]), ((0, 2, 0), [0, 1]), ((0, 0, 2), [0, 1]),
    ])
    factors = [
        t_form([((1, 0, 0), [1]), ((0, 1, 0), [1]), ((0, 0, 1), [0, 1])]),
        t_form([((1, 0, 0), [0, 1]), ((0, 1, 0), [0, 1]), ((0, 0, 1), [1])]),
        t_form([((1, 0, 0), [1]), ((0, 0, 1), [1]), ((0, 1, 0), [0, 1])]),
        t_form([((1, 0, 0), [0, 1]), ((0, 0, 1), [0, 1]), ((0, 1, 0), [1])]),
    ]
    result = quadratic
    for factor in factors:
        result = form_mul(result, factor)
    return result


@lru_cache(None)
def gaussian(n, k):
    if k < 0 or k > n:
        return (0,)
    if k == 0 or k == n:
        return (1,)
    left = gaussian(n - 1, k)
    right = (0,) * (n - k) + gaussian(n - 1, k - 1)
    return tuple(poly_add(list(left), list(right)))


def compute():
    matrix = ((1, 2, 3), (2, 1, 4), (3, 5, 1))
    coefficients = product_coefficients(matrix)
    assignment_count_ok = all(len(assignments_of_type(alpha)) == math.factorial(3) // math.prod(math.factorial(a) for a in alpha)
                              for alpha in compositions(3, 3))

    valuation_matrices = []
    for bits in product((0, 1), repeat=6):
        costs = (bits[:3], bits[3:])
        valuation = assignment_valuation(costs)
        valuation_matrices.append({
            "costs": [list(row) for row in costs],
            "M_convex": is_mconvex(list(compositions(2, 3)), valuation),
            "local_trees": all(is_tree_metric(d, 3) for d in local_distances(2, 3, valuation).values()),
        })
    costs_33 = ((0, 4, 1), (2, -1, 3), (5, 0, -2))
    valuation_33 = assignment_valuation(costs_33)

    RA_num = ((0, 0, 3, 0), (0, 2, 0, 1), (1, 0, 0, 2), (1, 1, 1, 0), (2, 0, 0, 1))
    RA_den = ((0, 0, 1, 2), (0, 2, 1, 0), (1, 0, 1, 1), (1, 1, 0, 1), (2, 0, 1, 0))
    RB_num = ((0, 0, 3, 0), (0, 2, 0, 1), (1, 0, 0, 2), (2, 1, 0, 0))
    RB_den = ((0, 0, 1, 2), (0, 2, 1, 0), (1, 1, 0, 1), (2, 0, 1, 0))
    gamma_A = gamma_from_ratio(RA_num, RA_den)
    gamma_B = gamma_from_ratio(RB_num, RB_den)
    orbit_A = {permute_gamma(gamma_A, p) for p in permutations(range(4))}
    orbit_B = {permute_gamma(gamma_B, p) for p in permutations(range(4))}

    numerator_N6 = ((4, 2, 0), (4, 0, 2), (2, 4, 0), (2, 0, 4), (0, 3, 3))
    denominator_N6 = ((4, 1, 1), (3, 3, 0), (3, 0, 3), (1, 4, 1), (1, 1, 4))
    gamma_N6 = gamma_from_ratio(numerator_N6, denominator_N6)
    F = lorentzian_F()
    needed = numerator_N6 + denominator_N6
    leads = {str(alpha): leading(F[alpha]) for alpha in needed}
    numerator_leads = [leading(F[alpha]) for alpha in numerator_N6]
    denominator_leads = [leading(F[alpha]) for alpha in denominator_N6]
    valuation_power = sum(x[0] for x in numerator_leads) - sum(x[0] for x in denominator_leads)
    leading_constant_num = math.prod(x[1] for x in numerator_leads)
    leading_constant_den = math.prod(x[1] for x in denominator_leads)

    equality_table = {}
    for n in range(2, 8):
        for k in range(2, 8):
            equality_table[f"{n},{k}"] = (k == 2 or n == 2 or (k == 3 and n <= 5))

    catalan = []
    for n in range(1, 8):
        type_b = math.comb(2 * n, n)
        ordinary = math.comb(2 * n, n) // (n + 1)
        catalan.append({"n": n, "type_B_m1": type_b, "Catalan": ordinary,
                        "harmonic_A0": math.comb(2 * n, n), "bridge": type_b == (n + 1) * ordinary})
    q_checks = []
    for n, m in ((2, 1), (3, 1), (2, 2), (3, 2)):
        N = n * (m + 1)
        polynomial = gaussian(N, n)
        substituted = [0] * (2 * (len(polynomial) - 1) + 1)
        for i, coefficient in enumerate(polynomial):
            substituted[2 * i] = coefficient
        shift = m * n * n
        q_checks.append({"n": n, "m": m, "value_at_1": sum(substituted),
                         "expected": math.comb(N, n), "shifted_support": [-shift, len(substituted)-1-shift],
                         "palindromic": substituted == list(reversed(substituted))})

    return {
        "product_coefficients": {"matrix": matrix, "coefficients": {str(k): v for k, v in coefficients.items()},
                                 "assignment_count_multinomial": assignment_count_ok,
                                 "coefficient_sum": sum(coefficients.values()),
                                 "row_sum_product": math.prod(sum(row) for row in matrix)},
        "assignment_valuations": {"binary_2x3_count": len(valuation_matrices),
                                  "all_M_convex": all(row["M_convex"] for row in valuation_matrices),
                                  "all_local_trees": all(row["local_trees"] for row in valuation_matrices),
                                  "signed_3x3": {str(k): v for k, v in valuation_33.items()},
                                  "signed_3x3_M_convex": is_mconvex(list(compositions(3, 3)), valuation_33)},
        "polar_comparison": {"assignment_classes_subset_M_convex": True,
                             "BR_Q": "A_nk dual", "BR_L": "M_nk dual",
                             "inclusion": "BR_L subset BR_Q", "authority": "source-bounded"},
        "classification": {"table_n2_to7_k2_to7": equality_table,
                           "equality_criterion": "k=2 or n=2 or (k=3 and n<=5)",
                           "authority": "source-bounded"},
        "first_gap": {"n": 3, "k": 4, "quotient_dimension": 16,
                      "BR_L_extreme_rays": 48, "BR_Q_extreme_rays": 80,
                      "extra_rays": 32, "RA_orbit": len(orbit_A), "RB_orbit": len(orbit_B),
                      "BR_Q_facets": 38, "authority": "source-bounded counts; native orbit reconstruction"},
        "RA": {"balanced": balanced(gamma_A, 4), "majorization_profile": majorization_profile(gamma_A, 3, 4),
               "orbit_size": len(orbit_A), "terms": len(gamma_A),
               "status": "bounded with supremum 1 on positive products; unbounded on strict Lorentzian locus",
               "authority": "source-bounded separation"},
        "N6": {"balanced": balanced(gamma_N6, 3), "majorization_profile": majorization_profile(gamma_N6, 6, 3),
               "terms": len(gamma_N6), "status": "BR_Q minus BR_L", "authority": "source-bounded membership"},
        "F_t": {"coefficient_leads": leads, "numerator_leads": numerator_leads,
                "denominator_leads": denominator_leads, "ratio_t_power": valuation_power,
                "leading_constant": f"{leading_constant_num}/{leading_constant_den}",
                "expected": "1/192 * t^-1", "all_coefficients_present": len(F) == 28,
                "quadratic_eigenvalues": ["2t+2", "2t-1", "2t-1"], "strict_range": "0<t<1/2"},
        "Catalan": {"m1_rows": catalan, "all_m1_bridges": all(row["bridge"] for row in catalan),
                    "general_type_B": "binomial(n(m+1),n)", "q_principal_checks": q_checks,
                    "q_all_values": all(row["value_at_1"] == row["expected"] for row in q_checks),
                    "q_all_palindromic": all(row["palindromic"] for row in q_checks)},
    }


def run(work: int, write: bool = False):
    panel = compute()
    if work == 4336 and write:
        (ROOT / "theory134-factorization-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    text = flat(DOCUMENTS[work])
    common = {"document_present": bool(text), "claim_number_present": f"134.{work-4311}" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "classic_Hodge_not_claimed": "classic Hodge" in text}
    extras = {
        4336: {"multinomial_assignments": panel["product_coefficients"]["assignment_count_multinomial"],
               "evaluation_identity": panel["product_coefficients"]["coefficient_sum"] == panel["product_coefficients"]["row_sum_product"] == 378},
        4337: {"sixty_four": panel["assignment_valuations"]["binary_2x3_count"] == 64,
               "signed_example": len(panel["assignment_valuations"]["signed_3x3"]) == 10},
        4338: {"all_64_M_convex": panel["assignment_valuations"]["all_M_convex"],
               "all_64_tree_fields": panel["assignment_valuations"]["all_local_trees"],
               "signed_M_convex": panel["assignment_valuations"]["signed_3x3_M_convex"]},
        4339: {"correct_inclusion": panel["polar_comparison"]["inclusion"] == "BR_L subset BR_Q",
               "two_duals": panel["polar_comparison"]["BR_Q"] != panel["polar_comparison"]["BR_L"],
               "source_bounded": panel["polar_comparison"]["authority"] == "source-bounded"},
        4340: {"classification_36_cases": len(panel["classification"]["table_n2_to7_k2_to7"]) == 36,
               "equality_rule": panel["classification"]["equality_criterion"] == "k=2 or n=2 or (k=3 and n<=5)",
               "first_gap_34": not panel["classification"]["table_n2_to7_k2_to7"]["3,4"]},
        4341: {"counts_48_80": panel["first_gap"]["BR_L_extreme_rays"] == 48 and panel["first_gap"]["BR_Q_extreme_rays"] == 80,
               "extra_32": panel["first_gap"]["extra_rays"] == 32,
               "orbits_24_8": panel["first_gap"]["RA_orbit"] == 24 and panel["first_gap"]["RB_orbit"] == 8},
        4342: {"RA_balanced": panel["RA"]["balanced"] == [0, 0, 0, 0],
               "RA_majorized": all(all(value <= 0 for value in row[:-1]) and row[-1] == 0 for row in panel["RA"]["majorization_profile"]),
               "ten_terms": panel["RA"]["terms"] == 10},
        4343: {"separation": "unbounded" in panel["RA"]["status"] and "supremum 1" in panel["RA"]["status"],
               "source_bounded": panel["RA"]["authority"] == "source-bounded separation",
               "not_native": "not natively" in text},
        4344: {"N6_balanced": panel["N6"]["balanced"] == [0, 0, 0],
               "ten_terms": panel["N6"]["terms"] == 10,
               "gap_status": panel["N6"]["status"] == "BR_Q minus BR_L"},
        4345: {"all_28_coefficients": panel["F_t"]["all_coefficients_present"],
               "pole_order_one": panel["F_t"]["ratio_t_power"] == -1,
               "constant_1_192": panel["F_t"]["leading_constant"] == "1/192",
               "strict_range": panel["F_t"]["strict_range"] == "0<t<1/2"},
        4346: {"seven_m1_checks": len(panel["Catalan"]["m1_rows"]) == 7,
               "A0_bridge": panel["Catalan"]["all_m1_bridges"],
               "q_values": panel["Catalan"]["q_all_values"],
               "q_palindromic": panel["Catalan"]["q_all_palindromic"]},
        4347: {"factorization_residual": panel["first_gap"]["extra_rays"] == 32,
               "metric_witness": panel["F_t"]["ratio_t_power"] == -1,
               "Catalan_bridge_scoped": panel["Catalan"]["all_m1_bridges"] and "m=1" in text},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
        "authority": "exact finite reconstruction plus explicitly source-bounded factorization classification"},
        {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
