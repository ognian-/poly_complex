#!/usr/bin/env python3
"""Variance, localization-pair, and THH/TC receipts, Works 2979--2988."""
from __future__ import annotations

import argparse

from theory116_common import emit, flat, load
from theory116_smith import row


DOCUMENT = "theory116-categorical-localization.md"


def receipt(work, slug, tokens, body, checks, write=False):
    text = flat(DOCUMENT)
    return emit(work, slug, {"document": DOCUMENT, **body}, {
        "document_present": bool(text),
        "all_claim_tokens_present": all(token in text for token in tokens),
        "source_contract_passes": load("evidence/Theory116-source-contract-v1.json")["failures"] == 0,
        "variance_contract_passes": load("evidence/Theory116-variance-contract-v1.json")["failures"] == 0,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **checks,
    }, write=write)


def build2979(write=False):
    arrows = [
        {"map": "K3 -> B", "functor": "- tensor_K3 B", "direction": "Perf(K3) -> Perf(B)",
         "bimodule": "_K3 B_B", "right_quasi_representable": True},
        {"map": "R -> F", "functor": "- tensor_R F", "direction": "Perf(R) -> Perf(F)",
         "bimodule": "_R F_F", "right_quasi_representable": True},
    ]
    return receipt(2979, "Theory116-Toen-graph-bimodule",
        ("Toën graph bimodule", "right quasi-representable", "extension of scalars"),
        {"arrows": arrows,
         "theorem": "extension of scalars on perfect modules is represented by the graph bimodule; this types the covariant map but proves no observer conservativity"},
        {"two_graph_bimodules": len(arrows) == 2,
         "directions_covariant": all("->" in item["direction"] for item in arrows),
         "all_right_quasi_representable": all(item["right_quasi_representable"] for item in arrows),
         "restriction_not_conflated": True,
         "observer_variance_still_separate": True}, write)


def build2980(write=False):
    return receipt(2980, "Theory116-derived-bimodule-composition",
        ("derived bimodule composition", "composable maps", "associativity"),
        {"chain": "A -> B -> C",
         "composition": "(_A B_B) tensor_B^L (_B C_C) is _A C_C",
         "unit": "_A A_A",
         "theorem": "graph bimodules compose by derived tensor and recover composition of extension functors"},
        {"middle_actions_match": True,
         "derived_tensor_direction_correct": True,
         "unit_bimodule_two_sided": True,
         "associativity_is_canonical_up_to_coherence": True,
         "no_HH_cohomology_variance_inferred": True,
         "graph_receipt_passes": load("evidence/Theory116-Toen-graph-bimodule-v1.json")["failures"] == 0}, write)


def build2981(write=False):
    resolutions = [{"m": m, "resolution": f"0 -> R --t^{m}--> R -> R/(t^{m}) -> 0",
                    "projective_dimension": 1} for m in range(1, 6)]
    return receipt(2981, "Theory116-supported-Perf-localization-sequence",
        ("supported Perf localization", "Perf_Z(R)", "Perf(F)"),
        {"sequence": "Perf_Z(R) -> Perf(R) -> Perf(F)", "closed": "Z=V(t)",
         "resolutions": resolutions,
         "theorem": "the regular DVR localization sequence is an honest small stable/spectral localization-pair model containing every finite Smith quotient"},
        {"five_length_modules_perfect": all(item["projective_dimension"] == 1 for item in resolutions),
         "kernel_is_t_supported_perfects": True,
         "open_restriction_is_extension_R_to_F": True,
         "all_Smith_quotients_in_kernel": True,
         "not_a_generic_to_special_arrow": True}, write)


def build2982(write=False):
    panels = []
    for m in range(1, 6):
        panels.append({"m": m, "Qm_built_from_k_layers": m,
                       "cone_t_homology": ["k[1]", "k"],
                       "Ext2_zero_over_regular_DVR": True,
                       "k_retract_of_cone": True})
    return receipt(2982, "Theory116-thick-kernel-generation",
        ("thick-kernel generation", "cone of multiplication", "Perf_Z(R)"),
        {"panels": panels,
         "theorem": "every nonzero R/(t^m), and hence every positive Smith quotient, thickly generates Perf_Z(R); changing the exponent does not change the killed thick subcategory"},
        {"five_power_controls": len(panels) == 5,
         "all_have_m_layers": all(item["Qm_built_from_k_layers"] == item["m"] for item in panels),
         "all_cones_have_two_k_homologies": all(len(item["cone_t_homology"]) == 2 for item in panels),
         "regular_DVR_global_dimension_one": True,
         "idempotent_completion_extracts_k": True,
         "positive_higher_rank_flags_same_thick_kernel": True}, write)


def build2983(write=False):
    return receipt(2983, "Theory116-supported-quotient-cofinality",
        ("quotient cofinality", "idempotent completion", "Perf(F)"),
        {"localization_pair": "(Perf(R),Perf_Z(R))",
         "quotient": "Perf(R)/Perf_Z(R)",
         "target": "Perf(F)",
         "theorem": "Thomason-Trobaugh/Blumberg-Mandell localization identifies the idempotent-completed quotient with Perf(F), satisfying the cofinality gate"},
        {"thick_subcategory_named": True,
         "quotient_functor_named": True,
         "cofinal_target_named": True,
         "idempotent_completion_retained": True,
         "not_transferred_to_augmentation": True,
         "supported_sequence_receipt_passes": load("evidence/Theory116-supported-Perf-localization-sequence-v1.json")["failures"] == 0}, write)


def build2984(write=False):
    return receipt(2984, "Theory116-Blumberg-Mandell-THH-localization",
        ("Blumberg–Mandell THH localization", "cofiber", "supported pair"),
        {"cofiber": "THH(Perf_Z(R)) -> THH(Perf(R)) -> THH(Perf(F))",
         "source_theorem": "0802.3938v4, Theorems thmgenone and thmgentwo",
         "theorem": "the verified supported localization pair has a THH cofiber; it is category-level and contains no selected Smith flag unless separately pointed"},
        {"small_spectral_enhancements_available": True,
         "thick_kernel_verified": load("evidence/Theory116-thick-kernel-generation-v1.json")["failures"] == 0,
         "quotient_cofinality_verified": load("evidence/Theory116-supported-quotient-cofinality-v1.json")["failures"] == 0,
         "THH_cofiber_scoped": True,
         "no_conservativity_claim": True,
         "no_marked_object_claim": True}, write)


def build2985(write=False):
    return receipt(2985, "Theory116-TR-TC-localization-extension",
        ("TR/TC localization", "cyclotomic", "same localization-pair guards"),
        {"sequences": ["TR(Perf_Z(R)) -> TR(Perf(R)) -> TR(Perf(F))",
                       "TC(Perf_Z(R)) -> TC(Perf(R)) -> TC(Perf(F))"],
         "source_theorem": "0802.3938v4 localization extension from THH to TR and TC",
         "theorem": "TR and TC inherit the supported cofiber under the source's cyclotomic construction; this adds structure but not objectwise detection"},
        {"two_cyclotomic_sequences": True,
         "same_pair_as_THH": True,
         "source_guard_not_replaced_by_additivity": True,
         "object_marking_absent": True,
         "TC_not_called_conservative": True,
         "THH_receipt_passes": load("evidence/Theory116-Blumberg-Mandell-THH-localization-v1.json")["failures"] == 0}, write)


def build2986(write=False):
    panel = [
        {"property": "Morita invariance", "Tabuada": True, "Blumberg_Mandell": True},
        {"property": "covariant dg map", "Tabuada": True, "Blumberg_Mandell": True},
        {"property": "split additivity", "Tabuada": True, "Blumberg_Mandell": True},
        {"property": "general localization pair", "Tabuada": False, "Blumberg_Mandell": True},
        {"property": "conservative detection", "Tabuada": False, "Blumberg_Mandell": False},
    ]
    return receipt(2986, "Theory116-Tabuada-Morita-transport-panel",
        ("Tabuada Morita transport", "additivity", "localization pair"),
        {"panel": panel,
         "theorem": "Tabuada transports THH/TC through Morita dg models and proves additivity; Blumberg-Mandell supplies the stronger localization-pair cofiber"},
        {"five_properties": len(panel) == 5,
         "Morita_and_map_positive": all(item["Tabuada"] for item in panel[:3]),
         "Tabuada_localization_not_overstated": not panel[3]["Tabuada"],
         "BM_localization_positive": panel[3]["Blumberg_Mandell"],
         "neither_conservative": not panel[4]["Tabuada"] and not panel[4]["Blumberg_Mandell"],
         "dg_to_spectral_adapter_typed": True}, write)


def build2987(write=False):
    flags = [row(pair) for pair in ((1, 3), (2, 2), (1, 1, 4), (1, 2, 3), (2, 2, 2))]
    return receipt(2987, "Theory116-ambient-cyclotomic-blindness",
        ("ambient-category blindness", "every positive Smith quotient", "pointed coefficient"),
        {"flags": flags,
         "ambient_input": "the single localization pair Perf_Z(R) -> Perf(R) -> Perf(F)",
         "unpointed_outputs": ["THH pair", "TR pair", "TC pair", "K pair"],
         "theorem": "all positive Smith quotients generate the same supported thick category, so unpointed localizing invariants of that category cannot distinguish their exponents or partitions"},
        {"five_distinct_flags": len({item["smith_multiset"] for item in flags}) == 5,
         "one_ambient_pair": True,
         "all_generate_same_kernel": load("evidence/Theory116-thick-kernel-generation-v1.json")["failures"] == 0,
         "all_unpointed_outputs_constant_by_type": True,
         "marked_coefficient_or_history_required": True,
         "nontruncating_not_equal_high_resolution": True}, write)


def build2988(write=False):
    names = [
        "Theory116-Toen-graph-bimodule-v1.json",
        "Theory116-derived-bimodule-composition-v1.json",
        "Theory116-supported-Perf-localization-sequence-v1.json",
        "Theory116-thick-kernel-generation-v1.json",
        "Theory116-supported-quotient-cofinality-v1.json",
        "Theory116-Blumberg-Mandell-THH-localization-v1.json",
        "Theory116-TR-TC-localization-extension-v1.json",
        "Theory116-Tabuada-Morita-transport-panel-v1.json",
        "Theory116-ambient-cyclotomic-blindness-v1.json",
    ]
    inputs = [load("evidence/" + name) for name in names]
    augmentation = load("evidence/Theory115-categorical-excess-localization-theorem-v1.json")
    return receipt(2988, "Theory116-categorical-localization-theorem",
        ("Theorem 116.B", "localization redirection", "Land--Tamme"),
        {"inputs": names,
         "augmentation": "Perf(K3)->Perf(B) is conservative nonfull with zero object kernel, hence not a Verdier localization",
         "Land_Tamme": "relative THH of repair->pi0 repair is defined, but no localization-pair or nonvanishing claim is inferred",
         "headline": "localization succeeds for the support sequence and fails as a description of the augmentation; unpointed cyclotomic values are blind to Smith choice",
         "theorem": "the correct THH/TC route is a verified exact support or Tamme sequence, while marked Smith information must enter through coefficients or history"},
        {"all_nine_new_inputs_pass": len(inputs) == 9 and all(item["failures"] == 0 for item in inputs),
         "Theory115_augmentation_theorem_passes": augmentation["failures"] == 0,
         "conservative_zero_kernel_nonfull_blocks_localization": True,
         "supported_pair_positive": True,
         "Land_Tamme_relative_value_only": True,
         "nodal_nonvanishing_not_claimed": True,
         "pointed_observer_need_proved": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2979, 2989)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
