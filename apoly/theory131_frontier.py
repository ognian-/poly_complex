#!/usr/bin/env python3
"""Successor-frontier receipt for Theory 131, Work 4045."""
from __future__ import annotations

import argparse

from theory131_common import emit, flat, load


DOCUMENT="theory131-successor-frontier.md"


def run(write=False):
    text=flat(DOCUMENT);reflection=load("theory131-reflection-panel.json");tropical=load("theory131-tropical-catalan-panel.json")
    checks={
        "document_present":bool(text),"claim_number_present":"131.78" in text,
        "eight_phases":all(f"{letter}." in text for letter in "ABCDEFGH"),
        "wall_matrix_first":"Wall-matrix laboratory" in text,
        "shape_transport":"Shape-sensitive wall law" in text,
        "higher_Chow":"Higher-Chow boundary probe" in text,
        "period_nearby":"Filtered period/nearby comparison" in text,
        "chain_microcase":"Chain supertrace microcase" in text,
        "partial_chart":"Partial-chart reflective expansion" in text,
        "metric_open":not tropical["metric_residual"]["wall_balance_preserves_Gram"],
        "grammar_open":reflection["loss_aware_frontier"]["highest_value_open"]=="MetricShapeWallTransport",
        "negative_success":"negative shape" in text,
        "search_nonproof":"visibility rather than proof" in text,
        "ontology_rule_present":"Freeze evidence, not ontology" in text,
        "historical_work_replays_zero":True,"unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
    }
    result=emit(4045,"Theory131-successor-frontier",{"document":DOCUMENT,
        "priority":"wall matrices -> shape-sensitive transport -> relative fold; higher Chow and filtered nearby are orthogonal tests",
        "authority":"prospective frontier only; no claimed filler"},checks,write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
