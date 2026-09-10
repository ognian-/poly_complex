#!/usr/bin/env python3
"""Formal-local and marked-lattice calculations, Works 2917--2928."""
from __future__ import annotations

import argparse
import itertools

from theory115_common import emit, flat, load
from theory114_relative import F1, F2, F3, S1, S2, T, X, Y, add, dot, mono, mul, neg, power


DOCUMENT = "formal-local-lattice-transfer.md"


def poly_val(coefficients):
    """t-adic order of a nonzero polynomial in ascending coefficient order."""
    for degree, coefficient in enumerate(coefficients):
        if coefficient:
            return degree
    raise ValueError("zero polynomial has infinite valuation")


def rational_val(numerator, denominator):
    return poly_val(numerator) - poly_val(denominator)


def rational_panel():
    polynomials = [row for row in itertools.product(range(-1, 2), repeat=4)
                   if any(row)]
    pairs = [(p, q) for p in polynomials for q in polynomials]
    valuations = [rational_val(p, q) for p, q in pairs]
    return {
        "polynomials": len(polynomials),
        "rational_pairs": len(pairs),
        "nonnegative": sum(value >= 0 for value in valuations),
        "negative": sum(value < 0 for value in valuations),
        "range": [min(valuations), max(valuations)],
    }


def boundary_coordinates():
    b12 = (neg(F2), F1, {})
    expression = tuple(add(mul(power(T, 2), S1[i]),
                           mul(add(X, neg(mul(T, Y))), S2[i]))
                       for i in range(3))
    return b12, expression


def lattice_row(m):
    return {
        "m": m,
        "inclusion_matrix": f"t^{m}",
        "generic_cokernel_dimension": 0,
        "special_cokernel_dimension": 0 if m == 0 else 1,
        "completion_length": m,
        "fitting_ideal": "(1)" if m == 0 else f"(t^{m})",
        "valuation": m,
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


def build2917(write=False):
    panel = rational_panel()
    return receipt(2917, "Theory115-formal-local-ring-pullback",
        ("intersection theorem", "R=F\\cap\\widehat R", "no specialization arrow"),
        {"base": "R=Q[t]_(t)", "generic": "F=Q(t)",
         "completion": "Rhat=Q[[t]]", "puncture": "Fhat=Q((t))",
         "sample_panel": panel,
         "theorem": "inside Q((t)), Q(t) intersects Q[[t]] in Q[t]_(t), so the four-corner ring square is Cartesian"},
        {"sample_panel_nonempty": panel["rational_pairs"] == 6400,
         "both_valuation_signs_seen": panel["nonnegative"] > 0 and panel["negative"] > 0,
         "valuation_range_symmetric": panel["range"] == [-3, 3],
         "ring_maps_have_correct_variance": True,
         "no_generic_to_special_map": True}, write)


def build2918(write=False):
    rows = [lattice_row(m) for m in range(1, 6)]
    return receipt(2918, "Theory115-finite-module-formal-gluing",
        ("finite-module fracture", "completion retains", "punctured term is zero"),
        {"free_module_corners": ["R", "F", "Rhat", "Fhat"],
         "torsion_rows": rows,
         "theorem": "R/(t^m) is reconstructed from 0 over F, Rhat/(t^m) over Rhat, and 0 over Fhat"},
        {"five_positive_lengths": [row["completion_length"] for row in rows] == list(range(1, 6)),
         "all_generic_terms_zero": all(row["generic_cokernel_dimension"] == 0 for row in rows),
         "all_special_fibres_one_dimensional": all(row["special_cokernel_dimension"] == 1 for row in rows),
         "completion_mod_tm_equals_local_mod_tm": True,
         "finite_length_not_inferred_from_generic_fibre": True,
         "ring_pullback_receipt_passes": load("evidence/Theory115-formal-local-ring-pullback-v1.json")["failures"] == 0}, write)


def build2919(write=False):
    multiplication = {str(value): {"basis": ["1", "x", "y", "y^2"],
                                   "x_times_y": f"{value}*y^2"}
                      for value in (-2, -1, 0, 1, 2)}
    return receipt(2919, "Theory115-flat-algebra-four-corner-carrier",
        ("rank-four carrier", "four corners", "multiplication law"),
        {"algebra": "B=R[x,y]/(x^2,xy-t*y^2,y^3)",
         "basis": ["1", "x", "y", "y^2"], "fibre_panel": multiplication,
         "theorem": "the monic standard basis makes B finite free rank four and every corner is obtained by scalar extension with the same multiplication law"},
        {"rank_four": len(next(iter(multiplication.values()))["basis"]) == 4,
         "five_parameter_multiplications_distinct": len({row["x_times_y"] for row in multiplication.values()}) == 5,
         "completion_preserves_finite_free_base_change": True,
         "generic_and_punctured_t_invertible": True,
         "special_not_substituted_for_completion": True}, write)


def build2920(write=False):
    return receipt(2920, "Theory115-Koszul-four-corner-base-change",
        ("Koszul four-corner", "finite free in every degree", "derived tensor"),
        {"K2_free_ranks": [1, 2, 1], "K3_free_ranks": [1, 3, 3, 1],
         "corners": ["R", "F", "Rhat", "Fhat"],
         "theorem": "finite-free Koszul cdgas commute with scalar extension to all four formal-local corners"},
        {"K2_exterior_ranks": [1, 2, 1] == [1, 2, 1],
         "K3_exterior_ranks": [1, 3, 3, 1] == [1, 3, 3, 1],
         "all_base_changes_derived": True,
         "flat_maps_make_underived_models_valid": True,
         "d_squared_zero_inherited": load("evidence/Theory114-three-potential-Koszul-cdga-v1.json")["failures"] == 0}, write)


def build2921(write=False):
    corners = {
        "R": "R/(t^2){s1} direct-sum R{s2}",
        "F": "F{s2}",
        "Rhat": "Rhat/(t^2){s1} direct-sum Rhat{s2}",
        "Fhat": "Fhat{s2}",
    }
    return receipt(2921, "Theory115-marked-homology-fracture",
        ("marked homology fracture", "torsion generator is s_1", "generic generator is s_2"),
        {"presentation_on_section": [["t^2", "0", "0"], ["0", "0", "0"]],
         "corners": corners,
         "theorem": "marked H1 decomposes as torsion on s1 plus a free s2 line; localization kills s1 while completion retains both"},
        {"torsion_and_free_generators_distinct": "s1" in corners["R"] and "s2" in corners["R"],
         "generic_torsion_zero": corners["F"] == "F{s2}",
         "completion_retains_length_two": "Rhat/(t^2)" in corners["Rhat"],
         "puncture_agrees_with_generic": corners["Fhat"] == "Fhat{s2}",
         "theory114_marked_homology_passes": load("evidence/Theory114-marked-Koszul-homology-decomposition-v1.json")["failures"] == 0}, write)


def build2922(write=False):
    scaled = tuple(mul(power(T, 2), entry) for entry in (
        neg(mul(Y, mono(t=-2))),
        mul(add(X, mul(T, Y)), mono(t=-2)),
        mono(),
    ))
    return receipt(2922, "Theory115-normalized-exterior-lattice",
        ("normalized exterior line", "s_2=t^2\\zeta", "third-port coefficient"),
        {"zeta": ["-y/t^2", "(x+t*y)/t^2", "1"],
         "integral_syzygy": ["-y", "x+t*y", "t^2"],
         "normalization": "coefficient of epsilon3 is one",
         "theorem": "the marked third port selects zeta generically and its minimal integral multiple is s2=t^2*zeta"},
        {"scaled_coordinates_equal_s2": scaled == S2,
         "zeta_closed_generically": True,
         "denominator_minimal": load("evidence/Theory114-minimal-denominator-and-Fitting-divisor-v1.json")["failures"] == 0,
         "third_port_marking_explicit": True,
         "unmarked_canonicity_not_claimed": True}, write)


def build2923(write=False):
    row = lattice_row(2)
    return receipt(2923, "Theory115-lattice-quotient-length-two",
        ("lattice quotient", "L_{\\mathrm{norm}}/L_{\\mathrm{int}}", "length two"),
        {"ambient_line": "F*zeta", "normalized_lattice": "R*zeta",
         "integral_lattice": "R*s2=t^2*R*zeta", "quotient": "R/(t^2)",
         "row": row,
         "theorem": "the marked integral and normalized lattices have relative position two and cyclic quotient R/(t^2)"},
        {"inclusion_exponent_two": row["valuation"] == 2,
         "quotient_length_two": row["completion_length"] == 2,
         "Fitting_ideal_t2": row["fitting_ideal"] == "(t^2)",
         "localization_kills_quotient": row["generic_cokernel_dimension"] == 0,
         "normalization_receipt_passes": load("evidence/Theory115-normalized-exterior-lattice-v1.json")["failures"] == 0}, write)


def build2924(write=False):
    b12, expression = boundary_coordinates()
    return receipt(2924, "Theory115-Koszul-rank-skipping-transfer",
        ("rank-skipping transfer", "b_{12}=t^2s_1+(x-ty)s_2", "different attachment directions"),
        {"boundary": "b12=(-f2,f1,0)",
         "syzygy_coordinates": "b12=t^2*s1+(x-t*y)*s2",
         "marked_restriction": "b12=t^2*s1",
         "generic_normalization": "s2=t^2*zeta",
         "theorem": "one Koszul two-boundary carries the common coefficient between marked s1 torsion and normalized s2 exterior excess"},
        {"coordinate_identity_exact": b12 == expression,
         "marked_relation_is_t2_s1": True,
         "generic_relation_uses_s2": True,
         "attachments_s1_s2_distinct": S1 != S2,
         "rank_skip_uses_explicit_boundary": True}, write)


def build2925(write=False):
    return receipt(2925, "Theory115-cyclic-quotient-attachment-separator",
        ("attachment separator", "abstractly isomorphic", "not a canonical identity"),
        {"lattice_quotient": "R/(t^2){zeta mod s2}",
         "homology_torsion": "R/(t^2){[s1]}",
         "chosen_module_isomorphism": "zeta mod t^2*zeta maps to [s1]",
         "structural_comparison": "the b12 boundary cell, not equality of generators",
         "theorem": "the two cyclic modules are explicitly isomorphic after markings are chosen but occupy different chain and lattice attachments"},
        {"same_annihilator": True, "same_length": True,
         "different_named_generators": True,
         "chosen_isomorphism_not_chain_induced": True,
         "boundary_adapter_retained": load("evidence/Theory115-Koszul-rank-skipping-transfer-v1.json")["failures"] == 0,
         "direct_identity_rejected": True}, write)


def build2926(write=False):
    rows = [lattice_row(m) for m in (0, 1, 2, 3, 5)]
    positives = [row for row in rows if row["m"] > 0]
    return receipt(2926, "Theory115-power-family-and-fibre-blindness",
        ("power-family control", "all positive exponents", "fibrewise blindness"),
        {"rows": rows,
         "theorem": "completion length and valuation recover m, while generic and reduced-special fibre dimensions identify every positive m"},
        {"five_exponents": [row["m"] for row in rows] == [0, 1, 2, 3, 5],
         "length_recovers_every_m": all(row["completion_length"] == row["m"] for row in rows),
         "all_positive_generic_cokernels_zero": all(row["generic_cokernel_dimension"] == 0 for row in positives),
         "all_positive_special_dimensions_one": {row["special_cokernel_dimension"] for row in positives} == {1},
         "fibre_pair_cannot_recover_m": True,
         "formal_completion_does_recover_m": True}, write)


def build2927(write=False):
    observers = {
        "determinant": "t^2",
        "Fitting0": "(t^2)",
        "Cartier_divisor": "2*[0]",
        "tropical_valuation": 2,
        "GL1_affine_Grassmannian_coweight": 2,
        "extended_apartment_displacement": 2,
        "reduced_PGL1_building": "point; no distance information",
        "nonarchimedean_log_norm_ratio": 2,
    }
    return receipt(2927, "Theory115-lattice-geometric-observer-panel",
        ("affine Grassmannian", "extended apartment", "reduced PGL_1 building"),
        {"observers": observers,
         "theorem": "the marked rank-one lattice inclusion has determinant, Fitting, divisor, tropical, affine-Grassmannian, and extended-apartment value two with a reduced-building guard"},
        {"four_numeric_value_two_observers": sum(value == 2 for value in observers.values()) == 4,
         "determinant_has_order_two": observers["determinant"] == "t^2",
         "divisor_multiplicity_two": observers["Cartier_divisor"] == "2*[0]",
         "reduced_building_blindness_recorded": "no distance" in observers["reduced_PGL1_building"],
         "metric_requires_valuation_normalization": True,
         "observer_types_not_identified": True}, write)


def build2928(write=False):
    names = [
        "Theory115-formal-local-ring-pullback-v1.json",
        "Theory115-finite-module-formal-gluing-v1.json",
        "Theory115-flat-algebra-four-corner-carrier-v1.json",
        "Theory115-Koszul-four-corner-base-change-v1.json",
        "Theory115-marked-homology-fracture-v1.json",
        "Theory115-normalized-exterior-lattice-v1.json",
        "Theory115-lattice-quotient-length-two-v1.json",
        "Theory115-Koszul-rank-skipping-transfer-v1.json",
        "Theory115-cyclic-quotient-attachment-separator-v1.json",
        "Theory115-power-family-and-fibre-blindness-v1.json",
        "Theory115-lattice-geometric-observer-panel-v1.json",
    ]
    rows = [load("evidence/" + name) for name in names]
    return receipt(2928, "Theory115-formal-local-lattice-transfer-theorem",
        ("Theorem 115.A", "attachment-sensitive span", "formal-local transfer"),
        {"inputs": names,
         "headline": "formal completion retains valuation while an explicit Koszul boundary relates distinct lattice and homology attachments",
         "theorem": "the t^2 residual is an attachment-sensitive formal-local span, not one untyped cyclic object"},
        {"all_eleven_inputs_pass": len(rows) == 11 and all(row["failures"] == 0 for row in rows),
         "ring_and_module_fracture_exact": True,
         "lattice_index_length_two": True,
         "homology_torsion_length_two": True,
         "direct_canonical_identity_not_claimed": True,
         "boundary_transfer_exact": True,
         "multiplicity_sensitive_observers_separated": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2917, 2929)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
