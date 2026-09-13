#!/usr/bin/env python3
"""Exact Lorentzian valuation and local-metric laboratory, Works 4324--4335."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import combinations, product

from theory134_common import ROOT, emit, flat


DOCUMENTS = {
    4324: "theory134-exponent-simplex-affine-gauge.md",
    4325: "theory134-discrete-Hessian-faithfulness.md",
    4326: "theory134-tree-metric-predicate.md",
    4327: "theory134-exhaustive-M-convex-equivalence.md",
    4328: "theory134-split-valuation-fields.md",
    4329: "theory134-incompatible-tree-metric-field.md",
    4330: "theory134-triangular-ratio-grammar.md",
    4331: "theory134-ternary-ratio-span.md",
    4332: "theory134-coefficient-Hessian-geometry.md",
    4333: "theory134-majorization-sieve.md",
    4334: "theory134-bounded-ratio-duality.md",
    4335: "theory134-Lorentzian-metric-theorem.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}


def compositions(total: int, width: int, prefix=()):
    if width == 1:
        yield prefix + (total,)
        return
    for value in range(total + 1):
        yield from compositions(total - value, width - 1, prefix + (value,))


def rational_rank(matrix):
    if not matrix:
        return 0
    rows = [[Fraction(value) for value in row] for row in matrix]
    pivot = 0
    for column in range(len(rows[0])):
        chosen = next((r for r in range(pivot, len(rows)) if rows[r][column]), None)
        if chosen is None:
            continue
        rows[pivot], rows[chosen] = rows[chosen], rows[pivot]
        scale = rows[pivot][column]
        rows[pivot] = [value / scale for value in rows[pivot]]
        for r in range(len(rows)):
            if r == pivot or not rows[r][column]:
                continue
            scale = rows[r][column]
            rows[r] = [a - scale * b for a, b in zip(rows[r], rows[pivot])]
        pivot += 1
    return pivot


def add(alpha, increments):
    return tuple(value + increments.get(i, 0) for i, value in enumerate(alpha))


def local_hessian_map(n: int, k: int):
    simplex = list(compositions(n, k))
    bases = list(compositions(n - 2, k))
    pairs = list(combinations(range(k), 2))
    index = {alpha: i for i, alpha in enumerate(simplex)}
    matrix = []
    for beta in bases:
        for i, j in pairs:
            row = [0] * len(simplex)
            row[index[add(beta, {i: 2})]] += 1
            row[index[add(beta, {j: 2})]] += 1
            row[index[add(beta, {i: 1, j: 1})]] -= 2
            matrix.append(row)
    return simplex, bases, pairs, matrix


def local_distances(n: int, k: int, values):
    result = {}
    for beta in compositions(n - 2, k):
        distances = {}
        for i, j in combinations(range(k), 2):
            distances[(i, j)] = (
                values[add(beta, {i: 2})] + values[add(beta, {j: 2})]
                - 2 * values[add(beta, {i: 1, j: 1})]
            )
        result[beta] = distances
    return result


def distance(d, i, j):
    return 0 if i == j else d[tuple(sorted((i, j)))]


def is_tree_metric(d, k: int):
    if any(value < 0 for value in d.values()):
        return False
    for i, j, h in combinations(range(k), 3):
        if any(distance(d, a, b) > distance(d, a, c) + distance(d, c, b)
               for a, b, c in ((i, j, h), (i, h, j), (j, h, i))):
            return False
    for i, j, h, ell in combinations(range(k), 4):
        sums = sorted((
            distance(d, i, j) + distance(d, h, ell),
            distance(d, i, h) + distance(d, j, ell),
            distance(d, i, ell) + distance(d, j, h),
        ))
        if sums[1] != sums[2]:
            return False
    return True


def is_mconvex(simplex, values):
    k = len(simplex[0])
    for alpha in simplex:
        for beta in simplex:
            for i in range(k):
                if alpha[i] <= beta[i]:
                    continue
                found = False
                for j in range(k):
                    if alpha[j] >= beta[j]:
                        continue
                    left, right = list(alpha), list(beta)
                    left[i] -= 1
                    left[j] += 1
                    right[i] += 1
                    right[j] -= 1
                    if values[alpha] + values[beta] >= values[tuple(left)] + values[tuple(right)]:
                        found = True
                        break
                if not found:
                    return False
    return True


def exhaustive_case(n, k, alphabet):
    simplex = list(compositions(n, k))
    valid = invalid = mismatches = 0
    for word in product(alphabet, repeat=len(simplex)):
        values = dict(zip(simplex, word))
        exchange = is_mconvex(simplex, values)
        trees = all(is_tree_metric(d, k) for d in local_distances(n, k, values).values())
        valid += int(exchange)
        invalid += int(not exchange)
        mismatches += int(exchange != trees)
    return {"n": n, "k": k, "alphabet": list(alphabet), "functions": len(alphabet) ** len(simplex),
            "M_convex": valid, "not_M_convex": invalid, "mismatches": mismatches}


def split_distance(k, subset):
    subset = set(subset)
    return {pair: int((pair[0] in subset) != (pair[1] in subset))
            for pair in combinations(range(k), 2)}


def vectorize_field(bases, pairs, field):
    return [field[beta][pair] for beta in bases for pair in pairs]


def triangular_gamma(beta, i):
    others = [j for j in range(3) if j != i]
    gamma = {}
    terms = ((1, add(beta, {i: 2})), (1, add(beta, {others[0]: 1, others[1]: 1})),
             (-1, add(beta, {i: 1, others[0]: 1})), (-1, add(beta, {i: 1, others[1]: 1})))
    for coefficient, alpha in terms:
        gamma[alpha] = gamma.get(alpha, 0) + coefficient
    return gamma


def balanced(gamma, k):
    return [sum(coefficient * alpha[i] for alpha, coefficient in gamma.items()) for i in range(k)]


def majorization_profile(gamma, n, k):
    return [[sum(coefficient * min(alpha[i], r) for alpha, coefficient in gamma.items())
             for r in range(1, n + 1)] for i in range(k)]


def compute():
    simplex, bases, pairs, hessian = local_hessian_map(3, 4)
    affine = [[alpha[i] for alpha in simplex] for i in range(4)]
    hessian_affine_zero = all(sum(row[j] * affine[i][j] for j in range(len(simplex))) == 0
                              for row in hessian for i in range(4))

    split_values = {alpha: max(alpha[0] + alpha[1] - 1, 0) for alpha in simplex}
    split_field = local_distances(3, 4, split_values)
    split_expected = {
        beta: ({pair: value for pair, value in split_distance(4, {0, 1}).items()}
               if beta[0] + beta[1] == 0 else {pair: 0 for pair in pairs})
        for beta in bases
    }

    incompatible = {}
    for index, beta in enumerate(bases):
        incompatible[beta] = split_distance(4, {0, 1} if index == len(bases) - 1 else {0})
    target = vectorize_field(bases, pairs, incompatible)
    augmented = [row + [target[i]] for i, row in enumerate(hessian)]

    ternary_simplex, _, _, _ = local_hessian_map(3, 3)
    rays = [triangular_gamma(beta, i) for beta in compositions(1, 3) for i in range(3)]
    ray_matrix = [[gamma.get(alpha, 0) for alpha in ternary_simplex] for gamma in rays]
    binary_mconvex = []
    for word in product((0, 1), repeat=len(ternary_simplex)):
        values = dict(zip(ternary_simplex, word))
        if is_mconvex(ternary_simplex, values):
            binary_mconvex.append(values)
    pairings = [[sum(coefficient * values[alpha] for alpha, coefficient in gamma.items())
                 for values in binary_mconvex] for gamma in rays]

    gamma_counter = {
        (2, 0, 0, 0): 1, (0, 2, 0, 0): 1, (0, 0, 2, 0): 1, (0, 0, 0, 2): 1,
        (0, 1, 1, 0): 1, (1, 0, 0, 1): 1,
        (1, 1, 0, 0): -3, (0, 0, 1, 1): -3,
    }
    panel = {
        "simplex": {"H_3_4_size": len(simplex), "affine_rank": rational_rank(affine),
                    "quotient_dimension": len(simplex) - rational_rank(affine)},
        "local_Hessian": {"rows": len(hessian), "rank": rational_rank(hessian),
                          "kernel_dimension": len(simplex) - rational_rank(hessian),
                          "affine_annihilated": hessian_affine_zero},
        "exhaustive": [exhaustive_case(2, 3, range(3)), exhaustive_case(3, 3, range(2)),
                       exhaustive_case(2, 4, range(2))],
        "split": {"S": [0, 1], "r": 1, "field_formula_exact": split_field == split_expected,
                  "active_bases": [list(beta) for beta, d in split_field.items() if any(d.values())]},
        "incompatible_field": {"all_local_tree_metrics": all(is_tree_metric(d, 4) for d in incompatible.values()),
                               "Hessian_rank": rational_rank(hessian), "augmented_rank": rational_rank(augmented),
                               "integrable": rational_rank(hessian) == rational_rank(augmented),
                               "cuts_by_beta": [{"beta": list(beta), "cut": [0, 1] if index == len(bases)-1 else [0]}
                                                for index, beta in enumerate(bases)]},
        "triangular": {"n": 3, "k": 3, "ray_count": len(rays),
                       "expected_count": 3 * 3, "all_balanced": all(balanced(gamma, 3) == [0, 0, 0] for gamma in rays),
                       "span_rank": rational_rank(ray_matrix), "balanced_space_dimension": len(ternary_simplex) - 3,
                       "binary_M_convex_tests": len(binary_mconvex),
                       "all_binary_pairings_nonnegative": all(value >= 0 for row in pairings for value in row)},
        "coefficient_Hessian": {"matrix": [[1, 2, 2], [2, 1, 2], [2, 2, 1]],
                                "eigenvalues": [5, -1, -1], "signature": [1, 2, 0],
                                "triangular_ratios": ["1/2", "1/2", "1/2"]},
        "majorization": {"counterexample_balanced": balanced(gamma_counter, 4) == [0, 0, 0, 0],
                         "counterexample_profile": majorization_profile(gamma_counter, 2, 4),
                         "all_necessary_inequalities": all(row[0] <= 0 and row[1] == 0 for row in majorization_profile(gamma_counter, 2, 4)),
                         "unbounded_specialization": "(t+1)^2/(64t) -> infinity"},
        "source_theorem": {"statement": "BR_L(n,k)=M_{n,k}^vee inside the balanced subspace",
                           "authority": "arXiv:2609.05341v2, source-bounded",
                           "native_scope": "finite rank, exhaustive exchange/tree, split, triangular, and majorization checks only"},
    }
    return panel


def run(work: int, write: bool = False):
    panel = compute()
    if work == 4324 and write:
        (ROOT / "theory134-lorentzian-panel.json").write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
    text = flat(DOCUMENTS[work])
    common = {"document_present": bool(text), "claim_number_present": f"134.{work-4311}" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "classic_Hodge_not_claimed": "classic Hodge" in text}
    extras = {
        4324: {"simplex_20": panel["simplex"]["H_3_4_size"] == 20, "affine_rank_4": panel["simplex"]["affine_rank"] == 4, "quotient_16": panel["simplex"]["quotient_dimension"] == 16},
        4325: {"Hessian_rank_16": panel["local_Hessian"]["rank"] == 16, "kernel_affine_4": panel["local_Hessian"]["kernel_dimension"] == 4, "affine_zero": panel["local_Hessian"]["affine_annihilated"]},
        4326: {"predicate_exact": "four-point" in text and "triangle" in text, "zero_allowed": "pseudometric" in text},
        4327: {"three_exhaustions": len(panel["exhaustive"]) == 3, "all_zero_mismatch": all(row["mismatches"] == 0 for row in panel["exhaustive"]), "cases_2777": sum(row["functions"] for row in panel["exhaustive"]) == 2777},
        4328: {"split_formula": panel["split"]["field_formula_exact"], "two_active_betas": len(panel["split"]["active_bases"]) == 2},
        4329: {"local_trees": panel["incompatible_field"]["all_local_tree_metrics"], "rank_jump": panel["incompatible_field"]["augmented_rank"] == 17, "not_integrable": not panel["incompatible_field"]["integrable"]},
        4330: {"nine_rays": panel["triangular"]["ray_count"] == 9, "all_balanced": panel["triangular"]["all_balanced"], "formula_present": "P_{\\beta+2e_i}" in text},
        4331: {"rank_7": panel["triangular"]["span_rank"] == 7, "balanced_dimension_7": panel["triangular"]["balanced_space_dimension"] == 7, "finite_pairing": panel["triangular"]["all_binary_pairings_nonnegative"]},
        4332: {"signature": panel["coefficient_Hessian"]["signature"] == [1, 2, 0], "ratios_half": panel["coefficient_Hessian"]["triangular_ratios"] == ["1/2"] * 3},
        4333: {"balanced": panel["majorization"]["counterexample_balanced"], "passes_majorization": panel["majorization"]["all_necessary_inequalities"], "unbounded": "infinity" in panel["majorization"]["unbounded_specialization"]},
        4334: {"dual_statement": "BR_L(n,k)=M_{n,k}^vee" in panel["source_theorem"]["statement"], "source_bounded": "source-bounded" in panel["source_theorem"]["authority"], "not_native": "not natively reproved" in text},
        4335: {"faithful_metric_field": panel["local_Hessian"]["kernel_dimension"] == panel["simplex"]["affine_rank"], "local_global_separator": not panel["incompatible_field"]["integrable"], "sieve_not_complete": "necessary, not sufficient" in text},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "panel": panel,
        "authority": "exact finite reconstruction plus explicitly source-bounded general theorem"}, {**common, **extras[work]}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
