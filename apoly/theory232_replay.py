#!/usr/bin/env python3
"""Deterministic replay of Theory232 construction and ledger modules."""
from __future__ import annotations

import argparse
import json

from theory232_common import ROOT, canonical, finalize_panel, load, seal, valid_digest, write_json
from theory232_governance import build as governance
from theory232_fermat_cycles import build as fermat
from theory232_db_path import build as db
from theory232_parahoric_shadow import build as parahoric
from theory232_schober_category import build as schober
from theory232_nuclear_exchange import build as nuclear
from theory232_corpus import build as corpus
from theory232_search import build as search
from theory232_adjudication import build as adjudication
from theory232_halo import build as halo
from theory232_checkers import build as checkers
from theory232_review import build as review
from theory232_synthesis import build as synthesis
from theory232_campaign import build as campaign


MODULES = (
    ("governance", governance, "theory232-governance-computation-panel.json", "theory232-governance.json"),
    ("fermat", fermat, "theory232-fermat-cycles-computation-panel.json", "theory232-fermat-cycles.json"),
    ("db", db, "theory232-db-path-computation-panel.json", "theory232-db-path.json"),
    ("parahoric", parahoric, "theory232-parahoric-shadow-computation-panel.json", "theory232-parahoric-shadow.json"),
    ("schober", schober, "theory232-schober-category-computation-panel.json", "theory232-schober-category.json"),
    ("nuclear", nuclear, "theory232-nuclear-exchange-computation-panel.json", "theory232-nuclear-exchange.json"),
    ("corpus", corpus, "theory232-corpus-computation-panel.json", "theory232-corpus.json"),
    ("search", search, "theory232-search-computation-panel.json", "theory232-search.json"),
    ("adjudication", adjudication, "theory232-adjudication-computation-panel.json", "theory232-adjudication.json"),
    ("halo", halo, "theory232-halo-computation-panel.json", "theory232-halo.json"),
    ("checkers", checkers, "theory232-checkers-computation-panel.json", "theory232-independent-reconstruction.json"),
    ("review", review, "theory232-review-computation-panel.json", "theory232-review.json"),
    ("synthesis", synthesis, "theory232-synthesis-computation-panel.json", "theory232-synthesis.json"),
    ("campaign", campaign, "theory232-campaign-computation-panel.json", "theory232-campaign-ledger.json"),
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
        "theory232-lean-build-receipt.json", "theory232-lean-declarations.json",
        "theory232-formal-computation-panel.json", "theory232-campaign-contract.json")}
    result = seal({
        "schema": "Theory232-deterministic-replay-v1", "modules": rows,
        "static_digest_checks": static,
        "policy": "historical Work items are not replayed; current deterministic constructors are compared with stored outputs",
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "fourteen_modules": len(rows) == 14,
        "all_panels_equal": all(row["panel_equal"] for row in rows),
        "all_results_equal": all(row["result_equal"] for row in rows),
        "all_replayed_panels_green": all(row["panel_failures"] == 0 for row in rows),
        "all_static_digests_valid": all(static.values()),
        "zero_historical_replays": result["historical_work_replays"] == 0,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory232-replay-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-deterministic-replay.json", result)
        write_json(ROOT / "theory232-replay-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "modules": result["modules"],
                      "historical_work_replays": result["historical_work_replays"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
