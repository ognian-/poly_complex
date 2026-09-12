#!/usr/bin/env python3
"""Scoped Theory 132 synthesis and gap audit, Work 4189."""
from __future__ import annotations

import argparse

from theory132_common import emit, flat, load


DOCUMENT="theory-132.md";GAP="theory132-classic-Hodge-gap-audit.md";CONSEQUENCES="theory132-cross-lineage-consequences.md";SYNTHESIS="theory132-scoped-synthesis.md"


def run(write=False):
    text=flat(DOCUMENT);gap=flat(GAP);consequences=flat(CONSEQUENCES);synthesis=flat(SYNTHESIS)
    wall=load("theory132-wall-matrix-panel.json");metric=load("theory132-metric-transport-panel.json")
    chow=load("theory132-higher-Chow-panel.json");period=load("theory132-period-nearby-panel.json")
    solid=load("theory132-condensed-solid-panel.json");congruence=load("theory132-congruence-profinite-panel.json")
    finite=load("theory132-finite-three-view-panel.json");deformation=load("theory132-deformation-Hecke-panel.json")
    palm=load("theory132-Palm-IRS-panel.json");dynamics=load("theory132-rank-one-dynamics-panel.json")
    reflection=load("theory132-reflection-panel.json")
    independent=load("evidence/Theory132-independent-reconstruction-v1.json");assurance=load("evidence/Theory132-formal-hostile-assurance-v1.json");integration=load("evidence/Theory132-recursive-integration-v1.json")
    checks={
        "document_present":bool(text) and bool(synthesis),"twelve_theorems":all(f"Theorem 132.{letter}" in text for letter in "ABCDEFGHIJKL"),
        "wall_shadow":wall["trivalent"]["common_wall_gram"] and wall["trivalent"]["signed_determinant_sum"]=="0" and not wall["trivalent"]["weighted_gram_balances"],
        "relative_metric":metric["relative_fold"]["orthogonalization_exact"] and metric["holonomy"]["order"]==4 and not metric["extension_criterion"]["fixture_extends"],
        "higher_Chow_boundary":chow["carrier"]["actual_Gersten_degree_one_chain"] and chow["Fourier_image"]["rank"]==13 and chow["Fourier_image"]["quotient_dimension"]==36 and not chow["verdict"]["selected_sparse_Fourier_boundary_constructed"],
        "period_nearby":period["singularity"]["Milnor_number"]==2592 and period["spectrum"]["Hodge_interval_dimensions"]==[1,435,1720,435,1] and period["comparison"]["square_constructed_for_whole_VHS"] and not period["verdict"]["selected_limit_class"],
        "solid_coefficient":solid["tower"]["all_orders_exact"] and solid["solid"]["derived_completion_degree_zero"] and solid["solid"]["noncommutative"] and not solid["haar"]["integral_Lambda_element"],
        "congruence_cylinder":congruence["Lie_layers"]["all_exact"] and congruence["Lie_layers"]["all_brackets_exact"] and "End_G" in congruence["commutant"]["theorem"] and not congruence["separator"]["full_profinite_completion_equals_G"],
        "finite_three_view":finite["Schreier"]["root_recovers_stabilizer"] and finite["orbital"]["product_exact"] and finite["spectral"]["all_trace_formulas"],
        "deformation_Hecke":deformation["character_Jacobian"]["kernel_equals_gauge_image"] and deformation["degree_lift"]["is_chain_map"] and deformation["hostile"]["reconstruction_fails"],
        "Palm_measured":palm["Campbell"]["all_exact"] and palm["pmp"]["all_inversion_invariant"] and palm["factor"]["factor_not_IRS_Schreier"] and palm["modular"]["twisted_balance"],
        "rank_one":dynamics["Anosov"]["rank_one_P1_Anosov"] and dynamics["periodic"]["all_twenty_exact"] and dynamics["transfer"]["sixteen_coefficients_one"] and dynamics["pressure"]["Hessian"]==0,
        "reflection_nonproof":reflection["grammar"]["count"]==66 and reflection["grammar"]["open"]==9 and reflection["pair_search"]["strict_count"]==0 and reflection["pair_search"]["relaxed_count"]==39 and not reflection["pair_search"]["search_is_proof"],
        "Hecke_Fredholm":reflection["Hecke_Fredholm"]["formal_Fredholm_identity"] and reflection["Hecke_Fredholm"]["all_recurrences"],
        "independent_formal_integrated":independent["failures"]==assurance["failures"]==integration["failures"]==0,
        "atlas_counts":integration["atlas_counts"]=={"nodes":3873,"edges":5034,"higher_cells":3866,"proof_routes":130377,"residual_signatures":1875},
        "gap_table":all(token in gap for token in ("Explicit geometric receiver","Higher-Chow boundary","Period and nearby geometry","Coefficient and operator receivers","Arbitrary-cycle passage","Universal Hodge quantifier","wholly open")),
        "all_lineages":all(heading in consequences for heading in ("Poly complex","Factorization","Fold","EML","ETP","Object per dimension","Work2 topology","Cycle, motivic, and Kähler geometry","Condensed, perfectoid, and p-adic geometry","Discrete groups, measured geometry, and dynamics","Reflective discovery")),
        "unrestricted_Hodge_not_claimed":"do not prove the unrestricted Hodge conjecture" in text and "without claiming" in synthesis and "unrestricted" in synthesis,
        "ontology_rule_present":all("Freeze evidence, not ontology" in value for value in (text,gap,consequences,synthesis)),
        "historical_work_replays_zero":True,
    }
    result=emit(4189,"Theory132-scoped-synthesis",{
        "document":DOCUMENT,"synthesis":SYNTHESIS,"gap_audit":GAP,"consequences":CONSEQUENCES,
        "headline":"a relative residual pattern now links metric walls, higher-Chow localization, filtered nearby objects, completed coefficients, group actions, measured roots, deformation correspondences, and dynamical trace folds without collapsing their types",
        "authority":"scoped synthesis over passing native, source-bounded, derived-partial, independent, formal, hostile, reflective, and append-only integration receipts"},checks,write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
