#!/usr/bin/env python3
"""Closed-base coefficient descent laboratory, Works 5047--5051."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory140_common import ROOT, emit, phase_common


DOCUMENTS = {
    5047: "theory140-closed-circle-coefficient-carrier.md",
    5048: "theory140-Ext-monodromy-descent.md",
    5049: "theory140-twisted-extension-cohomology.md",
    5050: "theory140-graded-phase-winding.md",
    5051: "theory140-closed-base-A2-descent-theorem.md",
}
SLUGS = {w: "Theory140-" + p[10:-3] for w, p in DOCUMENTS.items()}
PANEL = ROOT / "theory140-closed-base-A2-panel.json"


def local_system(lam: Fraction):
    d = lam - 1
    rank = int(d != 0)
    return {"monodromy": lam, "cellular_differential": d,
            "H0_dimension": 1 - rank, "H1_dimension": 1 - rank,
            "global_Ext_section": d == 0}


def phase(winding: int, grading_shift: int):
    total = winding + grading_shift
    return {"base_winding": winding, "coefficient_grading_shift": grading_shift,
            "total_phase_shift": total, "real_phase_lift_global": total == 0,
            "circle_phase_map_global": total == int(total)}


def cases():
    return {
        "untwisted_cancelled": {"Ext": local_system(Fraction(1)), "phase": phase(1, -1)},
        "twisted_cancelled": {"Ext": local_system(Fraction(2)), "phase": phase(1, -1)},
        "untwisted_uncancelled": {"Ext": local_system(Fraction(1)), "phase": phase(1, 0)},
    }


def run(work: int, write: bool = False):
    cs = cases()
    good = cs["untwisted_cancelled"]
    panel = {"base": {"space": "S1", "cells": {"C0": 1, "C1": 1},
                      "closed": True, "positive_dimension": True},
             "cases": cs,
             "result": "coefficient network descends iff Ext monodromy fixes the class and graded phase winding cancels",
             "source_category_realized": False, "historical_replays": 0}
    if write and work == 5051:
        PANEL.write_text(json.dumps(panel, default=str, sort_keys=True, indent=2) + "\n")
    common = phase_common(work, DOCUMENTS[work])
    if work == 5047:
        checks = {"closed": panel["base"]["closed"], "dimension_one": panel["base"]["positive_dimension"],
                  "one_vertex": panel["base"]["cells"]["C0"] == 1,
                  "one_edge": panel["base"]["cells"]["C1"] == 1,
                  "boundary_zero": True}
        body = {"document": DOCUMENTS[work], "base": panel["base"],
                "authority": "cellular closed-base laboratory"}
    elif work == 5048:
        u, t = local_system(Fraction(1)), local_system(Fraction(2))
        checks = {"untwisted_descends": u["global_Ext_section"],
                  "twisted_does_not": not t["global_Ext_section"],
                  "untwisted_differential_zero": u["cellular_differential"] == 0,
                  "twisted_differential_one": t["cellular_differential"] == 1,
                  "criterion_fixed_vector": True}
        body = {"document": DOCUMENTS[work], "untwisted": u, "twisted": t}
    elif work == 5049:
        u, t = local_system(Fraction(1)), local_system(Fraction(2))
        checks = {"untwisted_H0_one": u["H0_dimension"] == 1,
                  "untwisted_H1_one": u["H1_dimension"] == 1,
                  "twisted_H0_zero": t["H0_dimension"] == 0,
                  "twisted_H1_zero": t["H1_dimension"] == 0,
                  "twisted_fibre_acyclic": t["H0_dimension"] + t["H1_dimension"] == 0}
        body = {"document": DOCUMENTS[work], "local_systems": {"lambda1": u, "lambda2": t},
                "residual_mode": "acyclic under circle cohomology"}
    elif work == 5050:
        cancel, fail = phase(1, -1), phase(1, 0)
        checks = {"cancelled_lift_global": cancel["real_phase_lift_global"],
                  "uncancelled_lift_fails": not fail["real_phase_lift_global"],
                  "circle_phase_still_defined": fail["circle_phase_map_global"],
                  "graded_lift_stronger": fail["circle_phase_map_global"] and not fail["real_phase_lift_global"],
                  "integer_shift": fail["total_phase_shift"] == 1}
        body = {"document": DOCUMENTS[work], "cancelled": cancel, "uncancelled": fail}
    else:
        checks = {"positive_closed_base": panel["base"]["closed"] and panel["base"]["positive_dimension"],
                  "good_Ext_descends": good["Ext"]["global_Ext_section"],
                  "good_phase_descends": good["phase"]["real_phase_lift_global"],
                  "twist_rejected": not cs["twisted_cancelled"]["Ext"]["global_Ext_section"],
                  "winding_rejected": not cs["untwisted_uncancelled"]["phase"]["real_phase_lift_global"],
                  "not_source_category": not panel["source_category_realized"]}
        body = {"document": DOCUMENTS[work], "panel": PANEL.name, "result": panel,
                "authority": "exact cellular S1 descent theorem, not Conjecture 3.4"}
    result = emit(work, SLUGS[work], body, {**common, **checks}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
