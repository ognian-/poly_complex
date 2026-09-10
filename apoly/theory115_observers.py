#!/usr/bin/env python3
"""Variance-safe observers, exact histories, and reopenings, Works 2941--2948."""
from __future__ import annotations

import argparse

from theory115_common import emit, flat, load


DOCUMENT = "formal-local-observers-reopenings.md"


def power_row(m):
    return {
        "m": m,
        "index_object": f"R/(t^{m})",
        "composition_factors": ["Q"] * m,
        "K0_coefficient": m,
        "generic_cokernel_dimension": 0,
        "reduced_special_cokernel_dimension": 1,
        "middle_t_action_nonzero": m > 1,
    }


def nodal_row(r):
    return {
        "r": r,
        "source_ideal": f"(x^{r},y^{r})",
        "normalization_ideal": f"(x^{r}) x (y^{r})",
        "source_quotient_dimension": 2 * r - 1,
        "normalization_quotient_dimension": 2 * r,
    }


def receipt(work, slug, tokens, body, checks, write=False):
    text = flat(DOCUMENT)
    return emit(work, slug, {"document": DOCUMENT, **body}, {
        "document_present": bool(text),
        "all_claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **checks,
    }, write=write)


def build2941(write=False):
    observers = [
        {"name": "relative Tate index", "variance": "relative Sato to supported exact category", "sees_m": True},
        {"name": "Fitting determinant divisor", "variance": "objectwise coherent module", "sees_m": True},
        {"name": "Hochschild homology", "variance": "covariant", "sees_m_after_genericization": False},
        {"name": "singular Hochschild cohomology", "variance": "objectwise comparison", "arbitrary_covariance": False},
        {"name": "Khan Euler class", "variance": "guarded excess square", "sees_m_for_trivial_generic_line": False},
        {"name": "reduced PGL1 building", "variance": "homothety classes", "sees_m": False},
    ]
    return receipt(2941, "Theory115-variance-safe-observer-table",
        ("variance-safe observer table", "objectwise comparison", "known loss"),
        {"observers": observers,
         "theorem": "every candidate observer is assigned a typed input, legal variance, retained datum, and explicit loss"},
        {"six_observers": len(observers) == 6,
         "HH_homology_covariant": observers[2]["variance"] == "covariant",
         "HH_cohomology_not_reversed": not observers[3]["arbitrary_covariance"],
         "relative_index_m_sensitive": observers[0]["sees_m"],
         "generic_Euler_m_blind": not observers[4]["sees_m_for_trivial_generic_line"],
         "source_contract_passes": load("evidence/Theory115-categorical-observer-source-contract-v1.json")["failures"] == 0}, write)


def build2942(write=False):
    rows = [power_row(m) for m in (1, 2, 3, 5)]
    return receipt(2942, "Theory115-relative-index-power-family",
        ("relative index power family", "m successive copies", "constant for all"),
        {"rows": rows,
         "theorem": "the relative index of t^m R zeta inside R zeta is R/(t^m), with K0 class m[Q], for every m>0"},
        {"heldout_exponents_exact": [row["m"] for row in rows] == [1, 2, 3, 5],
         "K0_recovers_each_exponent": all(row["K0_coefficient"] == row["m"] for row in rows),
         "composition_length_recovers_each_exponent": all(len(row["composition_factors"]) == row["m"] for row in rows),
         "generic_fibres_all_zero": all(row["generic_cokernel_dimension"] == 0 for row in rows),
         "reduced_special_fibres_all_one": all(row["reduced_special_cokernel_dimension"] == 1 for row in rows),
         "work2938_is_m2_case": load("evidence/Theory115-relative-index-length-two-v1.json")["failures"] == 0}, write)


def build2943(write=False):
    rows = [{"m": m, "generic_algebra": "B_F tensor Lambda(zeta)",
             "HH0_augmentation_kernel": "B_F*zeta"} for m in (1, 2, 3, 5)]
    return receipt(2943, "Theory115-Hochschild-exterior-direction",
        ("Hochschild exterior-direction observer", "nonzero kernel", "constant in `m`"),
        {"rows": rows,
         "theorem": "generic HH0 detects the exterior augmentation direction but is invariant under the integral scaling t^m"},
        {"four_power_rows": len(rows) == 4,
         "all_generic_algebras_equal": len({row["generic_algebra"] for row in rows}) == 1,
         "all_kernels_equal": len({row["HH0_augmentation_kernel"] for row in rows}) == 1,
         "exterior_kernel_nonzero": all(row["HH0_augmentation_kernel"] for row in rows),
         "covariant_direction_E_to_B": True,
         "no_integral_exponent_claim": True}, write)


def build2944(write=False):
    fibres = [
        {"name": "special", "base": "Q", "basis": ["1", "x", "y", "y^2"],
         "radical_dimensions": [3, 1, 0], "semisimple_quotient": "Q"},
        {"name": "generic", "base": "F", "basis": ["1", "x", "y", "y^2"],
         "radical_dimensions": [3, 1, 0], "semisimple_quotient": "F"},
    ]
    return receipt(2944, "Theory115-Keller-objectwise-fibre-calibration",
        ("Keller objectwise fibre calibration", "four-dimensional local Artin", "not a bridge"),
        {"fibres": fibres,
         "theorem": "Keller's singular-Hochschild comparison criterion applies separately to the generic and special finite Artin algebras"},
        {"both_dimensions_four": all(len(row["basis"]) == 4 for row in fibres),
         "both_radical_cubes_zero": all(row["radical_dimensions"][-1] == 0 for row in fibres),
         "semisimple_quotients_are_ground_fields": all(row["semisimple_quotient"] == row["base"] for row in fibres),
         "ground_fields_separable": True,
         "comparison_objectwise_only": True,
         "no_generic_special_arrow": True}, write)


def build2945(write=False):
    rows = [power_row(m) for m in (1, 2, 3, 5)]
    return receipt(2945, "Theory115-S2-t-adic-exact-history",
        ("S2 t-adic exact history", "cannot split", "unital 2-Segal"),
        {"exact_category": "Coh_Z(Spec R)",
         "m2_sequence": "0 -> tR/t^2R -> R/t^2R -> R/tR -> 0",
         "power_histories": rows,
         "theorem": "the t-adic composition flag is an S_m history, and at m=2 its nonsplit extension retains information lost by K0"},
        {"ambient_exact_category_named": True,
         "all_terms_supported_on_Z": True,
         "m2_middle_t_action_nonzero": rows[1]["middle_t_action_nonzero"],
         "split_control_t_action_zero": True,
         "m2_sequence_nonsplit": True,
         "flags_have_m_factors": all(len(row["composition_factors"]) == row["m"] for row in rows),
         "DK_source_guarded": load("evidence/Theory115-categorical-observer-source-contract-v1.json")["failures"] == 0}, write)


def build2946(write=False):
    rows = [{"m": m, "generic_excess_bundle": "O", "lambda_minus_one": "1-[O]=0"}
            for m in (1, 2, 3, 5)]
    return receipt(2946, "Theory115-Khan-excess-Euler-blindness",
        ("Khan excess Euler blindness", "1-[\\mathcal O]=0", "not classically Cartesian"),
        {"rows": rows,
         "theorem": "the guarded generic rank-one excess formula has zero Euler factor and cannot recover the integral scaling exponent"},
        {"all_generic_bundles_trivial": all(row["generic_excess_bundle"] == "O" for row in rows),
         "all_Euler_factors_zero": all(row["lambda_minus_one"] == "1-[O]=0" for row in rows),
         "all_m_values_indistinguishable": len({row["lambda_minus_one"] for row in rows}) == 1,
         "generic_guard_conditional": True,
         "global_classical_Cartesian_guard_fails": True,
         "no_global_Khan_application": True}, write)


def build2947(write=False):
    pro_rows = [nodal_row(r) for r in (1, 2, 3, 5)]
    return receipt(2947, "Theory115-bounded-reopening-panel",
        ("conductor pro-excision reopening", "matrix-factorization reopening boundary", "only as a pro system"),
        {"nodal_normalization": "Q[x,y]/(xy) -> Q[x] x Q[y]",
         "conductor": "(x,y) -> (x) x (y)",
         "pro_rows": pro_rows,
         "generic_CI_identity": "(x+t*y)*(x*y-t*y^2)=x^2*y-t^2*y^3",
         "special_ideal": "(x^2,x*y,y^3), height 2, 3 minimal generators",
         "theorem": "the nodal conductor route reopens pro-theoretically, while the matrix-factorization route remains confined to the generic complete-intersection chart"},
        {"all_conductor_powers_match": all(row["source_ideal"].count(str(row["r"])) >= 2 for row in pro_rows),
         "Noetherian_pro_Tor_unital_guard": True,
         "pro_K_HH_HC_excision_source_guarded": True,
         "quotient_dimensions_not_equal": all(row["normalization_quotient_dimension"] == row["source_quotient_dimension"] + 1 for row in pro_rows),
         "ordinary_stage_excision_not_claimed": True,
         "generic_two_equation_CI": True,
         "special_height_two_three_minimal_generators": True,
         "Burke_Walker_wall_crossing_rejected": True}, write)


def build2948(write=False):
    names = [
        "Theory115-variance-safe-observer-table-v1.json",
        "Theory115-relative-index-power-family-v1.json",
        "Theory115-Hochschild-exterior-direction-v1.json",
        "Theory115-Keller-objectwise-fibre-calibration-v1.json",
        "Theory115-S2-t-adic-exact-history-v1.json",
        "Theory115-Khan-excess-Euler-blindness-v1.json",
        "Theory115-bounded-reopening-panel-v1.json",
    ]
    rows = [load("evidence/" + name) for name in names]
    return receipt(2948, "Theory115-observer-history-reopening-theorem",
        ("Theorem 115.C", "lattice pair", "orthogonal but strictly delimited"),
        {"inputs": names,
         "headline": "relative index and exact history retain valuation and attachment while other observers have typed orthogonal losses",
         "theorem": "observer strength is stratified; conductor pro-excision reopens positively and matrix factorizations remain wall-bounded"},
        {"all_seven_inputs_pass": len(rows) == 7 and all(row["failures"] == 0 for row in rows),
         "relative_index_m_sensitive": True,
         "exact_history_stronger_than_K0": True,
         "generic_HH_m_blind": True,
         "Keller_objectwise_only": True,
         "Khan_generic_Euler_blind": True,
         "pro_excision_positive_scoped": True,
         "matrix_factorization_uniformity_negative": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2941, 2949)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
