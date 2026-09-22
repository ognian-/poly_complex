#!/usr/bin/env python3
"""Deterministic replay of Theory233 constructors and campaign ledger."""
from __future__ import annotations

import argparse
import json

from theory233_common import ROOT, canonical, finalize_panel, load, seal, valid_digest, write_json
from theory233_governance import build as governance
from theory233_boundary_bulk import build as boundary_bulk
from theory233_geometric_db import build as geometric_db
from theory233_building_link import build as building_link
from theory233_native_receivers import build as native_receivers
from theory233_corpus import build as corpus
from theory233_search import build as search
from theory233_adjudication import build as adjudication
from theory233_halo import build as halo
from theory233_checkers import build as checkers
from theory233_review import build as review
from theory233_synthesis import build as synthesis
from theory233_campaign import build as campaign


MODULES = (
    ("governance", governance, "theory233-governance-computation-panel.json", "theory233-governance.json"),
    ("boundary_bulk", boundary_bulk, "theory233-boundary-bulk-computation-panel.json", "theory233-boundary-bulk.json"),
    ("geometric_db", geometric_db, "theory233-geometric-db-computation-panel.json", "theory233-geometric-db.json"),
    ("building_link", building_link, "theory233-building-link-computation-panel.json", "theory233-building-link.json"),
    ("native_receivers", native_receivers, "theory233-native-receivers-computation-panel.json", "theory233-native-receivers.json"),
    ("corpus", corpus, "theory233-corpus-computation-panel.json", "theory233-corpus.json"),
    ("search", search, "theory233-search-computation-panel.json", "theory233-search.json"),
    ("adjudication", adjudication, "theory233-adjudication-computation-panel.json", "theory233-adjudication.json"),
    ("halo", halo, "theory233-halo-computation-panel.json", "theory233-halo.json"),
    ("checkers", checkers, "theory233-checkers-computation-panel.json", "theory233-independent-reconstruction.json"),
    ("review", review, "theory233-review-computation-panel.json", "theory233-review.json"),
    ("synthesis", synthesis, "theory233-synthesis-computation-panel.json", "theory233-synthesis.json"),
    ("campaign", campaign, "theory233-campaign-computation-panel.json", "theory233-campaign-ledger.json"),
)


def build(write=False):
    rows = []
    for name, function, panel_path, result_path in MODULES:
        panel, result = function(False)
        stored_panel, stored_result = load(panel_path), load(result_path)
        rows.append({"name": name, "panel_equal": canonical(panel) == canonical(stored_panel),
                     "result_equal": canonical(result) == canonical(stored_result),
                     "panel_failures": panel["failures"]})
    static = {path: valid_digest(load(path)) for path in (
        "theory233-lean-build-receipt.json", "theory233-lean-declarations.json",
        "theory233-formal-computation-panel.json", "theory233-campaign-contract.json")}
    result = seal({
        "schema": "Theory233-deterministic-replay-v1", "modules": rows,
        "static_digest_checks": static,
        "policy": "historical Work items are not replayed; current deterministic constructors are compared with stored outputs",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "thirteen_modules": len(rows) == 13,
        "all_panels_equal": all(row["panel_equal"] for row in rows),
        "all_results_equal": all(row["result_equal"] for row in rows),
        "all_replayed_panels_green": all(row["panel_failures"] == 0 for row in rows),
        "all_static_digests_valid": all(static.values()),
        "zero_historical_replays": result["historical_work_replays"] == 0,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory233-replay-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory233-deterministic-replay.json", result)
        write_json(ROOT / "theory233-replay-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "modules": result["modules"],
                      "historical_work_replays": result["historical_work_replays"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
