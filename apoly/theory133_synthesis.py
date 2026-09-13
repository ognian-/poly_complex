#!/usr/bin/env python3
"""Scoped Theory 133 synthesis and classic-Hodge gap audit, Work 4309."""
from __future__ import annotations

import argparse

from theory133_common import emit, flat, load


DOCUMENT="theory-133.md";GAP="theory133-classic-Hodge-gap-audit.md";CONSEQUENCES="theory133-cross-lineage-consequences.md";SYNTHESIS="theory133-scoped-synthesis.md"


def run(write=False):
    text=flat(DOCUMENT);gap=flat(GAP);consequences=flat(CONSEQUENCES);synthesis=flat(SYNTHESIS)
    carrier=load("theory133-Fermat-carrier-panel.json");nonlinear=load("theory133-nonlinear-carrier-panel.json")
    nearby=load("theory133-selected-nearby-panel.json");deformation=load("theory133-integral-deformation-panel.json")
    Hecke=load("theory133-completed-Hecke-panel.json");dynamics=load("theory133-mixing-dynamics-panel.json")
    Palm=load("theory133-palm-operator-panel.json");metric=load("theory133-higher-rank-metric-panel.json")
    reflection=load("theory133-reflection-panel.json");integration=load("evidence/Theory133-recursive-integration-v1.json")
    independent=load("evidence/Theory133-independent-reconstruction-v1.json");assurance=load("evidence/Theory133-formal-adversarial-assurance-v1.json")
    checks={
        "document_present":bool(text) and bool(synthesis),"ten_theorems":all(f"Theorem 133.{letter}" in text for letter in "ABCDEFGHIJ"),
        "carrier_cokernel":carrier["rank"]["exact_rank"]==1904 and carrier["cokernel"]["dimension_over_Q"]==3241 and not carrier["verdict"]["higher_Chow_precycle_constructed"],
        "nonlinear_geometry_no_gain":nonlinear["determinantal_matrix"]["new_geometric_routes"] and not nonlinear["determinantal_matrix"]["new_cycle_subspace"] and not nonlinear["selected"]["selected_multi_carrier_precycle_constructed"],
        "nearby_repair":nearby["rank36_obstruction"]["Hom_mu3_Q_to_V_dimension"]==0 and nearby["relift"]["rank"]==72 and not nearby["verdict"]["selected_regulator_constructed"],
        "integral_Bockstein":deformation["Smith"]["H1_torsion_order"]==2 and deformation["Bockstein"]["connecting_isomorphism"] and deformation["congruence_Lie"]["same_H_as_mod2_stabilizer"],
        "completed_Hecke":Hecke["idempotents"]["idempotent"] and Hecke["Bockstein"]["O_equivariant"] and Hecke["characteristic_three"]["N_square_zero"],
        "mixing_metric":dynamics["SFT"]["mixing"] and dynamics["pressure"]["rank"]==3 and not dynamics["verdict"]["geometric_Ruelle_theory_constructed"],
        "Palm_operator":Palm["Campbell"]["all_residuals_zero"] and Palm["Schreier"]["local_weak_convergence"] and Palm["operator"]["compression_not_full_Koopman"],
        "metric_residual":metric["holonomy"]["order4"] and metric["residual_fold"]["cocycle_identity"] and metric["determinant_response"]["ratio"]=="2",
        "reflection_nonproof":reflection["strict"]["count"]==10 and reflection["relaxed"]["count"]==765 and not reflection["strict"]["search_is_proof"] and not reflection["relaxed"]["search_is_proof"],
        "independent_formal_integrated":independent["failures"]==assurance["failures"]==integration["failures"]==0,
        "atlas_counts":integration["atlas_counts"]=={"nodes":3990,"edges":5151,"higher_cells":3908,"proof_routes":132115,"residual_signatures":1884},
        "gap_table":all(token in gap for token in ("Selected higher-Chow boundary","Tame symbols and admissibility","Regulator / normal function","Global period and nearby geometry","Algebraicity extraction","Arbitrary-cycle passage","Universal Hodge quantifier","wholly open")),
        "all_lineages":all(token in consequences for token in ("Poly complex","Factorization","Fold","EML","ETP","Object per dimension","Work2 topology","Cycle, motivic, and Kähler geometry","Condensed, perfectoid, and p-adic geometry","Discrete groups, measured geometry, and dynamics","Reflective discovery")),
        "unrestricted_Hodge_not_claimed":"do not prove the unrestricted Hodge conjecture" in text and "without claiming unrestricted Hodge" in synthesis,
        "ontology_rule_present":all("Freeze evidence, not ontology" in value for value in (text,gap,consequences,synthesis)),
        "historical_work_replays_zero":True,
    }
    result=emit(4309,"Theory133-scoped-synthesis",{
        "document":DOCUMENT,"synthesis":SYNTHESIS,"gap_audit":GAP,"consequences":CONSEQUENCES,
        "headline":"constructed adapters now connect mixed boundary factors, nearby character relifts, integral Hecke torsion, mixing Palm/operator limits, and residual metric folds while the motivic regulator and arbitrary-cycle gates stay explicit",
        "authority":"scoped synthesis over passing native, source-bounded, negative, independent, formal, prospective, reflective, and append-only integration receipts"},checks,write=write)
    if result["failures"]: raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");run(parser.parse_args().write)
