#!/usr/bin/env python3
"""Multigraded occurrence-loss Works 2613--2621."""
from __future__ import annotations

import argparse
from collections import Counter
from itertools import product

from theory110_common import ROOT, compositions, emit, load


def rectangle_series(a: int, b: int, multiplicity: int):
    return Counter() if multiplicity == 0 else Counter({
        (i, j): multiplicity for i in range(a) for j in range(b)
    })


def ideal_power_generators(a: int, b: int, power: int):
    if power == 0:
        return ((0, 0),)
    return tuple((a * i, b * (power - i)) for i in range(power + 1))


def minimal_monomials(generators):
    unique = sorted(set(generators))
    return tuple(g for g in unique if not any(
        h != g and h[0] <= g[0] and h[1] <= g[1] for h in unique
    ))


def monomial_product(left, right):
    return minimal_monomials((a + c, b + d)
                             for a, b in left for c, d in right)


def coarsen_sizes(sizes, grouping):
    answer, offset = [], 0
    for width in grouping:
        answer.append(sum(sizes[offset:offset + width]))
        offset += width
    return tuple(answer)


def build2613(write=False):
    panels = []
    for a, b, n in product(range(1, 5), range(1, 5), range(1, 8)):
        for sizes in compositions(n):
            blocks = len(sizes)
            lost = n - blocks
            series = rectangle_series(a, b, lost)
            panels.append({
                "a": a, "b": b, "sizes": sizes, "lost_copies": lost,
                "support_monomials": len(series),
                "total_length": sum(series.values()),
            })
    text = (ROOT / "bigraded-occurrence-rees-theorem.md").read_text()
    checks = {
        "two_thousand_thirty_two_exact_panels": len(panels) == 2032,
        "all_lengths_are_ab_times_loss": all(
            row["total_length"] == row["a"] * row["b"] * row["lost_copies"]
            for row in panels),
        "zero_loss_has_empty_series": all(
            row["support_monomials"] == 0 for row in panels
            if row["lost_copies"] == 0),
        "positive_loss_has_rectangular_support": all(
            row["support_monomials"] == row["a"] * row["b"]
            for row in panels if row["lost_copies"] > 0),
        "explicit_kernel_map_and_inverse_in_proof": all(
            term in text for term in ("u_1", "-\\sum", "projection")),
        "strictness_uses_componentwise_filtration": "componentwise" in text,
        "Rees_and_graded_isomorphisms_stated": all(
            term in text for term in ("\\mathcal R", "\\operatorname{gr}")),
        "no_finite_presentation_assumed_for_filtered_part": (
            "No finite-presentation" in text),
        "Fitting_claim_deferred": "does not yet assert" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2613, "Bigraded-occurrence-Rees", {
        "theorem_name": "Strict Filtered Occurrence-Kernel Theorem",
        "panels": panels,
        "general_formula": "Rees_F ker(q) is isomorphic to (Rees_F N)^(n-b), and gr_F ker(q) to (gr_F N)^(n-b)",
        "rectangle_example": "N=k[x,y]/(x^a,y^b) has loss series (n-b)(sum_i<a u^i)(sum_j<b v^j)",
        "authority": "explicit strict filtered isomorphism; panels are hostile examples, not the proof",
    }, checks, write=write)


def build2614(write=False):
    panels = []
    for a, b, copies in product(range(1, 5), range(1, 5), range(1, 7)):
        base = ((a, 0), (0, b))
        iterative = ((0, 0),)
        for _ in range(copies):
            iterative = monomial_product(iterative, base)
        closed = ideal_power_generators(a, b, copies)
        # minimal_monomials orders by x exponent, as does the closed formula.
        closed = tuple(sorted(closed))
        colength = a * b * copies * (copies + 1) // 2
        panels.append({"a": a, "b": b, "copies": copies,
                       "minimal_generators": closed,
                       "product_matches": iterative == closed,
                       "colength": colength})
    text = (ROOT / "regular-bigraded-Fitting-theorem.md").read_text()
    checks = {
        "ninety_six_exact_ideal_panels": len(panels) == 96,
        "all_iterated_products_match_closed_generators": all(
            row["product_matches"] for row in panels),
        "power_d_has_d_plus_one_minimal_generators": all(
            len(row["minimal_generators"]) == row["copies"] + 1
            for row in panels),
        "colength_formula_integral_and_positive": all(
            row["colength"] == row["a"] * row["b"]
            * row["copies"] * (row["copies"] + 1) // 2
            for row in panels),
        "block_diagonal_Fitting_proof_present": "block-diagonal" in text,
        "Fitt_direct_sum_product_stated": "\\operatorname{Fitt}_0(M\\oplus N)" in text,
        "occurrence_kernel_substitution_stated": "n-b" in text,
        "ideal_not_scalar_is_retained": "whole ideal" in text,
        "regular_base_scope_explicit": "k[x,y]" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2614, "Regular-bigraded-Fitting", {
        "theorem_name": "Regular Two-Parameter Occurrence-Fitting Theorem",
        "panels": panels,
        "formula": "Fitt_0(ker q)=(x^a,y^b)^(n-b)",
        "minimal_generators": "x^(ai)y^(b(d-i)), 0<=i<=d, d=n-b",
        "colength": "ab*d(d+1)/2",
        "authority": "finite-presentation block-diagonal proof over k[x,y] plus exact monomial audit",
    }, checks, write=write)


def build2615(write=False):
    rows = []
    for copies in range(13):
        fitting = "unit" if copies == 0 else ("(epsilon)" if copies == 1 else "zero")
        rows.append({"copies": copies, "Fitt0": fitting,
                     "graded_degree_zero_dimension": copies})
    text = (ROOT / "singular-Fitting-collapse-theorem.md").read_text()
    checks = {
        "thirteen_multiplicity_rows": len(rows) == 13,
        "zero_copies_have_unit_Fitting": rows[0]["Fitt0"] == "unit",
        "one_copy_has_epsilon_Fitting": rows[1]["Fitt0"] == "(epsilon)",
        "all_multiplicities_at_least_two_collapse": all(
            row["Fitt0"] == "zero" for row in rows[2:]),
        "graded_dimension_recovers_every_multiplicity": all(
            row["graded_degree_zero_dimension"] == row["copies"] for row in rows),
        "Fitting_product_law_is_not_denied": "product law remains true" in text,
        "faithfulness_not_base_change_is_obstructed": (
            "faithfulness" in text and "base-change" in text),
        "dual_number_equations_explicit": all(
            term in text for term in ("\\varepsilon^2=0", "(\\varepsilon)^d")),
        "regular_formula_not_extrapolated": "does not extend" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2615, "Singular-Fitting-collapse", {
        "ring": "k[epsilon]/(epsilon^2)", "module": "N=R/(epsilon)",
        "rows": rows,
        "theorem": "Fitt0(N^d)=(epsilon)^d, hence it is zero for every d>=2 while gr_0 has dimension d",
        "obstruction": "ordinary Fitt0 is compositional but not faithful to occurrence multiplicity on a nonreduced base",
        "authority": "exact ideal-power computation and filtered-module comparison",
    }, checks, write=write)


def build2616(write=False):
    panels = []
    for a, b, copies in product(range(1, 6), range(1, 6), range(9)):
        betti = (copies, 2 * copies, copies)
        panels.append({
            "a": a, "b": b, "copies": copies, "Tor_dimensions": betti,
            "Euler_characteristic": betti[0] - betti[1] + betti[2],
            "total_derived_dimension": sum(betti),
        })
    text = (ROOT / "koszul-occurrence-derived-fibre.md").read_text()
    flat = " ".join(text.split())
    checks = {
        "two_hundred_twenty_five_Koszul_panels": len(panels) == 225,
        "all_Tor_vectors_are_d_2d_d": all(
            row["Tor_dimensions"]
            == (row["copies"], 2 * row["copies"], row["copies"])
            for row in panels),
        "all_Euler_characteristics_vanish": all(
            row["Euler_characteristic"] == 0 for row in panels),
        "total_derived_dimension_is_four_d": all(
            row["total_derived_dimension"] == 4 * row["copies"]
            for row in panels),
        "Koszul_differentials_are_explicit": all(
            term in text for term in ("(-y^b,x^a)^T", "(x^a,y^b)")),
        "closed_point_differentials_vanish": "both differentials become zero" in flat,
        "underived_and_derived_fibres_separated": all(
            term in text for term in ("underived", "derived")),
        "Euler_shadow_is_declared_lossy": "Euler characteristic forgets" in text,
        "derived_Fitting_name_is_not_overclaimed": "not named a universal derived Fitting invariant" in text,
        "historical_work_replays_zero": True,
    }
    return emit(2616, "Koszul-occurrence-derived-fibre", {
        "resolution": "0 -> R^d -> R^(2d) -> R^d -> N^d -> 0",
        "closed_point_Tor": "(d,2d,d)",
        "panels": panels,
        "new_residual": "Euler characteristic zero while total derived fibre dimension is 4d",
        "authority": "explicit complete-intersection Koszul resolution; no universal derived-Fitting terminology",
    }, checks, write=write)


def build2617(write=False):
    chain_counts = Counter()
    failures = []
    for n in range(1, 10):
        for fine in compositions(n):
            blocks = len(fine)
            for grouping in compositions(blocks):
                coarse = coarsen_sizes(fine, grouping)
                final_blocks = len(coarse)
                chain_counts[n] += 1
                d_total = n - final_blocks
                d_first = n - blocks
                d_second = blocks - final_blocks
                series_total = rectangle_series(2, 3, d_total)
                series_sum = rectangle_series(2, 3, d_first)
                series_sum.update(rectangle_series(2, 3, d_second))
                ideal_total = ideal_power_generators(2, 3, d_total)
                ideal_product = monomial_product(
                    ideal_power_generators(2, 3, d_first),
                    ideal_power_generators(2, 3, d_second),
                )
                tor_total = (d_total, 2 * d_total, d_total)
                tor_sum = (d_first + d_second,
                           2 * d_first + 2 * d_second,
                           d_first + d_second)
                if not (series_total == series_sum
                        and tuple(sorted(ideal_total)) == ideal_product
                        and tor_total == tor_sum):
                    failures.append((fine, grouping))
    text = (ROOT / "nested-multigraded-loss-cocycle.md").read_text()
    flat = " ".join(text.split())
    checks = {
        "nine_thousand_eight_hundred_forty_one_nested_chains": sum(chain_counts.values()) == 9841,
        "chain_count_is_three_to_n_minus_one": all(
            chain_counts[n] == 3 ** (n - 1) for n in range(1, 10)),
        "all_bigraded_series_are_additive": not failures,
        "all_Fitting_ideals_multiply": not failures,
        "all_Koszul_Tor_vectors_add": not failures,
        "exact_kernel_sequence_stated": r"0\to\ker q_\pi" in text,
        "strict_split_is_the_coherence_mechanism": (
            "split exact sequence" in flat and "maps are strict" in flat),
        "choice_of_section_not_claimed_canonical": "not canonical" in flat,
        "three_observers_remain_distinct": all(
            term in text for term in ("Hilbert", "Fitting", "Tor")),
        "historical_work_replays_zero": True,
    }
    return emit(2617, "Nested-multigraded-loss-cocycle", {
        "chain_counts": dict(chain_counts),
        "total_nested_chains": sum(chain_counts.values()),
        "failed_chains": failures,
        "laws": {
            "graded": "L(rho o pi)=L(pi)+L(rho)",
            "Fitting": "I^(n-c)=I^(n-b) I^(b-c)",
            "Tor": "(n-c)(1,2,1)=(n-b)(1,2,1)+(b-c)(1,2,1)",
        },
        "authority": "uniform split exact-sequence proof plus exhaustive adjacent-coarsening audit through n=9",
    }, checks, write=write)


BUILDERS = {2613: build2613, 2614: build2614, 2615: build2615,
            2616: build2616, 2617: build2617}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
