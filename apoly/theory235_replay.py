#!/usr/bin/env python3
"""Deterministic replay of current Theory 235 dependencies only."""
from __future__ import annotations

import argparse
import importlib
import json

from theory235_common import ROOT, finalize_panel, load, seal, write_json


MODULES = (
    ("theory235_governance", "theory235-governance-computation-panel.json"),
    ("theory235_base_cycle", "theory235-base-cycle-computation-panel.json"),
    ("theory235_frontier", "theory235-frontier-computation-panel.json"),
    ("theory235_corpus", "theory235-corpus-computation-panel.json"),
    ("theory235_halo", "theory235-halo-computation-panel.json"),
    ("theory235_search", "theory235-search-computation-panel.json"),
    ("theory235_adjudication", "theory235-adjudication-computation-panel.json"),
    ("theory235_formal", "theory235-formal-computation-panel.json"),
    ("theory235_reconstruction", "theory235-reconstruction-computation-panel.json"),
)


def build(write=False):
    rows = []
    for module_name, panel_path in MODULES:
        module = importlib.import_module(module_name)
        fresh = module.build(False)[0]
        stored = load(panel_path)
        rows.append({"module": module_name, "panel": panel_path,
                     "fresh_failures": fresh["failures"],
                     "stored_failures": stored["failures"],
                     "fresh_digest": fresh["digest"], "stored_digest": stored["digest"],
                     "deterministic": fresh["digest"] == stored["digest"]})
    result = seal({
        "schema": "Theory235-current-dependency-replay-v1", "rows": rows,
        "policy": "only Theory235 dependencies are replayed; no historical trust ritual",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "nine_current_modules": len(rows) == 9,
        "all_fresh_pass": all(row["fresh_failures"] == 0 for row in rows),
        "all_stored_pass": all(row["stored_failures"] == 0 for row in rows),
        "all_deterministic": all(row["deterministic"] for row in rows),
        "zero_historical_replays": result["historical_work_replays"] == 0,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory235-replay-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-replay.json", result)
        write_json(ROOT / "theory235-replay-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "modules": len(result["rows"]),
                      "deterministic": sum(row["deterministic"] for row in result["rows"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))
