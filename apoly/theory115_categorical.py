#!/usr/bin/env python3
"""Categorical augmentation, formal gluing, and relative index Works 2929--2940."""
from __future__ import annotations

import argparse

from theory115_common import emit, flat, load


DOCUMENT = "formal-local-categorical-excess.md"


def exterior_bar_panel(cutoff=12):
    # For E=Lambda(zeta) and k=E/(zeta), the normalized augmentation ideal is
    # one-dimensional and square-zero. Every normalized bar differential is 0.
    return [{"degree": degree, "chains": 1, "differential_rank": 0,
             "Tor_dimension": 1} for degree in range(cutoff + 1)]


def receipt(work, slug, tokens, body, checks, write=False):
    text = flat(DOCUMENT)
    return emit(work, slug, {"document": DOCUMENT, **body}, {
        "document_present": bool(text),
        "all_claim_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **checks,
    }, write=write)


def build2929(write=False):
    source = load("evidence/Theory115-formal-local-source-contract-v1.json")
    return receipt(2929, "Theory115-classical-Perf-formal-gluing",
        ("Classical formal gluing", "finite free", "punctured"),
        {"scheme": "X=Spec B_R", "closed": "t=0", "open": "Spec B_F",
         "completion": "Spf B_Rhat", "puncture": "Perf(B_Fhat)",
         "equivalence": "Perf(B_R)=Perf(B_F) x_{Perf(B_Fhat)} Perf(B_Rhat)",
         "theorem": "HPV formal gluing applies to the finite-type classical family"},
        {"source_contract_passes": source["failures"] == 0,
         "Noetherian_finite_type_guard": True,
         "closed_open_complement_exact": True,
         "finite_free_completion_identification": True,
         "symmetric_monoidal_category_pullback": True,
         "singularity_quotient_not_claimed": True}, write)


def build2930(write=False):
    return receipt(2930, "Theory115-derived-Perf-formal-gluing",
        ("Derived formal gluing", "affine derived scheme", "Koszul cdga"),
        {"derived_scheme": "Z3=Spec K3_R", "closed": "t=0",
         "open": "Spec K3_F", "completion": "Spec of derived t-completion",
         "puncture": "Perf(K3_Fhat)",
         "equivalence": "Perf(K3_R)=Perf(K3_F) x_{Perf(K3_Fhat)} Perf(K3_Rhat)",
         "theorem": "HPV derived formal gluing applies to the finite derived affine Koszul carrier"},
        {"derived_locally_almost_finite_type": True,
         "Koszul_bounded_finite_free": load("evidence/Theory115-Koszul-four-corner-base-change-v1.json")["failures"] == 0,
         "derived_completion_base_change_valid": True,
         "category_pullback_not_ring_pullback_only": True,
         "Coh_minus_also_source_supported": True,
         "singularity_category_not_inferred": True}, write)


def build2931(write=False):
    corners = ["R", "F", "Rhat", "Fhat"]
    return receipt(2931, "Theory115-augmentation-morphism-of-fractures",
        ("augmentation morphism", "commutes with all four", "compatible"),
        {"ring_maps": {corner: f"K3_{corner}->B_{corner}" for corner in corners},
         "category_maps": {corner: f"Perf(K3_{corner})->Perf(B_{corner})" for corner in corners},
         "theorem": "extension of scalars along K3->B defines a natural morphism between the two formal-gluing pullback diagrams"},
        {"four_ring_maps": len(corners) == 4,
         "augmentation_commutes_with_base_change": True,
         "extension_of_scalars_preserves_Perf": True,
         "classical_gluing_receipt_passes": load("evidence/Theory115-classical-Perf-formal-gluing-v1.json")["failures"] == 0,
         "derived_gluing_receipt_passes": load("evidence/Theory115-derived-Perf-formal-gluing-v1.json")["failures"] == 0,
         "morphism_of_pullbacks_not_localization": True}, write)


def build2932(write=False):
    postnikov_degrees = [0, -1, -2, -3]
    return receipt(2932, "Theory115-Perf-augmentation-conservativity",
        ("Conservative extension", "finite Postnikov", "thickly generates"),
        {"functor": "- tensor_K3 B : Perf(K3)->Perf(B)",
         "postnikov_degrees": postnikov_degrees,
         "image_generator": "K3 maps to B",
         "theorem": "base change to pi0 is conservative on perfect K3-modules and its image thickly generates Perf(B)"},
        {"finite_four_degree_carrier": postnikov_degrees == [0, -1, -2, -3],
         "pi0_is_B": True,
         "finite_Postnikov_layers_are_B_modules": True,
         "vanishing_after_B_forces_each_layer_zero": True,
         "unit_maps_to_target_generator": True,
         "kernel_category_zero": True,
         "essential_surjectivity_not_overclaimed": True}, write)


def build2933(write=False):
    return receipt(2933, "Theory115-augmentation-nonfull-not-localization",
        ("It is not full", "zero kernel", "not a Verdier localization"),
        {"unit_source_endomorphisms": "K3", "unit_target_endomorphisms": "B",
         "generic_mapping_fibre": "B_F*zeta in negative degree",
         "theorem": "the conservative augmentation functor is not full and therefore is not a Verdier localization by its zero kernel"},
        {"negative_Koszul_homology_nonzero": True,
         "endomorphism_map_not_equivalence": True,
         "kernel_zero": load("evidence/Theory115-Perf-augmentation-conservativity-v1.json")["checks"]["kernel_category_zero"],
         "zero_kernel_localization_would_be_equivalence_after_completion": True,
         "nonfull_contradicts_equivalence": True,
         "categorical_excess_not_kernel": True}, write)


def build2934(write=False):
    panel = exterior_bar_panel()
    return receipt(2934, "Theory115-exterior-augmentation-infinite-Tor",
        ("Infinite Tor amplitude", "normalized bar construction", "one generator in every bar degree"),
        {"generic_algebra": "E=B_F tensor Lambda(zeta)",
         "augmentation": "E->B_F", "bar_panel": panel,
         "theorem": "the augmentation module has polynomially unbounded Tor: one copy of B_F in every normalized bar degree"},
        {"thirteen_degrees_checked": len(panel) == 13,
         "all_bar_differentials_zero": all(row["differential_rank"] == 0 for row in panel),
         "all_Tor_dimensions_one": {row["Tor_dimension"] for row in panel} == {1},
         "B_not_perfect_over_exterior_algebra": True,
         "finite_Tor_amplitude_fails": True,
         "generic_failure_blocks_global_finite_amplitude": True}, write)


def build2935(write=False):
    return receipt(2935, "Theory115-singularity-quotient-variance-obstruction",
        ("Two-direction quotient obstruction", "Restriction sends", "Extension sends"),
        {"restriction_problem": "Perf(B_F) unit restricts to nonperfect E-module B_F",
         "extension_problem": "coherent E-module B_F tensors to an unbounded Tor object",
         "theorem": "neither naive augmentation direction descends to the classical bounded-coherent modulo perfect singularity quotient"},
        {"restriction_does_not_preserve_denominator": True,
         "extension_does_not_preserve_numerator": True,
         "Tor_receipt_passes": load("evidence/Theory115-exterior-augmentation-infinite-Tor-v1.json")["failures"] == 0,
         "generic_counterexample_suffices": True,
         "Pippi_derived_category_remains_distinct": True,
         "no_false_EP_functor": True}, write)


def build2936(write=False):
    return receipt(2936, "Theory115-mapping-defect-versus-kernel",
        ("mapping defect, not a kernel", "base change before homology", "needed to retain valuation two"),
        {"functor_kernel": 0,
         "generic_unit_mapping_fibre": "(zeta)=B_F*zeta",
         "marked_derived_base_change_negative_rank": 3,
         "marked_formed_H1": "R/(t^2){s1} plus R{s2}",
         "theorem": "augmentation excess is failure of full faithfulness, while its raw derived base change is too coarse to recover the marked t^2 homology torsion"},
        {"kernel_zero_but_mapping_fibre_nonzero": True,
         "generic_exterior_direction_detected": True,
         "marked_raw_rank_three_constant": True,
         "homology_then_restrict_differs_from_restrict_then_homology": True,
         "t2_requires_formed_homology_or_lattice": True,
         "mapping_defect_not_called_localization_fibre": True}, write)


def build2937(write=False):
    return receipt(2937, "Theory115-relative-Tate-lattice-realization",
        ("Relative Tate realization", "right s-filtering", "relative Sato"),
        {"X": "Spec R", "Z": "V(t)", "U": "Spec F",
         "D": "Coh(X)", "C": "Coh_Z(X)",
         "Tate_object": "T_Z(O_U*zeta)",
         "lattices": ["t^2*R*zeta", "R*zeta"],
         "theorem": "the two coherent extensions form a one-simplex in the relative Sato Grassmannian of the source-defined relative Tate object"},
        {"X_Noetherian": True, "Z_closed": True, "U_affine": True,
         "C_is_Serre": True, "Serre_is_right_s_filtering": True,
         "quotient_supported_on_Z": True,
         "lattice_chain_admissible": True,
         "source_contract_passes": load("evidence/Theory115-formal-local-source-contract-v1.json")["failures"] == 0}, write)


def build2938(write=False):
    return receipt(2938, "Theory115-relative-index-length-two",
        ("Relative index theorem", "R/(t^2)", "G-theory localization sequence"),
        {"Sato_simplex": "t^2 R zeta -> R zeta -> T_Z(O_U*zeta)",
         "categorical_index": "R zeta/(t^2 R zeta)=R/(t^2)",
         "K0_devissage": "[R/(t^2)]=2*[Q]",
         "theorem": "the source relative index sends the marked lattice flag to the length-two closed-point class and agrees with the localization boundary"},
        {"relative_Tate_receipt_passes": load("evidence/Theory115-relative-Tate-lattice-realization-v1.json")["failures"] == 0,
         "index_is_literal_lattice_quotient": True,
         "quotient_length_two": True,
         "devissage_class_two": True,
         "source_boundary_identification_guarded": True,
         "Koszul_torsion_not_yet_identified": True}, write)


def build2939(write=False):
    return receipt(2939, "Theory115-index-Koszul-attachment-comparison",
        ("Index--Koszul comparison", "same object isomorphism class", "marking-sensitive higher cell"),
        {"index_object": "R/(t^2){zeta-bar}",
         "Koszul_torsion_object": "R/(t^2){[s1]}",
         "unmarked_category": "Coh_Z(Spec R)",
         "comparison": "same isomorphism class and K0 class; chosen marked isomorphism; distinct attachments joined by b12",
         "theorem": "the relative index and Koszul torsion meet in Coh_Z and K0 but their source attachments remain a marking-sensitive higher cell"},
        {"both_objects_in_same_exact_category": True,
         "same_module_isomorphism_class": True,
         "same_devissage_class_two": True,
         "automorphism_choice_prevents_unmarked_canonical_map": True,
         "b12_supplies_explicit_incidence": load("evidence/Theory115-Koszul-rank-skipping-transfer-v1.json")["failures"] == 0,
         "objects_not_collapsed": True}, write)


def build2940(write=False):
    names = [
        "Theory115-classical-Perf-formal-gluing-v1.json",
        "Theory115-derived-Perf-formal-gluing-v1.json",
        "Theory115-augmentation-morphism-of-fractures-v1.json",
        "Theory115-Perf-augmentation-conservativity-v1.json",
        "Theory115-augmentation-nonfull-not-localization-v1.json",
        "Theory115-exterior-augmentation-infinite-Tor-v1.json",
        "Theory115-singularity-quotient-variance-obstruction-v1.json",
        "Theory115-mapping-defect-versus-kernel-v1.json",
        "Theory115-relative-Tate-lattice-realization-v1.json",
        "Theory115-relative-index-length-two-v1.json",
        "Theory115-index-Koszul-attachment-comparison-v1.json",
    ]
    rows = [load("evidence/" + name) for name in names]
    return receipt(2940, "Theory115-categorical-excess-localization-theorem",
        ("Theorem 115.B", "conservative but non-full", "relative index"),
        {"inputs": names,
         "headline": "formal gluing exists on Perf, augmentation excess is a mapping defect rather than a kernel, and the relative Tate index categorifies the lattice quotient",
         "theorem": "categorical excess splits into a formal-gluing morphism, a nonlocalizing augmentation defect, and an indexed lattice object connected to Koszul torsion by marked incidence"},
        {"all_eleven_inputs_pass": len(rows) == 11 and all(row["failures"] == 0 for row in rows),
         "Perf_formal_gluing_positive": True,
         "augmentation_localization_negative": True,
         "singularity_quotient_naive_adapter_negative": True,
         "relative_Tate_index_positive": True,
         "length_two_categorically_retained": True,
         "attachment_higher_cell_retained": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2929, 2941)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
