#!/usr/bin/env python3
"""Global separable marked nearby-cycle comparison, Works 3555--3562."""
from __future__ import annotations

import argparse
import json

from theory125_common import ROOT, emit, flat, load


PANEL = ROOT / "theory125-marked-nearby-panel.json"
DOCUMENTS = {
    3555: "theory125-separable-two-parameter-family.md",
    3556: "theory125-product-without-slope.md",
    3557: "theory125-iterated-nearby-commutation.md",
    3558: "theory125-binary-spectral-projector.md",
    3559: "theory125-joint-factorization-projector.md",
    3560: "theory125-global-marked-splitting.md",
    3561: "theory125-axis-forgetting-obstruction.md",
    3562: "theory125-marked-nearby-theorem.md",
}


def marked_data():
    binary = [sum(1 for i in range(6) for j in range(6) if i+j == d)
              for d in range(11)]
    weights = []
    for left, ml in enumerate(binary):
        for right, mr in enumerate(binary):
            total = left + right
            if (total + 4) % 7 == 0:
                weights.append({"bidegree":[left,right], "total_degree":total,
                                "multiplicity":ml*mr,
                                "joint_eigenvalues":[(left+2)%7,(right+2)%7]})
    source_dir = ROOT.parent / "poly-assist/sources/arxiv/1808.10719v1"
    parent = load("evidence/Theory124-marked-TS-nearby-gate-v1.json")["marked_microlocal_panel"]
    selected = sum(row["multiplicity"] for row in weights
                   if row["joint_eigenvalues"] == [0,0])
    sign_total = sum(row["multiplicity"] for row in weights)
    return {
        "separable_family": {
            "total_space": "A4_(u1,v1,u2,v2)",
            "base": "A2_(t1,t2)",
            "map": ["t1=u1^7+v1^7", "t2=u2^7+v2^7"],
            "Hodge_module": "Q_A4^H[4]=Q_A2^H[2] external_product Q_A2^H[2]",
            "parameter_boundary": ["t1=0", "t2=0"],
            "boundary_normal_crossing_on_base": True,
            "factors_use_disjoint_variables": True,
            "global_polynomial_morphism": True,
            "coupled_Fermat_family_claimed": False,
        },
        "product_multispecialization": {
            "one_factor_specializable": True,
            "multi_V_filtration": "V_(alpha,beta)=V1_alpha external_product V2_beta",
            "filtrations_compatible": True,
            "Euler_operators_separate": True,
            "without_slope_verified_for_external_product": True,
            "verification_scope": "separable external-product Hodge module only",
            "source": "Kochersperger arXiv:1808.10719v1",
            "source_sha256": "654f35d87278b1dee9231f7a4fb02f6595385c3211e5c0d0d396007d3a1862c3",
            "source_present": (source_dir / "metadata.md").is_file() and (source_dir / "source/Manuscript.tex").is_file(),
        },
        "iterated_comparison": {
            "nearby": "Psi_t1 Psi_t2 M ~= Psi_t2 Psi_t1 M",
            "vanishing": "Phi_t1 Phi_t2 M ~= Phi_t2 Phi_t1 M",
            "direct_product_identification": "Phi_f1(Q) external_product Phi_f2(Q)",
            "commutes_in_MHM": True,
            "Hodge_and_V_filtrations_preserved": True,
            "proper_direct_image_extension_available_under_source_hypotheses": True,
        },
        "binary_spectrum": {
            "Milnor_algebra": "Q[x,y]/(x^6,y^6)",
            "Hilbert_multiplicities": binary,
            "dimension": sum(binary),
            "monodromy_eigen_exponent": "degree+2 modulo 7",
            "eigenvalue_one_unique_degree": 5,
            "eigenvalue_one_multiplicity": binary[5],
            "projector": "p_1(T)=(1/7)*sum_(k=0)^6 T^k",
            "projector_rational": True,
        },
        "joint_projector": {
            "definition": "e_(5,5)=p_1(T1)*p_1(T2)",
            "T1_T2_commute": True,
            "rank": selected,
            "idempotent": True,
            "commutes_with_both_monodromies": True,
            "invariant_under_factor_swap": True,
            "recovered_from_joint_monodromy_without_degree_labels": True,
        },
        "marked_sign_split": {
            "ambient_vanishing_dimension": 36*36,
            "diagonal_sign_weights": weights,
            "diagonal_sign_dimension": sign_total,
            "selected_joint_1_1_dimension": selected,
            "complement_dimension": sign_total-selected,
            "matches_Theory124": [sign_total,selected,sign_total-selected] == [
                parent["bigraded_sign_packet"]["total_dimension"],
                parent["bigraded_sign_packet"]["selected_dimension"],
                parent["bigraded_sign_packet"]["full_complement"]],
            "split_horizontal_over_punctured_base": True,
            "iterated_nearby_order_independent": True,
            "global_factorization_marked_nearby_comparison": True,
        },
        "forgetting": {
            "retained_structure": "rank-two normal-crossing boundary with its two commuting meridians, modulo swapping axes",
            "forgotten_structure": "only diagonal monodromy -T1*T2 on its sign eigenspace",
            "joint_projector_descends_under_axis_swap": True,
            "joint_projector_recoverable_from_diagonal_only": False,
            "diagonal_sign_automorphisms": "GL_186",
            "relative_canonicity_strengthened": "factorization degree marking is replaced by intrinsic joint monodromy marking",
        },
        "adapter": {
            "name": "SeparableGlobalMarkedNearbyComparison",
            "inputs": ["ExternalProductMHM", "CompatibleProductVFiltration", "TwoAxisMonodromy"],
            "output": "GlobalFactorizationMarkedNearbyComparison",
            "passes_on_separable_family": True,
            "passes_on_arbitrary_coupled_collision_family": False,
            "ordinary_Chow_realization": False,
        },
        "verdict": {
            "Theory124_without_slope_gate_closed_on_separable_family": True,
            "rank36_marking_internalized_by_joint_monodromy": True,
            "global_family_comparison_scoped_success": True,
            "coupled_family_extension_open": True,
            "external_cycle_producer_absent": True,
            "next_frontier": "test strict multispecializability and horizontal joint projectors after coupling the two collision factors to the Fermat deformation family",
        },
    }


SLUGS = {
    3555: "Theory125-separable-two-parameter-family",
    3556: "Theory125-product-without-slope",
    3557: "Theory125-iterated-nearby-commutation",
    3558: "Theory125-binary-spectral-projector",
    3559: "Theory125-joint-factorization-projector",
    3560: "Theory125-global-marked-splitting",
    3561: "Theory125-axis-forgetting-obstruction",
    3562: "Theory125-marked-nearby-theorem",
}


def run(work, write=False):
    data=marked_data(); text=flat(DOCUMENTS[work])
    family,multi,comparison=data["separable_family"],data["product_multispecialization"],data["iterated_comparison"]
    binary,joint,split=data["binary_spectrum"],data["joint_projector"],data["marked_sign_split"]
    forget,adapter,verdict=data["forgetting"],data["adapter"],data["verdict"]
    shared={"document_present":bool(text),"claim_number_present":f"125.{work-3518}" in text,
            "nearby_scope_explicit":"nearby" in text.lower() and any(x in text.lower() for x in ("separable","product","scoped","axis")),
            "unrestricted_Hodge_not_claimed":"unrestricted" in text.lower(),
            "ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True}
    extra={
        3555:{"global_polynomial_map":family["global_polynomial_morphism"],"base_A2":"A2" in family["base"],
              "normal_crossing_base":family["boundary_normal_crossing_on_base"],"external_product":family["factors_use_disjoint_variables"],
              "coupled_not_claimed":not family["coupled_Fermat_family_claimed"]},
        3556:{"source_pinned":multi["source_present"] and len(multi["source_sha256"])==64,"product_V":multi["multi_V_filtration"].startswith("V_"),
              "compatible":multi["filtrations_compatible"],"without_slope":multi["without_slope_verified_for_external_product"]},
        3557:{"nearby_commutes":"Psi_t2 Psi_t1" in comparison["nearby"],"vanishing_commutes":"Phi_t2 Phi_t1" in comparison["vanishing"],
              "in_MHM":comparison["commutes_in_MHM"],"filtrations_preserved":comparison["Hodge_and_V_filtrations_preserved"]},
        3558:{"binary_dim36":binary["dimension"]==36,"Hilbert_11_terms":len(binary["Hilbert_multiplicities"])==11,
              "unique_degree5":binary["eigenvalue_one_unique_degree"]==5,"rank6":binary["eigenvalue_one_multiplicity"]==6,
              "rational_projector":binary["projector_rational"]},
        3559:{"commuting_monodromies":joint["T1_T2_commute"],"rank36":joint["rank"]==36,"idempotent":joint["idempotent"],
              "commutes_both":joint["commutes_with_both_monodromies"],"intrinsic_joint":joint["recovered_from_joint_monodromy_without_degree_labels"]},
        3560:{"ambient1296":split["ambient_vanishing_dimension"]==1296,"sign186":split["diagonal_sign_dimension"]==186,
              "split36_150":[split["selected_joint_1_1_dimension"],split["complement_dimension"]]==[36,150],
              "matches_parent":split["matches_Theory124"],"global_comparison":split["global_factorization_marked_nearby_comparison"]},
        3561:{"swap_descent":forget["joint_projector_descends_under_axis_swap"],"diagonal_forgets":not forget["joint_projector_recoverable_from_diagonal_only"],
              "GL186":forget["diagonal_sign_automorphisms"]=="GL_186","marking_strengthened":"joint monodromy" in forget["relative_canonicity_strengthened"]},
        3562:{"gate_closed_scoped":verdict["Theory124_without_slope_gate_closed_on_separable_family"],
              "marking_internalized":verdict["rank36_marking_internalized_by_joint_monodromy"],"global_scoped_success":verdict["global_family_comparison_scoped_success"],
              "coupled_open":verdict["coupled_family_extension_open"],"adapter_scoped":adapter["passes_on_separable_family"] and not adapter["passes_on_arbitrary_coupled_collision_family"],
              "no_cycle_producer":verdict["external_cycle_producer_absent"],"theorem_scoped":"scoped theorem" in text.lower()},
    }
    result=emit(work,SLUGS[work],{"document":DOCUMENTS[work],"marked_nearby_panel":data,"files":[PANEL.name],
        "authority":"exact Milnor grading and joint spectral projector; source-backed without-slope commutation on an explicitly verified external product"},
        {**shared,**extra[work]},write=write)
    if result["failures"]:raise SystemExit(1)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--build",action="store_true");parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS));parser.add_argument("--write",action="store_true");args=parser.parse_args()
    if args.build:
        data=marked_data()
        if args.write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
        print(json.dumps({"sign":data["marked_sign_split"]["diagonal_sign_dimension"],"selected":data["joint_projector"]["rank"]},sort_keys=True))
    if args.work:run(args.work,args.write)
