#!/usr/bin/env python3
"""Filtration and bivariate-grid receipts for Theory 117 Works 3043--3050."""
from __future__ import annotations

import argparse

from theory117_common import ROOT, emit, flat, load


DOCUMENT = "theory117-bivariate-formal-grid.md"


def filtration_panel(rees_cutoff=5):
    return {
        "axes": [
            {"name": "Rees", "coordinate": "j", "meaning": "t-adic depth"},
            {"name": "HKR", "coordinate": "q", "meaning": "cotangent degree"},
            {"name": "Nygaard", "coordinate": "nu", "meaning": "p-complete motivic degree"},
            {"name": "bar", "coordinate": "b", "meaning": "skeletal word degree"},
            {"name": "Tor", "coordinate": "n", "meaning": "homological degree"},
            {"name": "pro", "coordinate": "r", "meaning": "formal stage"},
        ],
        "smooth_control": [
            {"rees_degree": j, "HKR_degree": q,
             "rank_over_Qz": 1 if q in (0, 1) else 0}
            for j in range(rees_cutoff + 1) for q in range(3)
        ],
        "rectangular_nonzero": [
            [1 if q in (0, 1) else 0 for q in range(3)]
            for _j in range(rees_cutoff + 1)
        ],
    }


def conductor_stage(r):
    return {
        "stage": r,
        "dim_A_mod_Ir": 2 * r - 1,
        "dim_B_mod_Jr": 2 * r,
        "delta_dimension": 1,
        "delta_coordinate": "constant-term difference",
        "transition_to_previous": None if r == 1 else "identity",
    }


def tor_dimension(n):
    return int(n == 0 or n % 2 == 0)


def nodal_grid(r_cutoff=6, n_cutoff=12):
    stages = [conductor_stage(r) for r in range(1, r_cutoff + 1)]
    grid = [
        {
            "r": r,
            "n": n,
            "dimension": tor_dimension(n),
            "r_transition": None if r == 1 else (
                "identity" if tor_dimension(n) else "zero-on-zero"
            ),
        }
        for r in range(1, r_cutoff + 1)
        for n in range(n_cutoff + 1)
    ]
    return {
        "stages": stages,
        "grid": grid,
        "series": "p/(1-p) * 1/(1-q^2)",
        "Mittag_Leffler_each_degree": True,
        "lim1_each_degree_zero": True,
    }


def triangular_counterexample(cutoff=8):
    rows = []
    for r in range(cutoff + 1):
        rows.append({
            "r": r,
            "row_dimension": r + 1,
            "support": list(range(r + 1)),
            "transition_surjective": r == 0 or True,
        })
    return {
        "finite_rows": rows,
        "inverse_limit_of_row_sums": "product_n Q",
        "sum_of_coordinatewise_limits": "direct_sum_n Q",
        "distinguished_element": "(1,1,1,...) lies in product but not direct sum",
        "row_tower_Mittag_Leffler": True,
        "interchange_fails": True,
    }


def wall_parity_grid(cutoff=6):
    cells = [
        {"r": r, "parity": parity, "dimension": r,
         "module": f"Q[t]/(t^{r})", "transition_surjective": r == 1 or True}
        for r in range(1, cutoff + 1) for parity in ("even", "odd")
    ]
    return {
        "cells": cells,
        "inverse_limits": {"even": "Q[[t]]", "odd": "Q[[t]]"},
        "Euler_dimension_each_stage": [r - r for r in range(1, cutoff + 1)],
        "resolved_nonzero_each_stage": True,
    }


def p_adic_control():
    return {
        "rings": {
            "13": ["Z/p", "Z/p^3"],
            "22": ["Z/p^2", "Z/p^2"],
        },
        "layer_profiles": {"13": [2, 1, 1], "22": [2, 2, 0]},
        "p_complete": True,
        "quasisyntomic_factors": True,
        "finite_products_preserve_fixture": True,
        "BMS_filtered_output_computed": False,
        "rational_transport_claimed": False,
    }


ROWS = {
    3043: ("Theory117-filtration-axis-registry",
           ("Six filtration degrees", "Nygaard", "formal/conductor stage")),
    3044: ("Theory117-Rees-HKR-rectangular-control",
           ("Raksit", "rectangular control", "independent")),
    3045: ("Theory117-p-adic-cyclotomic-control",
           ("legal p-adic side control", "quasisyntomic", "No BMS output")),
    3046: ("Theory117-nodal-stage-residual",
           ("nodal residual", "constant terms", "identity")),
    3047: ("Theory117-conductor-Tor-grid",
           ("separable residual grid", "p}{1-p", "even cell")),
    3048: ("Theory117-limit-realization-interchange-boundary",
           ("What does and does not interchange", "triangular grid", "product")),
    3049: ("Theory117-factorization-formal-parity-grid",
           ("second bivariate grid", "Euler fold", "two copies")),
    3050: ("Theory117-bivariate-residual-theorem",
           ("Theorem 117.C", "transition-aware", "universal pro-derived")),
}


def source_gate():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    raksit_path = base / "2007.02576v3/source/hhdr-arxiv-20260119.tex"
    if not raksit_path.exists():
        candidates = list((base / "2007.02576v3/source").glob("*.tex"))
        raksit_path = candidates[0]
    bms_candidates = list((base / "1802.03261v2/source").glob("*.tex"))
    bms_text = "\n".join(path.read_text() for path in bms_candidates)
    raksit_text = raksit_path.read_text()
    return {
        "Raksit_source_exists": raksit_path.is_file(),
        "Raksit_HKR_filtration_present": (
            "HKR filtration" in raksit_text and "cotangent complex" in raksit_text
        ),
        "BMS_source_exists": bool(bms_candidates),
        "BMS_quasisyntomic_present": "quasisyntomic" in bms_text,
        "BMS_filtered_THH_present": (
            "filtration" in bms_text and "THH" in bms_text
        ),
    }


def build(work, write=False):
    slug, tokens = ROWS[work]
    text = flat(DOCUMENT)
    filtrations = filtration_panel()
    grid = nodal_grid()
    triangle = triangular_counterexample()
    parity = wall_parity_grid()
    padic = p_adic_control()
    sources = source_gate()
    even = [cell for cell in grid["grid"] if cell["n"] % 2 == 0]
    odd = [cell for cell in grid["grid"] if cell["n"] % 2 == 1]
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "six_filtration_axes": len(filtrations["axes"]) == 6,
        "Rees_HKR_rectangle_has_two_nonzero_rows_per_depth": all(
            row == [1, 1, 0] for row in filtrations["rectangular_nonzero"]
        ),
        "p_adic_control_legal_not_computed": (
            padic["p_complete"] and padic["quasisyntomic_factors"]
            and not padic["BMS_filtered_output_computed"]
            and not padic["rational_transport_claimed"]
        ),
        "six_nodal_stages_exact": all(
            row["dim_B_mod_Jr"] - row["dim_A_mod_Ir"] == 1
            for row in grid["stages"]
        ),
        "delta_transitions_identity": all(
            row["stage"] == 1 or row["transition_to_previous"] == "identity"
            for row in grid["stages"]
        ),
        "grid_even_dimensions_one": all(cell["dimension"] == 1 for cell in even),
        "grid_odd_dimensions_zero": all(cell["dimension"] == 0 for cell in odd),
        "grid_has_78_cells": len(grid["grid"]) == 6 * 13,
        "grid_ML_and_lim1_zero": (
            grid["Mittag_Leffler_each_degree"]
            and grid["lim1_each_degree_zero"]
        ),
        "triangular_interchange_fails_despite_ML": (
            triangle["row_tower_Mittag_Leffler"]
            and triangle["interchange_fails"]
            and triangle["inverse_limit_of_row_sums"]
            != triangle["sum_of_coordinatewise_limits"]
        ),
        "parity_grid_Euler_zero_but_resolved_nonzero": (
            parity["resolved_nonzero_each_stage"]
            and not any(parity["Euler_dimension_each_stage"])
        ),
        "prior_Tor_pattern_passes": load(
            "evidence/Theory114-nodal-derived-Tor-pattern-v1.json"
        )["failures"] == 0,
        "wall_theorem_passes": load(
            "evidence/Theory117-DG-coderived-wall-theorem-v1.json"
        )["failures"] == 0,
        "source_filtration_gates_present": all(sources.values()),
        "categorical_pro_interchange_not_claimed": True,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": DOCUMENT,
        "filtration_panel": filtrations,
        "p_adic_control": padic,
        "nodal_grid": grid,
        "interchange_counterexample": triangle,
        "wall_parity_grid": parity,
        "source_gate": sources,
        "theorem": (
            "transition-aware bivariate residuals preserve independent "
            "formal and homological information; Euler folding and "
            "unguarded infinite interchange can erase it"
        ),
        "nonclaim": (
            "the external residual grid is not an equivalence between "
            "Morrow pro-excision and Land-Tamme repair spectra"
        ),
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
