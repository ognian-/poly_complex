#!/usr/bin/env python3
"""Deterministic replay of Theory231 construction and ledger modules."""
from __future__ import annotations

import argparse
import json

from theory231_common import ROOT, canonical, finalize_panel, load, seal, valid_digest, write_json
from theory231_governance import build as governance
from theory231_db_companion import build as db
from theory231_orlov_symmetry import build as orlov
from theory231_hecke_receiver import build as hecke
from theory231_tower_exchange import build as tower
from theory231_schober_coherence import build as schober
from theory231_corpus import build as corpus
from theory231_search import build as search
from theory231_adjudication import build as adjudication
from theory231_halo import build as halo
from theory231_checkers import build as checkers
from theory231_review import build as review
from theory231_synthesis import build as synthesis
from theory231_campaign import build as campaign


MODULES = (
    ("governance", governance, "theory231-governance-computation-panel.json", "theory231-governance.json"),
    ("db", db, "theory231-db-companion-computation-panel.json", "theory231-db-companion.json"),
    ("orlov", orlov, "theory231-orlov-symmetry-computation-panel.json", "theory231-orlov-symmetry.json"),
    ("hecke", hecke, "theory231-hecke-receiver-computation-panel.json", "theory231-hecke-receiver.json"),
    ("tower", tower, "theory231-tower-exchange-computation-panel.json", "theory231-tower-exchange.json"),
    ("schober", schober, "theory231-schober-coherence-computation-panel.json", "theory231-schober-coherence.json"),
    ("corpus", corpus, "theory231-corpus-computation-panel.json", "theory231-corpus.json"),
    ("search", search, "theory231-search-computation-panel.json", "theory231-search.json"),
    ("adjudication", adjudication, "theory231-adjudication-computation-panel.json", "theory231-adjudication.json"),
    ("halo", halo, "theory231-halo-computation-panel.json", "theory231-halo.json"),
    ("checkers", checkers, "theory231-checkers-computation-panel.json", "theory231-independent-reconstruction.json"),
    ("review", review, "theory231-review-computation-panel.json", "theory231-review.json"),
    ("synthesis", synthesis, "theory231-synthesis-computation-panel.json", "theory231-synthesis.json"),
    ("campaign", campaign, "theory231-campaign-computation-panel.json", "theory231-campaign-ledger.json"),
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
        "theory231-lean-build-receipt.json", "theory231-lean-declarations.json",
        "theory231-formal-computation-panel.json", "theory231-campaign-contract.json")}
    result = seal({
        "schema": "Theory231-deterministic-replay-v1", "modules": rows,
        "static_digest_checks": static,
        "policy": "historical Work items are not replayed; current deterministic constructors are compared with committed-format outputs",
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
    panel = finalize_panel({"schema": "Theory231-replay-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-deterministic-replay.json", result)
        write_json(ROOT / "theory231-replay-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "modules": result["modules"],
                      "historical_work_replays": result["historical_work_replays"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
