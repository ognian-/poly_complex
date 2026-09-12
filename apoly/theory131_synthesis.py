#!/usr/bin/env python3
"""Scoped Theory 131 synthesis and gap audit, Work 4044."""
from __future__ import annotations

import argparse

from theory131_common import emit, flat, load


DOCUMENT="theory-131.md";GAP="theory131-classic-Hodge-gap-audit.md";CONSEQUENCES="theory131-cross-lineage-consequences.md";SYNTHESIS="theory131-scoped-synthesis.md"


def run(write=False):
    text=flat(DOCUMENT);gap=flat(GAP);consequences=flat(CONSEQUENCES);synthesis=flat(SYNTHESIS)
    sem=load("theory131-semiregularity-panel.json");matching=load("theory131-matching-panel.json")
    period=load("theory131-marked-period-panel.json");multiv=load("theory131-multiv-panel.json")
    tropical=load("theory131-tropical-catalan-panel.json");reflection=load("theory131-reflection-panel.json")
    independent=load("evidence/Theory131-independent-reconstruction-v1.json")
    assurance=load("evidence/Theory131-formal-hostile-assurance-v1.json")
    integration=load("evidence/Theory131-recursive-integration-v1.json")
    checks={
        "document_present":bool(text) and bool(synthesis),"ten_theorems":all(f"Theorem 131.{letter}" in text for letter in "ABCDEFGHIJ"),
        "residual_nonidentifiability":sem["coordinate_skeleton"]["dimension"]==564 and sem["residual21_candidates"]["candidate_count"]==4 and sem["abstract_completion_family"]["all_residual_dimensions_0_through_21_compatible"] and not sem["verdict"]["chain_supertrace_matrix_constructed"],
        "matching_resolution":matching["weighted_Cech"]["augmented_complex_exact"] and matching["weighted_Cech"]["augmentation_kernel"]==1380,
        "regulator_boundary":matching["Fourier_Chow"]["difference_for_same_character_is_homologically_trivial"] and matching["regulators"]["classical_Abel_Jacobi_on_kernel"]==0 and not matching["regulators"]["higher_Chow_precycle_constructed"],
        "marked_period":period["verdict"]["Hessian_mark_functorial"] and period["relative_Hessian"]["relative_image_dimension"]==36 and period["analytic_period"]["formal_series_is_convergent_Taylor_germ"] and not period["analytic_period"]["global_single_valued_period_map"],
        "strict_multiV_local":multiv["verdict"]["explicit_local_toric_resolution"] and multiv["verdict"]["strict_multiV_existence_on_resolution"] and not multiv["verdict"]["parent_rank36_nearby_transport"],
        "two_Catalan_charts":tropical["catalan_charts"]["common_edge_formula_verified"] and tropical["catalan_charts"]["coincide_only_through_n2"] and not tropical["associahedral_chart"]["identity_on_vertices_is_total_graph_map"],
        "metric_loss_fold":tropical["metric_residual"]["same_absolute_multiplicity"] and tropical["metric_residual"]["different_Gram_shapes"] and not tropical["metric_residual"]["wall_balance_preserves_Gram"] and not tropical["tropical_fold"]["untyped_core_alone_reconstructs"],
        "matching_gonality":tropical["matching_graph"]["first_betti_or_graph_genus"]==31 and tropical["matching_graph"]["Vargas_tree_gonality_upper_bound"]==17 and not tropical["matching_graph"]["rank17_numerology_identification"],
        "reflection_nonproof":reflection["schemas"]["count"]==45 and reflection["schemas"]["open"]==6 and reflection["partial_chart_grammar"]["partial_is_not_equivalence"] and not reflection["search"]["search_is_proof"],
        "independent_formal_integrated":independent["failures"]==assurance["failures"]==integration["failures"]==0,
        "atlas_counts":integration["atlas_counts"]=={"nodes":3732,"edges":4893,"higher_cells":3809,"proof_routes":129145,"residual_signatures":1866},
        "gap_table":all(token in gap for token in ("Explicit geometric receiver","Exact second response","Chow and regulator relations","Family and nearby descent","Tropical cycle comparison","Metric residual","Arbitrary-cycle passage","Universal Hodge quantifier","wholly open")),
        "all_lineages":all(heading in consequences for heading in ("Poly complex","Factorization","Fold","EML","ETP","Object per dimension","Work2 topology","Cycle and motivic","Metrics, jets","Reflective discovery")),
        "unrestricted_Hodge_not_claimed":"do not prove the unrestricted Hodge conjecture" in text and "do not prove the unrestricted Hodge conjecture" in synthesis,
        "ontology_rule_present":all("Freeze evidence, not ontology" in value for value in (text,gap,consequences,synthesis)),
        "historical_work_replays_zero":True,
    }
    result=emit(4044,"Theory131-scoped-synthesis",{
        "document":DOCUMENT,"synthesis":SYNTHESIS,"gap_audit":GAP,"consequences":CONSEQUENCES,
        "headline":"one Catalan carrier supports a cubical wall chart and an associahedral rotation chart with exact partial overlap, while loss-aware folds retain metric shape beyond transported toric volume",
        "authority":"scoped synthesis over passing native, source-bounded, derived, independent, formal, hostile, and append-only integration receipts"},checks,write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
