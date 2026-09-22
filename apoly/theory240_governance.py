#!/usr/bin/env python3
"""Pin the Theory239 baseline and Theory240 Hodge wall campaign contract."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory240_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


FIVE_INPUTS = (
    "SameCollisionLMHSInstantiation",
    "RelativeChowSpecialization",
    "GlobalOrlovFamily",
    "AdmissibleHigherChowCycle",
    "ProperRelativeCycleCorrespondence",
)
BASELINE_COMMIT = "6f5a36f7a77b187094e799a034965b8377324c81"


def build(write=False):
    baseline_is_ancestor = subprocess.run(
        ("git", "merge-base", "--is-ancestor", BASELINE_COMMIT, "HEAD"),
        cwd=ROOT,
        check=False,
    ).returncode == 0
    baseline = {
        "git_commit": BASELINE_COMMIT,
        "theory239_closure": load("theory239-closure-panel.json")["digest"],
        "theory239_synthesis": load("theory239-synthesis.json")["digest"],
        "benchmark_manifest_v17": load("benchmark-clients/manifest-v17.json")["digest"],
        "atlas_target": load("atlas-deltas/theory239/atlas/manifest.json")["target_semantic_digest"],
        "grammar_target": load("atlas-deltas/theory239/grammar-manifest.json")["target_digest"],
        "coordinate_delta": load("theory239-coordinate-delta.json")["digest"],
    }
    result = seal({
        "schema": "Theory240-Hodge-wall-governance-v1",
        "baseline": baseline,
        "governing_rule": "freeze evidence, not ontology",
        "decisive_inputs": list(FIVE_INPUTS),
        "campaign_shape": [
            "blind benchmark, attacker, and skeptic packets before corpus exposure",
            "same-family collision geometry before comparison claims",
            "read-only targeted corpus observatory",
            "relative Chow, Orlov, higher-Chow, and wall-closure funnels",
            "guarded multiscale and meta-grammar search",
            "complete manual adjudication and hostile controls",
            "independent reconstruction and selective Lean",
            "append-only atlas, grammar, coordinate, benchmark, and roadmap publication",
        ],
        "success_ladder": [
            "separate a false A1 identification or another hidden carrier mismatch",
            "construct a common-receiver collision and monodromy packet",
            "construct a named relative Chow specialization on an explicit cycle sublattice",
            "prove a coefficient- and filtration-correct nearby-cycle compatibility square",
            "construct a relative categorical or higher-cycle lift with all guards",
            "produce a proper replacement-cycle correspondence beyond the literal-plane wall",
            "discharge a classical-Hodge obligation only with a native arbitrary-class theorem",
        ],
        "hostile_controls": [
            "binary-factor A1 is not automatically a total-fourfold A1 singularity",
            "nearby and LMHS packets from different collisions cannot be spliced",
            "equal rank does not establish same-object target membership",
            "erasing Q(2) or the (2 pi i)^2 convention invalidates period comparison",
            "a nonproper support closure is not a Chow specialization",
            "a chain with the desired boundary is not automatically an admissible higher Chow cycle",
            "a fibrewise Orlov equivalence is not a relative family functor",
            "observer vanishing and formal filling do not imply native filling",
        ],
        "authority": {
            "automatic_promotions": 0,
            "RL_enabled": False,
            "source_proximity_is_proof": False,
            "search_reachability_is_proof": False,
            "manual_receiver_local_adjudication": True,
        },
        "nonclaims": [
            "the classical Hodge conjecture",
            "a benchmark discharge from a restricted collision client",
            "that all five interfaces must be fillable",
            "that a bounded no-path result is an impossibility theorem",
        ],
    })
    checks = {
        "baseline_commit_is_ancestor": baseline_is_ancestor,
        "theory239_closure_green": load("theory239-closure-panel.json")["failures"] == 0,
        "five_inputs_unique": len(FIVE_INPUTS) == len(set(FIVE_INPUTS)) == 5,
        "all_parent_digests_pinned": all(len(value) in (40, 64) for value in baseline.values()),
        "seven_success_levels": len(result["success_ladder"]) == 7,
        "eight_hostiles": len(result["hostile_controls"]) == 8,
        "zero_promotions": result["authority"]["automatic_promotions"] == 0,
        "RL_disabled": result["authority"]["RL_enabled"] is False,
        "freeze_evidence": result["governing_rule"] == "freeze evidence, not ontology",
    }
    panel = finalize_panel({
        "schema": "Theory240-governance-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory240-governance.json", result)
        write_json(ROOT / "theory240-governance-computation-panel.json", panel)
        (ROOT / "theory240-governance.md").write_text(
            "# Theory 240 Hodge wall-crossing governance\n\n"
            "Theory240 is a bounded attempt to compose the five decisive Theory239 inputs on native, "
            "same-family receivers. A separator or exact obstruction counts as progress; search and "
            "literature never promote claims. The classical Hodge conjecture remains outside the "
            "campaign's declared conclusion unless a genuinely arbitrary-class native proof appears.\n"
        )
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "inputs": result["decisive_inputs"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
