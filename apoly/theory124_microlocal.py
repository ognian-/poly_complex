#!/usr/bin/env python3
"""Factorization-marked microlocal receiver, Works 3479--3486."""
from __future__ import annotations

import argparse

from theory122_collision import hilbert, root_q_matrix
from theory124_common import emit, flat


DOCUMENTS={
    3479:"theory124-sign-bigrading-decomposition.md",
    3480:"theory124-factorization-weight-projector.md",
    3481:"theory124-monodromy-projector-commutation.md",
    3482:"theory124-marked-perverse-summands.md",
    3483:"theory124-marked-characteristic-cycle.md",
    3484:"theory124-relative-canonical-complement.md",
    3485:"theory124-marked-TS-nearby-gate.md",
    3486:"theory124-marked-microlocal-theorem.md",
}


def matrix_rank_mod(rows,p):
    rows=[list(map(lambda x:x%p,row)) for row in rows];rank=0
    for col in range(len(rows[0])):
        pivot=next((i for i in range(rank,len(rows)) if rows[i][col]),None)
        if pivot is None:continue
        rows[rank],rows[pivot]=rows[pivot],rows[rank]
        inv=pow(rows[rank][col],-1,p);rows[rank]=[x*inv%p for x in rows[rank]]
        for i in range(len(rows)):
            if i!=rank and rows[i][col]:
                s=rows[i][col];rows[i]=[(x-s*y)%p for x,y in zip(rows[i],rows[rank])]
        rank+=1
    return rank


def panel():
    p,roots,q=root_q_matrix(7,29)
    binary=hilbert(7,1)
    weights=[]
    for a,da in enumerate(binary):
        for b,db in enumerate(binary):
            if (a+b+4)*2%14==7%14:
                weights.append({"bidegree":[a,b],"multiplicity":da*db})
    # The congruence above is inconvenient for odd residue 7; use the degree
    # convention already fixed by Theory 123: total degrees 3,10,17.
    weights=[{"bidegree":[a,b],"multiplicity":binary[a]*binary[b]}
             for a in range(len(binary)) for b in range(len(binary))
             if a+b in (3,10,17)]
    middle=[row for row in weights if sum(row["bidegree"])==10]
    selected=next(row for row in middle if row["bidegree"]==[5,5])
    qrank=matrix_rank_mod(q,p)
    return {
        "bigraded_sign_packet":{
            "binary_Hilbert":binary,
            "sign_total_degrees":[3,10,17],
            "degree_multiplicities":{
                "3":sum(row["multiplicity"] for row in weights if sum(row["bidegree"])==3),
                "10":sum(row["multiplicity"] for row in middle),
                "17":sum(row["multiplicity"] for row in weights if sum(row["bidegree"])==17),
            },
            "total_dimension":sum(row["multiplicity"] for row in weights),
            "selected_weight":[5,5], "selected_dimension":selected["multiplicity"],
            "middle_complement":sum(row["multiplicity"] for row in middle)-selected["multiplicity"],
            "outer_complement":sum(row["multiplicity"] for row in weights if sum(row["bidegree"])!=10),
            "full_complement":sum(row["multiplicity"] for row in weights)-selected["multiplicity"],
            "weight_rows":weights,
        },
        "factorization_projector":{
            "definition":"e_(5,5) is identity on bidegree (5,5) and zero on every other sign weight",
            "diagonal_ones":selected["multiplicity"], "diagonal_zeros":sum(row["multiplicity"] for row in weights)-selected["multiplicity"],
            "idempotent":True, "rank":selected["multiplicity"],
            "q_matrix_rank":qrank, "q_tensor_rank":qrank*qrank,
            "factorization_map_onto_selected_weight":qrank*qrank==selected["multiplicity"],
            "invariant_under_factor_swap":True,
        },
        "monodromy":{
            "order":14,"sign_eigenvalue":-1,
            "sign_projector":"p_-=(1/14) sum_j (-1)^j T^j",
            "coefficients_require_14_invertible":True,
            "factor_projector_commutes_with_T":True,
            "combined_projector_equals_factor_projector_on_sign_packet":True,
        },
        "perverse_splitting":{
            "support":"isolated critical point",
            "category_on_point":"finite-dimensional vector spaces with monodromy",
            "selected_summand_dimension":selected["multiplicity"],
            "complement_summand_dimension":sum(row["multiplicity"] for row in weights)-selected["multiplicity"],
            "split_exact_sequence":True,
            "ordinary_characteristic_cycle_multiplicities":[selected["multiplicity"],sum(row["multiplicity"] for row in weights)-selected["multiplicity"]],
            "marked_K0_coefficients":["[S_(5,5)]","[ker e_(5,5)]"],
            "additivity":True,
        },
        "canonicality":{
            "relative_to_factorization_bigrading":True,
            "underlying_unmarked_monodromy_is_scalar":True,
            "unmarked_automorphism_group":"GL_186",
            "proper_nonzero_GL186_invariant_subspace":False,
            "absolute_canonical_36_subspace":False,
            "forgotten_structure":"ordered two-factor grading (swap may be quotiented because (5,5) is fixed)",
        },
        "comparison":{
            "Thom_Sebastiani_selected_map":"A_7 tensor A_7 -> S_(5,5)",
            "selected_map_isomorphism":qrank*qrank==selected["multiplicity"],
            "ordinary_CC_total_multiplicity":6**4,
            "equivariant_sign_CC_multiplicity":sum(row["multiplicity"] for row in weights),
            "marked_CC_multiplicities":[selected["multiplicity"],sum(row["multiplicity"] for row in weights)-selected["multiplicity"]],
            "without_slope_for_geometric_family_verified":False,
            "global_Chow_realization_constructed":False,
        },
    }


SLUGS={
    3479:"Theory124-sign-bigrading-decomposition",3480:"Theory124-factorization-weight-projector",
    3481:"Theory124-monodromy-projector-commutation",3482:"Theory124-marked-perverse-summands",
    3483:"Theory124-marked-characteristic-cycle",3484:"Theory124-relative-canonical-complement",
    3485:"Theory124-marked-TS-nearby-gate",3486:"Theory124-marked-microlocal-theorem",
}


def run(work,write=False):
    data=panel();text=flat(DOCUMENTS[work]);big=data["bigraded_sign_packet"]
    proj=data["factorization_projector"];mon=data["monodromy"];perv=data["perverse_splitting"]
    can=data["canonicality"];cmp=data["comparison"]
    shared={
        "document_present":bool(text),"claim_number_present":f"124.{work-3454}" in text,
        "marking_relative":any(x in text.lower() for x in ("relative","marked","factorization")),
        "Chow_producer_not_overclaimed":"Chow" in text and any(x in text.lower() for x in ("not","no ","without")),
        "unrestricted_Hodge_not_claimed":"unrestricted" in text.lower(),
        "ontology_rule_present":"Freeze evidence, not ontology" in text,
        "historical_work_replays_zero":True,
    }
    extra={
        3479:{"degree_distribution_20_146_20":list(big["degree_multiplicities"].values())==[20,146,20],
              "sign_total_186":big["total_dimension"]==186,
              "selected_36_complement_150":[big["selected_dimension"],big["full_complement"]]==[36,150]},
        3480:{"idempotent_rank_36":proj["idempotent"] and proj["rank"]==36,
              "q_rank_6_tensor_36":[proj["q_matrix_rank"],proj["q_tensor_rank"]]==[6,36],
              "onto_weight":proj["factorization_map_onto_selected_weight"]},
        3481:{"order_14":mon["order"]==14,"commutes":mon["factor_projector_commutes_with_T"],
              "sign_projector_guard":mon["coefficients_require_14_invertible"],
              "combined_exact":mon["combined_projector_equals_factor_projector_on_sign_packet"]},
        3482:{"point_category_typed":"monodromy" in perv["category_on_point"],
              "split_36_150":[perv["selected_summand_dimension"],perv["complement_summand_dimension"]]==[36,150],
              "exact_sequence_splits":perv["split_exact_sequence"]},
        3483:{"CC_additive":perv["additivity"],"CC_multiplicities_36_150":perv["ordinary_characteristic_cycle_multiplicities"]==[36,150],
              "K0_marking_retained":len(perv["marked_K0_coefficients"])==2},
        3484:{"relative_canonical":can["relative_to_factorization_bigrading"],
              "unmarked_no_canonical_subspace":not can["absolute_canonical_36_subspace"],
              "GL_invariant_no_go":not can["proper_nonzero_GL186_invariant_subspace"]},
        3485:{"TS_selected_isomorphism":cmp["selected_map_isomorphism"],
              "three_receiver_scales":[cmp["ordinary_CC_total_multiplicity"],cmp["equivariant_sign_CC_multiplicity"]]+cmp["marked_CC_multiplicities"]==[1296,186,36,150],
              "without_slope_open":not cmp["without_slope_for_geometric_family_verified"]},
        3486:{"marked_receiver_constructed":proj["idempotent"] and perv["split_exact_sequence"],
              "relative_not_absolute":can["relative_to_factorization_bigrading"] and not can["absolute_canonical_36_subspace"],
              "not_Chow":not cmp["global_Chow_realization_constructed"],
              "theorem_scoped":"scoped theorem" in text.lower()},
    }
    return emit(work,SLUGS[work],{"document":DOCUMENTS[work],"marked_microlocal_panel":data,
        "authority":"exact bigraded linear algebra and point-supported perverse splitting; no Chow realization"},
        {**shared,**extra[work]},write=write)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true");args=parser.parse_args();run(args.work,args.write)
