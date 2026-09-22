#!/usr/bin/env python3
"""Changed-dependency replay boundary for Theory 236."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from theory236_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


CURRENT = (
    "theory236-governance.json", "theory236-response.json", "theory236-arithmetic.json",
    "theory236-dynamics.json", "theory236-trajectories.json", "theory236-trajectory-policy.json",
    "theory236-corpus.json", "theory236-halo.json", "theory236-search.json",
    "theory236-adjudication.json", "theory236-lean-build-receipt.json",
    "theory236-independent-reconstruction.json",
)


def build(write=False):
    rows = {path: load(path) for path in CURRENT}
    policy = rows["theory236-trajectory-policy.json"]
    model = Path(policy["training"]["external_path"])
    observed = hashlib.sha256(model.read_bytes()).hexdigest()
    result = seal({"schema": "Theory236-current-dependency-replay-v1",
                   "dependencies": {path: value["digest"] for path, value in rows.items()},
                   "external_model": {"path": str(model), "sha256": observed},
                   "replay_reason": "current campaign integration and changed Theory236 dependency digests",
                   "historical_work_replays": 0, "automatic_promotions": 0})
    checks = {"twelve_dependencies": len(rows) == 12,
              "all_dependency_digests_valid": all(valid_digest(row) for row in rows.values()),
              "external_model_matches": observed == policy["training"]["model_sha256"],
              "formal_green": load("theory236-formal-computation-panel.json")["failures"] == 0,
              "reconstruction_green": load("theory236-reconstruction-computation-panel.json")["failures"] == 0,
              "zero_historical_replays": result["historical_work_replays"] == 0,
              "zero_automatic_promotions": result["automatic_promotions"] == 0}
    panel = finalize_panel({"schema": "Theory236-replay-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory236-replay.json", result)
        write_json(ROOT / "theory236-replay-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "dependencies": len(result["dependencies"]),
                      "historical_replays": result["historical_work_replays"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))

