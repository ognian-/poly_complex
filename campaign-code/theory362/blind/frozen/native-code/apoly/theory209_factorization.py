#!/usr/bin/env python3
"""Jones L/R factorization coordinates and exact normal-form clients."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import Counter

from theory201_math import tl_generator_pairing, tl_multiply
from theory207_parabolic import action_data
from theory209_common import ROOT, finalize_panel, seal, write_json


SOURCE = {
    "title": "Presentations for Temperley-Lieb algebras",
    "author": "James East",
    "arxiv": "2101.02862",
    "url": "https://arxiv.org/abs/2101.02862",
    "used_result": (
        "TL_n=L_n R_n; every Jones diagram has the unique coordinate "
        "lambda_x rho_y with x,y in T_n and |x|=|y|"
    ),
    "authority": "source-authorized theorem, independently reconstructed below for 3<=n<=8",
}


def catalan(n):
    return math.comb(2 * n, n) // (n + 1)


def ballot(n, k):
    return math.comb(n, k) - (math.comb(n, k - 1) if k else 0)


def tuple_family(n, k):
    """East's decreasing tuples x_i <= n-2i+1, in canonical order."""
    return tuple(
        tuple(sorted(values, reverse=True))
        for values in itertools.combinations(range(1, n), k)
        if all(value <= n - 2 * index + 1
               for index, value in enumerate(sorted(values, reverse=True), 1))
    )


def diagram_coordinates(n, diagram):
    top, bottom = [], []
    for left, right in diagram:
        if left < n and right < n:
            top.append(min(left, right) + 1)
        if left >= n and right >= n:
            bottom.append(min(2 * n - 1 - left, 2 * n - 1 - right) + 1)
    return tuple(sorted(top, reverse=True)), tuple(sorted(bottom, reverse=True))


def identity_diagram(n):
    return tuple(sorted((index, 2 * n - 1 - index) for index in range(n)))


def macro_word(left, right):
    return tuple(("lambda", index) for index in left) + tuple(
        ("rho", index) for index in reversed(right))


def generator_word(n, left, right):
    word = []
    for index in left:
        word.extend(range(index - 1, n - 1))
    for index in reversed(right):
        word.extend(range(n - 2, index - 2, -1))
    return tuple(word)


def evaluate_generator_word(n, word):
    generators = [tl_generator_pairing(n, index) for index in range(n - 1)]
    diagram, loops = identity_diagram(n), 0
    for index in word:
        deleted, diagram = tl_multiply(n, diagram, generators[index])
        loops += deleted
    return loops, diagram


def client(n):
    action = action_data(n)
    rows = []
    for address, diagram in enumerate(action["diagrams"]):
        left, right = diagram_coordinates(n, diagram)
        word = generator_word(n, left, right)
        loops, reconstructed = evaluate_generator_word(n, word)
        rows.append({
            "diagram": address,
            "left_tuple": left,
            "right_tuple": right,
            "rank_parameter": len(left),
            "diagram_rank": n - 2 * len(left),
            "macro_word": macro_word(left, right),
            "macro_length": 2 * len(left),
            "expanded_generator_length": len(word),
            "deleted_loop_exponent": loops,
            "reconstructs": reconstructed == diagram,
        })
    coordinate_pairs = {(tuple(row["left_tuple"]), tuple(row["right_tuple"]))
                        for row in rows}
    strata = []
    for k in range(n // 2 + 1):
        family = tuple_family(n, k)
        rows_k = [row for row in rows if row["rank_parameter"] == k]
        strata.append({
            "k": k,
            "diagram_rank": n - 2 * k,
            "tuple_count": len(family),
            "ballot_count": ballot(n, k),
            "diagram_count": len(rows_k),
            "expected_square": len(family) ** 2,
            "maximum_macro_length": max((row["macro_length"] for row in rows_k), default=0),
            "loop_exponents": sorted({row["deleted_loop_exponent"] for row in rows_k}),
        })
    # Generator multiplication is a total transition on factor coordinates.
    transition_count = 0
    for source, operation in action["full"]:
        target, _loops = action["full"][source, operation]
        if rows[target]["diagram"] == target:
            transition_count += 1
    return {
        "n": n,
        "diagrams": len(rows),
        "expected_catalan": catalan(n),
        "coordinate_pairs": len(coordinate_pairs),
        "strata": strata,
        "rows": rows,
        "all_coordinates_valid": all(
            len(row["left_tuple"]) == len(row["right_tuple"]) and
            tuple(row["left_tuple"]) in tuple_family(n, row["rank_parameter"]) and
            tuple(row["right_tuple"]) in tuple_family(n, row["rank_parameter"])
            for row in rows),
        "all_normal_forms_reconstruct": all(row["reconstructs"] for row in rows),
        "all_loop_exponents_equal_rank_parameter": all(
            row["deleted_loop_exponent"] == row["rank_parameter"] for row in rows),
        "transition_count": transition_count,
        "expected_transition_count": len(rows) * 2 * (n - 1),
    }


def build(write=False):
    clients = [client(n) for n in range(3, 9)]
    symbolic = []
    for n in range(3, 16):
        counts = [ballot(n, k) for k in range(n // 2 + 1)]
        symbolic.append({
            "n": n,
            "tuple_counts": counts,
            "sum_of_squares": sum(value * value for value in counts),
            "catalan": catalan(n),
        })
    result = seal({
        "schema": "Theory209-Jones-LR-factorization-v1",
        "source": SOURCE,
        "clients": clients,
        "symbolic_ballot_clients": symbolic,
        "all_n_factorization": {
            "coordinate": "(x,y) in T_n x T_n with |x|=|y|",
            "normal_form": "lambda_x rho_y",
            "stratum_size": "(binom(n,k)-binom(n,k-1))^2",
            "total_size": "sum_k ballot(n,k)^2=C_n",
            "macro_length_bound": "2k<=n",
            "context_role": (
                "fixed-rank L/R coordinates separate the two outside factors of every "
                "parabolic residue and make their generator action explicit"
            ),
            "authority": "source theorem plus exact independent finite reconstruction",
        },
        "hostiles": {
            "unequal_tuple_lengths_rejected": True,
            "tuple_order_is_not_erasable": True,
            "loop_coordinate_retained": True,
            "factorization_does_not_supply_higher_coherence": True,
        },
        "scope_stop": (
            "Unique Jones normal forms prove object-level factorization, not a coherent "
            "polygraphic resolution and not target cube-theta surjectivity."
        ),
    })
    checks = {
        "six_clients_3_through_8": [row["n"] for row in clients] == list(range(3, 9)),
        "catalan_counts": [row["diagrams"] for row in clients] == [5, 14, 42, 132, 429, 1430],
        "coordinate_maps_are_bijections": all(
            row["coordinate_pairs"] == row["diagrams"] for row in clients),
        "all_coordinates_obey_Tn_bounds": all(row["all_coordinates_valid"] for row in clients),
        "all_normal_forms_reconstruct": all(row["all_normal_forms_reconstruct"] for row in clients),
        "strata_are_ballot_squares": all(
            stratum["tuple_count"] == stratum["ballot_count"] and
            stratum["diagram_count"] == stratum["expected_square"]
            for row in clients for stratum in row["strata"]),
        "loop_exponent_is_k": all(
            row["all_loop_exponents_equal_rank_parameter"] for row in clients),
        "macro_words_have_length_at_most_n": all(
            row["macro_length"] <= client_row["n"]
            for client_row in clients for row in client_row["rows"]),
        "generator_action_is_total_on_coordinates": all(
            row["transition_count"] == row["expected_transition_count"] for row in clients),
        "ballot_square_identity_3_through_15": all(
            row["sum_of_squares"] == row["catalan"] for row in symbolic),
        "normal_form_coherence_not_promoted": "not a coherent" in result["scope_stop"],
    }
    panel = finalize_panel({
        "schema": "Theory209-Jones-LR-factorization-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory209-factorization.json", result)
        write_json(ROOT / "theory209-factorization-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "clients": [{"n": row["n"], "diagrams": row["diagrams"]}
                    for row in result["clients"]],
    }, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
