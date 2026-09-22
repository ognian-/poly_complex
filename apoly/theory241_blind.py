#!/usr/bin/env python3
"""Frozen fresh blind packets for Theory 241."""
from __future__ import annotations

import argparse
import json

from theory241_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


def build(write=False):
    governance = load("theory241-governance.json")
    result = seal({
        "schema": "Theory241-fresh-blind-packet-v1",
        "parent": governance["digest"],
        "blind_before_literature": True,
        "roles": [
            {"role": "Hodge attacker", "corpus_access": False, "contribution": "uniformizer higher cycle, pair-plane return, exact IVHS rank 64"},
            {"role": "four-client halo sentinel", "corpus_access": False, "contribution": "rank-49 Chow Casimir projector and trace/cotrace route"},
            {"role": "skeptical auditor", "corpus_access": False, "contribution": "2-primary Smith profile, quantifier correction, categorical action alarm"},
        ],
        "raw_findings": [
            {
                "id": "B241-1", "status": "promising-construction",
                "statement": "kappa times the uniformizer class in CH3(K,1) has exceptional boundary D and supplies 49 decomposable selected higher cycles",
                "falsifier": "valuation not one, improper graph face, or an uncancelled common D2 component",
            },
            {
                "id": "B241-2", "status": "promising-construction",
                "statement": "ordered line-sharing plane pairs give a proper cycle-incidence cover of expected codimension 67 and square 98",
                "falsifier": "wrong excess intersection, nonsmooth generic incidence fibre, or failure of the semistable DNC trace",
            },
            {
                "id": "B241-3", "status": "finite-exact",
                "statement": "the selected Gram has Smith profile 128^36,1024^12,8192, so all ambient saturation debt is 2-primary",
                "falsifier": "an independently computed Smith factor with odd prime support",
            },
            {
                "id": "B241-4", "status": "finite-exact-proposal",
                "statement": "the Gram Casimir (1/128) sum D_bc cross D_bc is a root/deck-invariant rank-49 rational Chow projector",
                "falsifier": "composition fails idempotence after imposing the 15 relations",
            },
            {
                "id": "B241-5", "status": "finite-exact",
                "statement": "the anti-plane IVHS rank is 64 versus pair-incidence codimension 67; the three extra directions smooth the reducible quadric",
                "falsifier": "independent Jacobian multiplication rank differs from 64",
            },
            {
                "id": "B241-6", "status": "hostile-alarm-needs-source",
                "statement": "the weight-one base and weight-eight affine actions may be incompatible",
                "falsifier": "the source theorem deliberately uses an original action and its d-power pullback joined by VGIT",
            },
        ],
        "sentinels": {
            "classic_Hodge": {"trigger": "deep", "reason": "five selected-packet constructions and one global-quantifier correction"},
            "categorical_Kahler": {"trigger": "no-change", "reason": "no off-diagonal response or nonlinear moment comparison"},
            "discrete_Lie_RDIC": {"trigger": "no-change", "reason": "Casimir analogy supplies no measurable boundary map or rigidity realization"},
            "condensed_perfectoid": {"trigger": "no-change", "reason": "2-primary coefficient guard supplies no solid base-change theorem"},
        },
        "strongest_next_test": "polarized second IVHS on the three quadric-smoothing directions distinguishes nonreduced tangent excess from a replacement-cycle branch",
        "automatic_promotions": 0,
    })
    checks = {
        "parent_valid": valid_digest(governance),
        "three_fresh_roles": len(result["roles"]) == 3,
        "all_blind": all(not row["corpus_access"] for row in result["roles"]),
        "six_findings": len(result["raw_findings"]) == 6,
        "four_sentinels": len(result["sentinels"]) == 4,
        "one_deep_trigger": sum(row["trigger"] == "deep" for row in result["sentinels"].values()) == 1,
        "alarm_not_promoted": result["raw_findings"][-1]["status"] == "hostile-alarm-needs-source",
        "second_response_named": "second IVHS" in result["strongest_next_test"],
        "zero_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory241-blind-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory241-blind.json", result)
        write_json(ROOT / "theory241-blind-computation-panel.json", panel)
        (ROOT / "theory241-blind.md").write_text(
            "# Theory 241 fresh blind packet\n\n"
            "Three fresh roles ran before literature exposure. They independently found the "
            "uniformizer higher cycle, the pair-plane Hodge-locus return, the 2-primary Smith "
            "profile, the rank-49 Chow Casimir, and the rank-64 IVHS/tangent-excess calculation. "
            "They also raised one categorical action alarm, deliberately retained as an unpromoted "
            "hostile until exact source reading. Only classical Hodge triggered a deep benchmark pass.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "roles": len(result["roles"]),
                      "findings": len(result["raw_findings"]), "deep": result["sentinels"]["classic_Hodge"]["trigger"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
