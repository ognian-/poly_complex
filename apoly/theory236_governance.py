#!/usr/bin/env python3
"""Pin Theory 236 scope, role order, storage, and authority boundaries."""
from __future__ import annotations

import argparse
import json

from theory236_common import (FIRST_WORK, LAST_WORK, ROOT, file_digest,
                              finalize_panel, load, seal, write_json)


MATHEMATICAL_BASELINE = "de608103c6f86475962be80ba0ccdaa0ec063c07"
PROTOCOL_COMMIT = "b04ca80f5"


def build(write=False):
    parents = {
        "parent_closure": "theory235-closure-panel.json",
        "benchmarks": "benchmark-clients/manifest-v13.json",
        "grammar": "atlas-deltas/theory235/grammar-manifest.json",
        "atlas": "atlas-deltas/theory235/atlas/manifest.json",
        "coordinates": "theory235-coordinate-delta.json",
        "parent_synthesis": "theory-235.md",
        "roadmap": "theory235-roadmap-update.md",
        "campaign_protocol": "AGENTS.md",
        "trajectory_protocol": "atlas-trajectory-synthesis-protocol.md",
        "blind_baseline": "theory236-blind-baseline.md",
        "plan": "theory236-plan.md",
    }
    pins = {name: {"path": path, "sha256": file_digest(path),
                   **({"digest": load(path)["digest"]}
                      if path.endswith(".json") and "digest" in load(path) else {})}
            for name, path in parents.items()}
    pins["mathematical_baseline_commit"] = MATHEMATICAL_BASELINE
    pins["campaign_protocol_commit"] = PROTOCOL_COMMIT
    result = seal({
        "schema": "Theory236-governance-v1", "theory": 236,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 24,
        "works_per_phase": 32, "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states, not one commit per work item",
        "pins": pins,
        "roles": [
            {"role": "blind four-client sentinel", "fresh": True,
             "blind_to": ["Theory236 construction", "mirrored literature"], "authority_ceiling": "advisory"},
            {"role": "blind exact-mathematics skeptic", "fresh": True,
             "blind_to": ["Theory236 construction", "mirrored literature"], "authority_ceiling": "proposal"},
            {"role": "blind ML/data auditor", "fresh": True,
             "blind_to": ["Theory236 construction", "mirrored literature"], "authority_ceiling": "evaluation advice"},
            {"role": "exact-source corpus reader", "fresh": True,
             "allowed_inputs": ["frozen blind packet", "read-only poly-assist mirror"], "authority_ceiling": "source-scoped"},
            {"role": "atlas-adapter corpus reader", "fresh": True,
             "allowed_inputs": ["frozen blind packet", "read-only poly-assist mirror"], "authority_ceiling": "proposal"},
            {"role": "orthogonal-surprise corpus reader", "fresh": True,
             "allowed_inputs": ["frozen blind packet", "read-only poly-assist mirror"], "authority_ceiling": "proposal"},
            {"role": "main integrator/adjudicator", "authority_ceiling": "scoped admission; no automatic promotion"},
        ],
        "trajectory_policy": {
            "recurring": True, "external_artifact_root": "/home/ogi-agent/poly-ml",
            "repo_policy": "schemas, manifests, metrics, model cards, and hashes only",
            "hard_boundary": "policy ranks; exact environment vetoes types and guards; humans adjudicate mathematics",
        },
        "pipeline": ["freeze blind baseline", "construct exact successor kernels",
                     "export and deduplicate trajectories", "train/evaluate shadow policy",
                     "condition on read-only corpus", "run recursive typed search",
                     "freeze candidate deck", "manually adjudicate every candidate",
                     "formalize stable kernels", "independently reconstruct",
                     "publish append-only deltas"],
        "hard_obligations": 15, "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "parent_green": load("theory235-closure-panel.json")["failures"] == 0,
        "benchmark_v13": load("benchmark-clients/manifest-v13.json")["registry_version"] == 13,
        "both_protocols_pinned": all(len(pins[name]["sha256"]) == 64 for name in
                                     ("campaign_protocol", "trajectory_protocol")),
        "blind_precedes_corpus": result["pipeline"][0] == "freeze blind baseline" and
                                 result["pipeline"].index("condition on read-only corpus") > 0,
        "six_fresh_roles": sum(row.get("fresh", False) for row in result["roles"]) == 6,
        "twenty_four_phases_768_works": result["phase_count"] * result["works_per_phase"] == LAST_WORK - FIRST_WORK + 1 == 768,
        "baseline_and_protocol_distinct": MATHEMATICAL_BASELINE != PROTOCOL_COMMIT,
        "external_model_root": result["trajectory_policy"]["external_artifact_root"] == "/home/ogi-agent/poly-ml",
        "zero_replays_promotions": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory236-governance-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-governance.json", result)
        write_json(ROOT / "theory236-governance-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "works": result["work_range"],
                      "roles": len(result["roles"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
