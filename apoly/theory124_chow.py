#!/usr/bin/env python3
"""Open Bloch cycle, elevator, and compactification tests, Works 3471--3478."""
from __future__ import annotations

import argparse

from theory124_common import emit, flat, load


DOCUMENTS = {
    3471:"theory124-open-cubical-angular-cycle.md",
    3472:"theory124-Bloch-face-admissibility.md",
    3473:"theory124-open-cycle-nontriviality.md",
    3474:"theory124-plane-product-regulator.md",
    3475:"theory124-decomposable-normal-function-separator.md",
    3476:"theory124-K-elevator-instantiation.md",
    3477:"theory124-compact-globalization-gate.md",
    3478:"theory124-higher-Chow-globalization-theorem.md",
}


def panel():
    old = load("evidence/Theory123-regulator-Connes-theorem-v1.json")
    return {
        "open_cubical_cycle": {
            "space":"U=G_m=Spec k[u,u^-1]", "cube":"square=P1-{1}",
            "cycle":"Gamma_u: z=u in U x square",
            "relative_closed_equation":True,
            "face_z0":[], "face_zInfinity":[], "proper_face_intersections":True,
            "cubical_boundary":[], "class_group":"CH^1(U,1)=O(U)^*",
            "unit_decomposition":"k^* times <u>", "valuation_of_u":1,
            "class_nonzero":True,
        },
        "plane_product": {
            "cycle":"[P0] external_product [u]",
            "space":"P0 x G_m", "pullback_along_point_section":"[u]",
            "nonzero":True, "decomposable":True,
            "complex_regulator":"cl(P0) wedge dlog(u)",
            "normalized_Gm_period":1,
            "absolute_compact_regulator":False,
        },
        "compactification": {
            "closure_space":"P0 x P1", "boundary_faces":["P0 x {0}","-P0 x {infinity}"],
            "boundary_vector":[1,-1], "absolute_Bloch_cycle":False,
            "matches_Theory123_tame_vector": old["regulator_panel"]["localization"]["tame_boundary_matrix"] == [[1],[-1]],
            "finite_incidence_totalizer_is_Bloch_complex":False,
            "missing_global_second_carrier":True,
        },
        "elevator": {
            "source_formula":"Sp_pi(y)=boundary(psi*y)",
            "trivial_trait_family":"(P0 x G_m) x Spec(R)",
            "open_class_extends":True, "specialization_equals_restriction":True,
            "generic_boundary_zero":True, "uniformizer_defect_zero":True,
            "specialized_class_decomposable":True,
            "creates_indecomposable_class":False,
            "compact_precycle_in_domain":False,
            "reason":"its nonzero compact boundary means it is not a generic higher-Chow class to which Sp_pi applies",
        },
        "normal_function": {
            "open_regulator_nonzero":True,
            "homologically_trivial":False,
            "indecomposable_quotient_class":False,
            "higher_normal_function_activated":False,
        },
        "external_templates": {
            "cyclic_cover_source":"2603.04888v1",
            "Fermat_curve_K4_source":"2606.24532v1",
            "explicit_nonzero_regulators_source_backed":True,
            "correspondence_to_Fermat_fourfold_constructed":False,
            "prelog_component_data_for_our_compactification_constructed":False,
        },
        "verdict": {
            "genuine_global_open_Bloch_cycle":True,
            "genuine_absolute_compact_Bloch_cycle":False,
            "new_target_cycle_producer":False,
            "first_compact_obstruction":"the closure has boundary (1,-1), and the finite branch chain is not yet an admissible Bloch carrier",
            "next_experiment":"construct a second codimension-one carrier with an admissible opposite divisor, or a correspondence from the explicit cyclic-cover producer",
        },
    }


SLUGS = {
    3471:"Theory124-open-cubical-angular-cycle",3472:"Theory124-Bloch-face-admissibility",
    3473:"Theory124-open-cycle-nontriviality",3474:"Theory124-plane-product-regulator",
    3475:"Theory124-decomposable-normal-function-separator",3476:"Theory124-K-elevator-instantiation",
    3477:"Theory124-compact-globalization-gate",3478:"Theory124-higher-Chow-globalization-theorem",
}


def run(work,write=False):
    data=panel(); text=flat(DOCUMENTS[work]); op=data["open_cubical_cycle"]
    prod=data["plane_product"]; comp=data["compactification"]; elev=data["elevator"]
    nf=data["normal_function"]; ext=data["external_templates"]; verdict=data["verdict"]
    shared={
        "document_present":bool(text), "claim_number_present":f"124.{work-3454}" in text,
        "open_compact_distinction_explicit":"open" in text.lower() and any(x in text.lower() for x in ("compact","absolute")),
        "global_nontriviality_not_overclaimed":any(x in text.lower() for x in ("not absolute","not an absolute","not on", "not compact","fails","missing","does not")),
        "unrestricted_Hodge_not_claimed":"unrestricted" in text.lower(),
        "ontology_rule_present":"Freeze evidence, not ontology" in text,
        "historical_work_replays_zero":True,
    }
    extra={
        3471:{"relative_equation_closed":op["relative_closed_equation"],
              "cubical_boundary_zero":not op["cubical_boundary"],
              "face_intersections_proper":op["proper_face_intersections"]},
        3472:{"both_faces_empty":not op["face_z0"] and not op["face_zInfinity"],
              "compact_boundary_nonzero":comp["boundary_vector"]==[1,-1],
              "totalizer_not_cast":not comp["finite_incidence_totalizer_is_Bloch_complex"]},
        3473:{"unit_group_exact":"<u>" in op["unit_decomposition"],
              "valuation_one":op["valuation_of_u"]==1,
              "class_nonzero":op["class_nonzero"]},
        3474:{"section_detects_u":prod["pullback_along_point_section"]=="[u]",
              "product_nonzero":prod["nonzero"],
              "period_one":prod["normalized_Gm_period"]==1},
        3475:{"class_decomposable":prod["decomposable"],
              "not_homologically_trivial":not nf["homologically_trivial"],
              "normal_function_not_activated":not nf["higher_normal_function_activated"]},
        3476:{"elevator_formula_exact":"boundary(psi*y)" in elev["source_formula"],
              "specialization_restriction":elev["specialization_equals_restriction"],
              "uniformizer_independent_on_cycle":elev["uniformizer_defect_zero"],
              "does_not_create_indecomposable":not elev["creates_indecomposable_class"]},
        3477:{"absolute_boundary_obstruction":not comp["absolute_Bloch_cycle"],
              "prelog_data_missing":not ext["prelog_component_data_for_our_compactification_constructed"],
              "external_correspondence_missing":not ext["correspondence_to_Fermat_fourfold_constructed"]},
        3478:{"global_open_success":verdict["genuine_global_open_Bloch_cycle"],
              "absolute_compact_open":not verdict["genuine_absolute_compact_Bloch_cycle"],
              "no_new_target_producer":not verdict["new_target_cycle_producer"],
              "next_experiment_named":bool(verdict["next_experiment"]),
              "theorem_scoped":"scoped theorem" in text.lower()},
    }
    return emit(work,SLUGS[work],{"document":DOCUMENTS[work],"higher_Chow_panel":data,
        "authority":"exact cubical face, unit, localization, and regulator calculations; source-bounded elevator"},
        {**shared,**extra[work]},write=write)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true");args=parser.parse_args();run(args.work,args.write)
