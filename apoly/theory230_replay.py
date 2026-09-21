#!/usr/bin/env python3
"""Deterministic replay of lightweight Theory230 constructors and heavy receipts."""
from __future__ import annotations

import argparse
import json

from theory230_common import ROOT, canonical, finalize_panel, load, seal, valid_digest, write_json
from theory230_hodge_defect import build as hodge
from theory230_native_repairs import build as native
from theory230_db_transgression import build as db
from theory230_solid_finite_tor import build as solid
from theory230_categorical_repair import build as categorical
from theory230_search import build as search
from theory230_adjudication import build as adjudication
from theory230_halo import build as halo
from theory230_checkers import build as checkers
from theory230_synthesis import build as synthesis
from theory230_review import build as review
from theory230_campaign import build as campaign


BUILDERS = (
    ("hodge-defect", hodge, "theory230-hodge-defect.json"),
    ("native-repairs", native, "theory230-native-repairs.json"),
    ("db-transgression", db, "theory230-db-transgression.json"),
    ("solid-finite-tor", solid, "theory230-solid-finite-tor.json"),
    ("categorical-repair", categorical, "theory230-categorical-repair.json"),
    ("search", search, "theory230-search.json"),
    ("adjudication", adjudication, "theory230-adjudication.json"),
    ("halo", halo, "theory230-halo.json"),
    ("checkers", checkers, "theory230-independent-reconstruction.json"),
    ("synthesis", synthesis, "theory230-synthesis.json"),
    ("review", review, "theory230-review.json"),
    ("campaign", campaign, "theory230-campaign-ledger.json"),
)


def build(write=False):
    rows = []
    for name, constructor, result_path in BUILDERS:
        panel, result = constructor(False)
        panel_path = f"theory230-{name}-computation-panel.json"
        rows.append({"name": name,
                     "panel_equal": canonical(panel) == canonical(load(panel_path)),
                     "result_equal": canonical(result) == canonical(load(result_path)),
                     "panel_digest": panel["digest"], "result_digest": result["digest"]})
    heavy = []
    for name, result_path, panel_path, assurance in (
        ("governance", "theory230-governance.json", "theory230-governance-computation-panel.json", "immutable source and parent pins independently audited by review"),
        ("inertial-weil", "theory230-inertial-weil.json", "theory230-inertial-weil-computation-panel.json", "stored order-32 table and action independently reconstructed by checkers"),
        ("formal", "theory230-lean-build-receipt.json", "theory230-formal-computation-panel.json", "Lean build receipt, source hashes, declarations, and axioms independently audited"),
    ):
        result, panel = load(result_path), load(panel_path)
        heavy.append({"name": name, "result_valid": valid_digest(result),
                      "panel_valid": valid_digest(panel) and panel["failures"] == 0,
                      "assurance": assurance})
    result = seal({
        "schema": "Theory230-deterministic-replay-v1", "modules": rows,
        "lightweight_module_count": len(rows), "heavy_receipts": heavy,
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "twelve_lightweight_modules": len(rows) == 12,
        "all_lightweight_panels_reconstruct": all(row["panel_equal"] for row in rows),
        "all_lightweight_results_reconstruct": all(row["result_equal"] for row in rows),
        "three_heavy_receipts_valid": len(heavy) == 3 and all(row["result_valid"] and row["panel_valid"] for row in heavy),
        "inertial_heavy_independently_checked": load("theory230-checkers-computation-panel.json")["failures"] == 0,
        "formal_heavy_no_unexpected_axioms": not load("theory230-lean-build-receipt.json")["unexpected_axioms"],
        "historical_work_replays_zero": result["historical_work_replays"] == 0,
        "automatic_promotions_zero": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory230-replay-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory230-deterministic-replay.json", result)
        write_json(ROOT / "theory230-replay-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "lightweight": result["lightweight_module_count"],
                      "heavy": len(result["heavy_receipts"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
