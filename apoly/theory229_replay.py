#!/usr/bin/env python3
"""Deterministic replay of Theory229 constructors."""
from __future__ import annotations

import argparse
import json

from theory229_common import ROOT, canonical, finalize_panel, load, seal, write_json
from theory229_governance import build as governance
from theory229_db_cyclic import build as db_cyclic
from theory229_frontiers import build as frontiers
from theory229_deep_adapters import build as deep_adapters
from theory229_search import build as search
from theory229_halo import build as halo
from theory229_adjudication import build as adjudication
from theory229_review import build as review
from theory229_synthesis import build as synthesis
from theory229_campaign import build as campaign
from theory229_formal import build as formal


BUILDERS = (
    ("governance", governance, "theory229-governance.json"),
    ("db-cyclic", db_cyclic, "theory229-db-cyclic.json"),
    ("frontiers", frontiers, "theory229-frontiers.json"),
    ("deep-adapters", deep_adapters, "theory229-deep-adapters.json"),
    ("search", search, "theory229-search.json"),
    ("halo", halo, "theory229-halo.json"),
    ("adjudication", adjudication, "theory229-adjudication.json"),
    ("review", review, "theory229-review.json"),
    ("synthesis", synthesis, "theory229-synthesis.json"),
    ("campaign", campaign, "theory229-campaign-ledger.json"),
)


def build(write=False):
    rows = []
    for name, constructor, result_path in BUILDERS:
        panel, result = constructor(False)
        stored_panel = load(f"theory229-{name}-computation-panel.json")
        stored_result = load(result_path)
        rows.append({"name": name, "panel_equal": canonical(panel) == canonical(stored_panel),
                     "result_equal": canonical(result) == canonical(stored_result),
                     "panel_digest": panel["digest"], "result_digest": result["digest"]})
    formal_panel, formal_receipt, formal_export = formal(False)
    heavy = [{
        "name": "formal",
        "panel_equal": canonical(formal_panel) == canonical(load("theory229-formal-computation-panel.json")),
        "result_equal": canonical(formal_receipt) == canonical(load("theory229-lean-build-receipt.json")),
        "export_equal": canonical(formal_export) == canonical(load("theory229-lean-declarations.json")),
    }]
    result = seal({
        "schema": "Theory229-deterministic-replay-v1", "modules": rows,
        "module_count": len(rows), "heavy_exact_modules": heavy,
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "ten_lightweight_modules": len(rows) == 10,
        "all_panels_reconstruct": all(row["panel_equal"] for row in rows),
        "all_results_reconstruct": all(row["result_equal"] for row in rows),
        "formal_module_independently_rebuilt": len(heavy) == 1 and all(
            row["panel_equal"] and row["result_equal"] and row["export_equal"] for row in heavy),
        "historical_work_replays_zero": result["historical_work_replays"] == 0,
        "automatic_promotions_zero": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory229-replay-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory229-deterministic-replay.json", result)
        write_json(ROOT / "theory229-replay-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "modules": result["module_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
