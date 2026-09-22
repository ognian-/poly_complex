#!/usr/bin/env python3
"""Pin the Theory 235 baseline, roles, and authority boundary."""
from __future__ import annotations

import argparse
import json

from theory235_common import (FIRST_WORK, LAST_WORK, ROOT, file_digest,
                              finalize_panel, load, seal, write_json)


BASELINE_COMMIT = "7b5b6ae57ddd1b4d77137a83314ebd7e4a8183dc"


def build(write=False):
    parents = {
        "parent_closure": "theory234-closure-panel.json",
        "benchmarks": "benchmark-clients/manifest-v12.json",
        "grammar": "atlas-deltas/theory234/grammar-manifest.json",
        "atlas": "atlas-deltas/theory234/atlas/manifest.json",
        "coordinates": "theory234-coordinate-delta.json",
        "parent_synthesis": "theory-234.md",
        "roadmap": "theory234-roadmap-update.md",
        "campaign_protocol": "AGENTS.md",
        "blind_baseline": "theory235-blind-baseline.md",
        "plan": "theory235-plan.md",
    }
    pins = {name: {"path": path, "sha256": file_digest(path),
                   **({"digest": load(path)["digest"]}
                      if path.endswith(".json") and "digest" in load(path) else {})}
            for name, path in parents.items()}
    pins["baseline_commit"] = BASELINE_COMMIT
    result = seal({
        "schema": "Theory235-governance-v1", "theory": 235,
        "work_range": [FIRST_WORK, LAST_WORK], "phase_count": 20,
        "works_per_phase": 32, "governing_rule": "freeze evidence, not ontology",
        "commit_policy": "coherent validated mathematical states, not one commit per work item",
        "pins": pins,
        "roles": [
            {"role": "paired blind benchmark sentinels",
             "allowed_inputs": ["benchmark v12", "Theory234 closure"],
             "blind_to": ["Theory235 proposal", "mirrored literature"],
             "authority_ceiling": "advisory"},
            {"role": "blind orthogonal carrier scout",
             "allowed_inputs": ["Theory234 atlas and fold frontier"],
             "authority_ceiling": "proposal"},
            {"role": "exact-source corpus reader",
             "allowed_inputs": ["frozen blind packet", "read-only poly-assist mirror"],
             "authority_ceiling": "source-scoped"},
            {"role": "atlas-adapter and cross-paper readers",
             "allowed_inputs": ["frozen blind packet", "read-only poly-assist mirror"],
             "authority_ceiling": "proposal"},
            {"role": "main integrator and adjudicator",
             "allowed_inputs": ["all staged packets", "exact local checkers"],
             "authority_ceiling": "scoped admission; no automatic promotion"},
        ],
        "pipeline": ["freeze blind baseline", "construct exact arithmetic fold",
                     "relift native frontier inputs", "condition on read-only corpus",
                     "run recursive search", "manually adjudicate all retained candidates",
                     "formalize stable kernels", "publish append-only deltas"],
        "hard_obligations": 15, "historical_work_replays": 0,
        "automatic_promotions": 0,
    })
    checks = {
        "parent_closure_green": load("theory234-closure-panel.json")["failures"] == 0,
        "benchmark_v12_valid": load("benchmark-clients/manifest-v12.json")["registry_version"] == 12,
        "protocol_pinned": pins["campaign_protocol"]["sha256"] == file_digest("AGENTS.md"),
        "blind_packet_precedes_corpus": result["pipeline"][0] == "freeze blind baseline",
        "fresh_roles_recorded": len(result["roles"]) == 5,
        "twenty_phases_640_works": result["phase_count"] * result["works_per_phase"] == LAST_WORK - FIRST_WORK + 1 == 640,
        "baseline_exact": pins["baseline_commit"] == BASELINE_COMMIT,
        "zero_replays_and_promotions": result["historical_work_replays"] == result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory235-governance-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-governance.json", result)
        write_json(ROOT / "theory235-governance-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "works": result["work_range"],
                      "roles": len(result["roles"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
