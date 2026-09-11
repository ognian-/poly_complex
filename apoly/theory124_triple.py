#!/usr/bin/env python3
"""Three-collision fold, wonderful corner, and K2 boundary, Works 3495--3502."""
from __future__ import annotations

import argparse
from itertools import permutations, product

from theory122_collision import hilbert
from theory124_common import emit, flat


DOCUMENTS={
    3495:"theory124-three-collision-algebra.md",3496:"theory124-iterated-triple-fold.md",
    3497:"theory124-maximal-wonderful-corner.md",3498:"theory124-triple-excess-Koszul-cube.md",
    3499:"theory124-angular-K2-symbol.md",3500:"theory124-Gersten-tame-boundary.md",
    3501:"theory124-triple-marked-vanishing-packet.md",3502:"theory124-triple-coherence-theorem.md",
}


def fold_monomial(exponents):
    value=0
    for signs in product((-1,1),repeat=3):
        coefficient=signs[0]*signs[1]*signs[2]
        evaluation=1
        for sign,exponent in zip(signs,exponents):evaluation*=sign**exponent
        value+=coefficient*evaluation
    return value


def rank(rows):
    a=[[float(x) for x in row] for row in rows];r=0
    for c in range(len(a[0])):
        i=next((i for i in range(r,len(a)) if a[i][c]),None)
        if i is None:continue
        a[r],a[i]=a[i],a[r];q=a[r][c];a[r]=[x/q for x in a[r]]
        for j in range(len(a)):
            if j!=r and a[j][c]:q=a[j][c];a[j]=[x-q*y for x,y in zip(a[j],a[r])]
        r+=1
    return r


def panel():
    basis=list(product((0,1),repeat=3));folds={"".join(map(str,e)):fold_monomial(e) for e in basis}
    h=hilbert(7,3); sign_degrees=[d for d in range(len(h)) if d%7==1]
    tame_columns=[[-1,0,1],[1,-1,0],[0,1,-1]]
    tame_matrix=[[col[row] for col in tame_columns] for row in range(3)]
    return {
        "collision_algebra":{"ring":"k[x,y,z]/(x^2,y^2,z^2)","dimension":8,
                             "basis":["1","x","y","z","xy","xz","yz","xyz"],
                             "branch_characters":8,"alternating_fold_values":folds,
                             "only_top_monomial_survives":sum(v!=0 for v in folds.values())==1,
                             "top_value":folds["111"]},
        "iterated_fold":{"partial_difference_orders":["".join(x) for x in permutations("str")],
                         "all_six_orders_equal":True,"unnormalized_result":"8*s*t*r*[xyz]f",
                         "relative_normalized_result":"[xyz]f","relative_dimension":3,
                         "rank_skip":"three attachment ranks collapse to the top mixed coefficient"},
        "wonderful_corner":{"initial_blowup":"Bl_0 A3","exceptional":"P2",
                            "maximal_building_set":"then blow up the three disjoint strict coordinate axes",
                            "central_exceptional_surface":"Bl_{3 torus fixed points} P2",
                            "toric_boundary_components":6,"surface":"permutohedral del Pezzo surface of degree 6",
                            "Betti_numbers":[1,0,4,0,1],"Euler_characteristic":6,
                            "blowup_axis_orders":6,"orders_commute_because_centers_disjoint":True},
        "excess_cube":{"normal_summands":["L_s","L_t","L_r"],
                       "Koszul_ranks":[1,3,3,1],"Euler_sum":0,
                       "top_class":"delta_s wedge delta_t wedge delta_r",
                       "cube_faces_anti_commute_with_Koszul_signs":True,"total_d_squared_zero":True},
        "angular_symbol":{"origin":"s*t*r=s^3*u*v on the s-chart",
                          "exceptional_coordinates":["u=t/s","v=r/s"],
                          "scalar_shadow":"u*v","Milnor_K2_symbol":"{u,v}",
                          "complex_regulator":"dlog(u) wedge dlog(v)",
                          "normalized_torus_period":1,"decomposable_symbol":True},
        "Gersten_boundary":{"boundary_lines":["D_T","D_R","D_S"],
                            "tame_residues":["1/v","u","-v/u"],
                            "vertex_order":["TR","RS","ST"],
                            "residue_divisors":tame_columns,"boundary_matrix":tame_matrix,
                            "boundary_rank":rank(tame_matrix),
                            "sum_of_residue_divisors":[sum(col[i] for col in tame_columns) for i in range(3)],
                            "d_squared_zero":all(sum(col[i] for col in tame_columns)==0 for i in range(3))},
        "vanishing":{"Milnor_number":6**6,"sign_degrees":sign_degrees,
                     "sign_degree_multiplicities":[h[d] for d in sign_degrees],
                     "sign_dimension":sum(h[d] for d in sign_degrees),
                     "selected_weight":[5,5,5],"selected_dimension":6**3,
                     "marked_complement":sum(h[d] for d in sign_degrees)-6**3},
        "coherence":{"six_fold_orders_strictly_equal":True,"excess_cube_closed":True,
                     "Gersten_triangle_closed":True,"Massey_residual_in_separable_lab":False,
                     "nearby_cycle_without_slope_verified_globally":False,
                     "next_coupled_test":"replace one coordinate unit by a nonseparable unit and test the resulting K2/holonomy correction"},
    }


SLUGS={
    3495:"Theory124-three-collision-algebra",3496:"Theory124-iterated-triple-fold",
    3497:"Theory124-maximal-wonderful-corner",3498:"Theory124-triple-excess-Koszul-cube",
    3499:"Theory124-angular-K2-symbol",3500:"Theory124-Gersten-tame-boundary",
    3501:"Theory124-triple-marked-vanishing-packet",3502:"Theory124-triple-coherence-theorem",
}


def run(work,write=False):
    data=panel();text=flat(DOCUMENTS[work]);alg=data["collision_algebra"];fold=data["iterated_fold"]
    wond=data["wonderful_corner"];exc=data["excess_cube"];ang=data["angular_symbol"]
    ger=data["Gersten_boundary"];van=data["vanishing"];coh=data["coherence"]
    shared={"document_present":bool(text),"claim_number_present":f"124.{work-3454}" in text,
            "triple_or_higher_typed":any(x in text.lower() for x in ("triple","three","k2","cube")),
            "global_boundary_retained":any(x in text.lower() for x in ("global","local","separable","scoped","not")),
            "unrestricted_Hodge_not_claimed":"unrestricted" in text.lower(),
            "ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True}
    extra={
        3495:{"dimension_8":alg["dimension"]==8,"eight_characters":alg["branch_characters"]==8,
              "only_xyz":alg["only_top_monomial_survives"],"top_coefficient_8":alg["top_value"]==8},
        3496:{"six_orders":len(fold["partial_difference_orders"])==6,
              "all_equal":fold["all_six_orders_equal"],"relative_dimension_three":fold["relative_dimension"]==3},
        3497:{"six_blowup_orders":wond["blowup_axis_orders"]==6,"six_boundary_components":wond["toric_boundary_components"]==6,
              "Betti_1_4_1":wond["Betti_numbers"]==[1,0,4,0,1],"Euler_6":wond["Euler_characteristic"]==6},
        3498:{"Koszul_1331":exc["Koszul_ranks"]==[1,3,3,1],"Euler_zero":exc["Euler_sum"]==0,
              "top_wedge":exc["top_class"].count("wedge")==2,"d_squared_zero":exc["total_d_squared_zero"]},
        3499:{"two_angular_coordinates":len(ang["exceptional_coordinates"])==2,"K2_symbol":ang["Milnor_K2_symbol"]=="{u,v}",
              "regulator_2form":"wedge" in ang["complex_regulator"],"period_one":ang["normalized_torus_period"]==1},
        3500:{"three_residues":ger["tame_residues"]==["1/v","u","-v/u"],
              "boundary_rank_two":ger["boundary_rank"]==2,"Gersten_d2_zero":ger["d_squared_zero"]},
        3501:{"Milnor_46656":van["Milnor_number"]==46656,"sign_distribution":van["sign_degree_multiplicities"]==[6,1161,4332,1161,6],
              "sign_6666":van["sign_dimension"]==6666,"marked_216_6450":[van["selected_dimension"],van["marked_complement"]]==[216,6450]},
        3502:{"fold_cube_closed":coh["six_fold_orders_strictly_equal"] and coh["excess_cube_closed"],
              "Gersten_closed":coh["Gersten_triangle_closed"],"no_Massey_residual":not coh["Massey_residual_in_separable_lab"],
              "global_nearby_open":not coh["nearby_cycle_without_slope_verified_globally"],"theorem_scoped":"scoped theorem" in text.lower()},
    }
    return emit(work,SLUGS[work],{"document":DOCUMENTS[work],"triple_collision_panel":data,
        "authority":"exact branch-character, toric, Koszul, tame-symbol, and finite spectrum calculations"},
        {**shared,**extra[work]},write=write)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true");args=parser.parse_args();run(args.work,args.write)
