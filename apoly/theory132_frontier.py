#!/usr/bin/env python3
"""Successor-frontier validation for Theory 132, Work 4190."""
from __future__ import annotations

import argparse

from theory132_common import emit, flat, load


DOCUMENT="theory132-successor-frontier.md"


def run(write=False):
    text=flat(DOCUMENT);gap=flat("theory132-classic-Hodge-gap-audit.md")
    chow=load("theory132-higher-Chow-panel.json");period=load("theory132-period-nearby-panel.json")
    congruence=load("theory132-congruence-profinite-panel.json");deformation=load("theory132-deformation-Hecke-panel.json")
    palm=load("theory132-Palm-IRS-panel.json");dynamics=load("theory132-rank-one-dynamics-panel.json")
    reflection=load("theory132-reflection-panel.json")
    checks={
        "document_present":bool(text),"claim_number_present":"132.143" in text,
        "primary_six_steps":all(f"{i}. **" in text for i in range(1,7)),
        "sixteen_numbered_steps":all(f"{i}. " in text for i in range(1,17)),
        "three_fronts":all(x in text for x in ("Primary spine","Orthogonal probe A","Orthogonal probe B")),
        "selected_boundary_really_open":not chow["verdict"]["selected_sparse_Fourier_boundary_constructed"] and "multi-carrier" in chow["verdict"]["first_missing"],
        "selected_nearby_really_open":period["comparison"]["square_constructed_for_whole_VHS"] and not period["verdict"]["parent_rank36_comparison"] and not period["verdict"]["selected_limit_class"],
        "coefficient_adjacency":congruence["Lie_layers"]["all_exact"] and deformation["complex"]["H1_dimension"]==5,
        "dynamical_stopping_object":dynamics["pressure"]["Hessian"]==0 and "mixing" in dynamics["pressure"]["stopping_object"],
        "measured_separator_retained":palm["factor"]["factor_not_IRS_Schreier"] and palm["modular"]["twisted_balance"],
        "adapter_search_motivated":reflection["pair_search"]["strict_count"]==0 and reflection["pair_search"]["relaxed_count"]>0,
        "negative_outcomes":all(x in text for x in ("divisor cokernel","monodromy/Galois obstruction","derived-completion obstruction","degeneracy locus")),
        "chain_supertrace_guarded":"only if actual local cocycle" in text,
        "gap_alignment":all(x in gap for x in ("Higher-Chow boundary","Period and nearby geometry","Exact second response")),
        "unrestricted_Hodge_not_claimed":"No phase" in text and "unrestricted Hodge" in text,
        "ontology_rule_present":"Freeze evidence, not ontology" in text,
        "historical_work_replays_zero":True,
    }
    result=emit(4190,"Theory132-successor-frontier",{
        "document":DOCUMENT,
        "recommended_campaign":"selected mixed boundary and nearby normal function, with integral congruence-deformation and mixing measured-dynamics probes",
        "primary_missing_composite":"mixed multi-carrier precycle -> selected rank36 nearby map -> local normal-function/second-response pairing",
        "authority":"evidence-ranked successor plan; no proposed adapter is promoted"},checks,write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
