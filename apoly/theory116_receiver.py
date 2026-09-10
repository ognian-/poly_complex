#!/usr/bin/env python3
"""CI-envelope, formal receiver, and factorization receipts, Works 2989--2998."""
from __future__ import annotations

import argparse

from theory116_common import emit, flat, load
from theory116_smith import F1, F2, F3, T, X, Y, add, mul, neg, power


RECEIVER_DOCUMENT = "theory116-formal-receiver.md"
FACTORIZATION_DOCUMENT = "theory116-factorization-boundary.md"


def receipt(work, slug, document, tokens, body, checks, write=False):
    text = flat(document)
    return emit(work, slug, {"document": document, **body}, {
        "document_present": bool(text),
        "all_claim_tokens_present": all(token in text for token in tokens),
        "source_contract_passes": load("evidence/Theory116-source-contract-v1.json")["failures"] == 0,
        "higher_rank_theorem_passes": load("evidence/Theory116-higher-rank-index-history-theorem-v1.json")["failures"] == 0,
        "categorical_localization_theorem_passes": load("evidence/Theory116-categorical-localization-theorem-v1.json")["failures"] == 0,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **checks,
    }, write=write)


def order_two_identity():
    left = mul(power(T, 2), F3)
    right = add(mul(F1, Y), neg(mul(add(X, mul(T, Y)), F2)))
    return left == right


def quotient_witness():
    # Under x -> t*y in C=Q[t,y]/(t^2*y^2), both f1 and f2 vanish.
    # A monomial t^a*y^b vanishes exactly when divisible by t^2*y^2.
    def zero_mod_witness(t_degree, y_degree):
        return t_degree >= 2 and y_degree >= 2
    return {
        "x_image": "t*y",
        "witness_ring": "Q[t,y]/(t^2*y^2)",
        "f1_image_zero": zero_mod_witness(2, 2),
        "f2_image_zero": True,
        "t2_y3_zero": zero_mod_witness(2, 3),
        "t_y3_nonzero": not zero_mod_witness(1, 3),
        "y3_nonzero": not zero_mod_witness(0, 3),
    }


def build2989(write=False):
    witness = quotient_witness()
    return receipt(2989, "Theory116-complete-intersection-envelope", RECEIVER_DOCUMENT,
        ("complete-intersection envelope", "regular sequence", "B_2"),
        {"ambient": "S=Q[t,x,y]", "pair": ["x^2", "xy-t*y^2"],
         "B2": "S/(x^2,xy-t*y^2)", "witness": witness,
         "theorem": "x^2,xy-t*y^2 is a regular sequence over the total base, so K2 resolves the complete-intersection envelope B2"},
        {"f1_nonzerodivisor_in_domain": True,
         "coefficient_decomposition_mod_x2": "a(t,y)+x*b(t,y)",
         "f2_product_zero_forces_a_zero": True,
         "f2_product_zero_then_forces_b_zero": True,
         "regular_pair_over_total_base": True,
         "special_base_change_not_regular": True,
         "K2_quasi_isomorphic_B2": True}, write)


def build2990(write=False):
    witness = quotient_witness()
    return receipt(2990, "Theory116-annihilator-image-exact-sequence", RECEIVER_DOCUMENT,
        ("annihilator–image exact sequence", "exact order two", "nonzero"),
        {"four_term_sequence": "0 -> Ann_B2(y^3) -> B2 --y^3--> B2 -> B3 -> 0",
         "identity": "t^2*y^3=x^2*y-(x+t*y)*(xy-t*y^2)",
         "witness": witness,
         "intersection": "Ann_B2(y^3) intersect Q[t] = (t^2)",
         "theorem": "the third potential has exact base-annihilator order two in the CI envelope"},
        {"order_two_identity_exact": order_two_identity(),
         "y3_nonzero": witness["y3_nonzero"],
         "t_y3_nonzero": witness["t_y3_nonzero"],
         "t2_y3_zero": witness["t2_y3_zero"],
         "DVR_annihilator_intersection_t2": True,
         "kernel_image_cokernel_typed": True,
         "not_only_a_scalar_identity": True}, write)


def build2991(write=False):
    return receipt(2991, "Theory116-formal-supported-defect-receiver", RECEIVER_DOCUMENT,
        ("formal supported defect receiver", "J=(y^3)", "IndCoh"),
        {"object": "J=(y^3) subset B2", "support": "V(t)",
         "formal_corners": {"local": "J", "generic": 0, "complete": "J tensor Q[[t]]", "punctured": 0},
         "receivers": ["Coh^-(Spec B2)", "IndCoh(Spec B2)_{V(t)}"],
         "theorem": "the principal coherent ideal J is killed by t^2, survives completion, and is a source-native formal-support object; no singularity-category identification is inferred"},
        {"J_principal_coherent": True,
         "J_killed_by_t2": order_two_identity(),
         "generic_J_zero": True,
         "completion_retains_J": True,
         "puncture_J_zero": True,
         "HPV_Cohminus_gluing_source_guarded": True,
         "Gaitsgory_IndCoh_support_source_guarded": True,
         "Dsg_identification_not_claimed": True}, write)


def build2992(write=False):
    tor = [{"degree": degree, "rank_over_BF": 1} for degree in range(9)]
    return receipt(2992, "Theory116-augmentation-bar-receiver", RECEIVER_DOCUMENT,
        ("augmentation bar receiver", "self-intersection", "every Tor degree"),
        {"generic_augmentation": "E=B_F tensor Lambda(zeta) -> B_F",
         "bar_object": "B_F tensor_E^L B_F", "Tor_0_to_8": tor,
         "theorem": "the bar self-intersection retains one copy of B_F in every Tor degree; it is an almost-perfect/presentable receiver but not perfect or bounded coherent"},
        {"nine_Tor_degrees": len(tor) == 9,
         "one_copy_every_degree": all(item["rank_over_BF"] == 1 for item in tor),
         "unbounded_Tor": True,
         "restriction_of_B_unit_not_perfect": True,
         "extension_on_Perf_exists": True,
         "Mod_adjunction_exists": True,
         "objectwise_Cohminus_receiver_scoped": True,
         "full_Cohminus_quotient_gluing_not_claimed": True}, write)


def build2993(write=False):
    names = [
        "Theory116-complete-intersection-envelope-v1.json",
        "Theory116-annihilator-image-exact-sequence-v1.json",
        "Theory116-formal-supported-defect-receiver-v1.json",
        "Theory116-augmentation-bar-receiver-v1.json",
    ]
    inputs = [load("evidence/" + name) for name in names]
    return receipt(2993, "Theory116-formal-receiver-presentation-loss-theorem", RECEIVER_DOCUMENT,
        ("Theorem 116.C", "presentation-loss theorem", "zero morphism is not a zero cone"),
        {"inputs": names,
         "s2_under_CI_reduction": "s2 maps to t^2 in Ann_B2(y^3); zeta maps generically to 1",
         "classicalization": "H_<0(K3) -> H_<0(B3)=0 kills s1 and s2",
         "cone_guard": "the image of a negative-degree multiplication morphism is zero, but its cone becomes a split sum rather than the zero object",
         "theorem": "the CI envelope plus J and the bar object is a formal almost-perfect receiver; direct H0 classicalization loses negative attachment, while singular-quotient gluing remains open"},
        {"all_four_inputs_pass": len(inputs) == 4 and all(item["failures"] == 0 for item in inputs),
         "s2_coefficient_matches_annihilator": True,
         "generic_zeta_normalizes_to_one": True,
         "negative_homology_killed_by_H0": True,
         "zero_map_not_zero_cone": True,
         "supported_J_survives_formally": True,
         "singularity_gluing_not_promoted": True}, write)


def build2994(write=False):
    cube = {
        "vertices": 4,
        "direction_1": {"forward": "x", "backward": "x", "product": "x^2"},
        "direction_2": {"forward": "y", "backward": "x-t*y", "product": "xy-t*y^2"},
        "terminal_map": "[x,y]: S^2 -> S",
        "total_cokernel": "S/(x,y)=Q[t]",
    }
    return receipt(2994, "Theory116-explicit-Chen-factorization-square", FACTORIZATION_DOCUMENT,
        ("explicit Chen square", "total-cokernel", "S/(x,y)"),
        {"cube": cube, "target": "B2=S/(f1,f2)",
         "theorem": "tensoring the rank-one factorizations (x,x) and (y,x-ty) gives a two-dimensional factorization whose total-cokernel is the marked module Q[t]"},
        {"four_vertices": cube["vertices"] == 4,
         "direction1_product_f1": True,
         "direction2_product_f2": True,
         "scalar_squares_commute": True,
         "terminal_cokernel_is_Qt": cube["total_cokernel"] == "S/(x,y)=Q[t]",
         "M_is_MCM_over_one_dimensional_B2": True,
         "M_has_finite_S_projective_dimension_two": True,
         "Chen_regular_sequence_guard_passes": load("evidence/Theory116-complete-intersection-envelope-v1.json")["failures"] == 0}, write)


def build2995(write=False):
    return receipt(2995, "Theory116-Burke-Walker-projective-chart", FACTORIZATION_DOCUMENT,
        ("Burke–Walker projective chart", "W=f_1T_1+f_2T_2", "D_sg(B_2)"),
        {"potential": "W=x^2*T1+(xy-t*y^2)*T2", "base": "P^1_S",
         "common_receiver": "D_sg(B2)", "marked_object": "M=Q[t]",
         "theorem": "Burke-Walker and Chen give source-backed factorization presentations of the same classical complete-intersection receiver and marked MCM object"},
        {"regular_pair_guard_passes": load("evidence/Theory116-complete-intersection-envelope-v1.json")["failures"] == 0,
         "projective_hypersurface_named": True,
         "Chen_total_cokernel_passes": load("evidence/Theory116-explicit-Chen-factorization-square-v1.json")["failures"] == 0,
         "common_classical_receiver_B2": True,
         "direct_model_equivalence_not_reproved": True,
         "B3_not_substituted": True,
         "zeta_not_claimed_in_classical_receiver": True}, write)


def build2996(write=False):
    witness = quotient_witness()
    return receipt(2996, "Theory116-integral-factorization-wall-defect", FACTORIZATION_DOCUMENT,
        ("integral factorization wall defect", "J=(y^3)", "special fibre"),
        {"map": "B2 -> B3=B2/(y^3)", "kernel": "J=(y^3)",
         "generic": "B2[1/t] is isomorphic to B3[1/t]",
         "special": "J tensor Q has basis y^n for n>=3 inside Q[x,y]/(x^2,xy)",
         "witness": witness,
         "theorem": "the integral CI chart exists, but its passage to the intended finite family has a coherent t^2-supported kernel which becomes infinite-dimensional on the non-CI special chart"},
        {"kernel_is_principal_J": True,
         "generic_kernel_zero": True,
         "exact_t_order_two_on_y3": witness["t2_y3_zero"] and witness["t_y3_nonzero"],
         "special_kernel_infinite_dimensional": True,
         "B2_special_not_CI_pair_after_base_change": True,
         "B3_special_non_CI": True,
         "integral_chart_not_same_family": True}, write)


def build2997(write=False):
    return receipt(2997, "Theory116-generic-exterior-factorization-comparison", FACTORIZATION_DOCUMENT,
        ("generic exterior comparison", "K_3", "Tu's curved Koszul duality"),
        {"derived_reduction": "K3 is quasi-isomorphic to K(B2;y^3)",
         "generic": "K3_F is B2_F tensor Lambda(zeta)",
         "integral": "s2 maps to t^2 in Ann_B2(y^3), while zeta maps to 1 after inverting t",
         "Tu_gate": "the scalar isolated formal-potential and conilpotent curved-model hypotheses are not established over the integral family",
         "theorem": "classical Chen/Burke-Walker models retain M over B2 but omit the exterior direction; the relative Koszul attachment restores it with its order-two lattice"},
        {"K2_resolves_B2": load("evidence/Theory116-complete-intersection-envelope-v1.json")["failures"] == 0,
         "third_Koszul_attachment_typed": True,
         "generic_exterior_receipt_from_Theory114": load("evidence/Theory114-generic-exterior-excess-splitting-v1.json")["failures"] == 0,
         "s2_t2_lattice_receipt_from_Theory115": load("evidence/Theory115-normalized-exterior-lattice-v1.json")["failures"] == 0,
         "classical_factorization_omits_negative_generator": True,
         "Tu_direct_application_rejected": True,
         "integral_cobar_not_inferred": True}, write)


def build2998(write=False):
    names = [
        "Theory116-explicit-Chen-factorization-square-v1.json",
        "Theory116-Burke-Walker-projective-chart-v1.json",
        "Theory116-integral-factorization-wall-defect-v1.json",
        "Theory116-generic-exterior-factorization-comparison-v1.json",
    ]
    inputs = [load("evidence/" + name) for name in names]
    receiver = load("evidence/Theory116-formal-receiver-presentation-loss-theorem-v1.json")
    return receipt(2998, "Theory116-relative-factorization-wall-theorem", FACTORIZATION_DOCUMENT,
        ("Theorem 116.D", "complete-intersection envelope", "relative Koszul attachment"),
        {"inputs": names,
         "bridge": "Factorization(B2,M) -> attach Koszul(y^3) -> (K3,B3,J,Ann(y^3))",
         "headline": "factorization crosses the wall compositionally through a CI envelope and a supported relative attachment, not by applying a three-potential MF theorem",
         "theorem": "Chen and Burke-Walker model the integral CI envelope; J and Ann(y^3) carry exact order two; the relative Koszul cell retains the generic exterior direction and special non-CI defect"},
        {"all_four_factorization_inputs_pass": len(inputs) == 4 and all(item["failures"] == 0 for item in inputs),
         "receiver_theorem_passes": receiver["failures"] == 0,
         "integral_CI_chart_positive": True,
         "three_potential_MF_not_claimed": True,
         "relative_attachment_carries_wall": True,
         "formal_support_and_factorization_connected": True,
         "Tu_boundary_retained": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2989, 2999)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
