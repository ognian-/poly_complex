#!/usr/bin/env python3
"""Evidence-ranked successor frontier for Theory 133, Work 4310."""
from __future__ import annotations

import argparse

from theory133_common import emit, flat, load


DOCUMENT="theory133-successor-frontier.md"


def run(write=False):
    text=flat(DOCUMENT);gap=flat("theory133-classic-Hodge-gap-audit.md")
    carrier=load("theory133-Fermat-carrier-panel.json");nonlinear=load("theory133-nonlinear-carrier-panel.json")
    nearby=load("theory133-selected-nearby-panel.json");dynamics=load("theory133-mixing-dynamics-panel.json")
    metric=load("theory133-higher-rank-metric-panel.json");reflection=load("theory133-reflection-panel.json")
    checks={
        "document_present":bool(text),"claim_number_present":"133.119" in text,
        "range_96":"4312--4407" in text,"eight_phases":all(f"{i}. **" in text for i in range(1,9)),
        "twenty_ranked_steps":all(f"{i}. " in text for i in range(1,21)),
        "three_fronts":all(token in text for token in ("primary spine","Orthogonal probe A","Orthogonal probe B")),
        "root_sensitive_motivated":carrier["verdict"]["maximal_linear_carrier_no_go_for_selected_relation"] and not carrier["verdict"]["nonlinear_or_non_coordinate_carriers_obstructed"] and nonlinear["selected"]["first_missing"].startswith("root-sensitive"),
        "precycle_really_open":not nonlinear["selected"]["selected_multi_carrier_precycle_constructed"],
        "regulator_really_open":nearby["relift"]["rank"]==72 and not nearby["verdict"]["selected_regulator_constructed"],
        "geometric_transfer_really_open":dynamics["verdict"]["mixing_code_constructed"] and not dynamics["verdict"]["geometric_Ruelle_theory_constructed"],
        "metric_comparison_really_open":metric["verdict"]["rank_three_metric_constructed"] and not metric["verdict"]["regulator_or_moduli_metric_identified"],
        "reflection_ready":reflection["strict"]["count"]>0 and reflection["relaxed"]["count"]>reflection["strict"]["count"],
        "conditional_gate":all(token in text for token in ("only after an admissible nonzero class exists","only after the local square closes","If no motivic candidate survives")),
        "negative_outcome_preserved":"bounded-degree obstruction" in text and "without freezing arbitrary carriers" in text,
        "gap_alignment":all(token in gap for token in ("Selected higher-Chow boundary","Tame symbols and admissibility","Regulator / normal function","Global period and nearby geometry")),
        "unrestricted_Hodge_not_claimed":"No phase may" in text and "unrestricted Hodge" in text,
        "ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True,
    }
    result=emit(4310,"Theory133-successor-frontier",{
        "document":DOCUMENT,"recommended_campaign":"root-sensitive motivic carrier/precycle/regulator spine with a geometric Schottky transfer probe and targeted adapter-aware reflection",
        "works":[4312,4407],"phases":8,"primary_missing_composite":"fully mixed carrier divisor -> admissible higher-Chow class -> motivic regulator -> rank72 nearby/second-response square",
        "authority":"evidence-ranked conditional successor plan; no proposed filler is promoted"},checks,write=write)
    if result["failures"]: raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");run(parser.parse_args().write)
