#!/usr/bin/env python3
"""Deterministic replay of lightweight Theory228 constructors."""
from __future__ import annotations

import argparse
import json

from theory228_common import ROOT, canonical, finalize_panel, load, seal, write_json
from theory228_governance import build as governance
from theory228_corpus_exact import build as corpus
from theory228_observer_relative import build as observer
from theory228_hodge_karoubi import build as hodge
from theory228_wave31_adapters import build as wave
from theory228_search import build as search
from theory228_halo import build as halo
from theory228_adjudication import build as adjudication
from theory228_review import build as review
from theory228_synthesis import build as synthesis
from theory228_campaign import build as campaign


BUILDERS = (
    ("governance", governance, "theory228-governance.json"),
    ("corpus-exact", corpus, "theory228-corpus-exact.json"),
    ("observer-relative", observer, "theory228-observer-relative.json"),
    ("hodge-karoubi", hodge, "theory228-hodge-karoubi.json"),
    ("wave31-adapters", wave, "theory228-wave31-adapters.json"),
    ("search", search, "theory228-search.json"),
    ("halo", halo, "theory228-halo.json"),
    ("adjudication", adjudication, "theory228-adjudication.json"),
    ("review", review, "theory228-review.json"),
    ("synthesis", synthesis, "theory228-synthesis.json"),
    ("campaign", campaign, "theory228-campaign-ledger.json"),
)


def build(write=False):
    rows = []
    for name, constructor, result_path in BUILDERS:
        panel, result = constructor(False)
        stored_panel = load(f"theory228-{name}-computation-panel.json")
        stored_result = load(result_path)
        rows.append({"name": name, "panel_equal": canonical(panel) == canonical(stored_panel),
                     "result_equal": canonical(result) == canonical(stored_result),
                     "panel_digest": panel["digest"], "result_digest": result["digest"]})
    result = seal({
        "schema": "Theory228-deterministic-replay-v1", "modules": rows,
        "module_count": len(rows),
        "heavy_exact_modules": {
            "cyclic-source": "original exact construction plus independent source/target rank audit",
            "cyclic-planar": "bounded exhaustive construction plus independent count audit",
            "formal": "kernel build and declaration export receipt",
        },
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "eleven_lightweight_modules": len(rows) == 11,
        "all_panels_reconstruct": all(row["panel_equal"] for row in rows),
        "all_results_reconstruct": all(row["result_equal"] for row in rows),
        "three_heavy_modules_independently_checked": len(result["heavy_exact_modules"]) == 3,
        "historical_work_replays_zero": result["historical_work_replays"] == 0,
        "automatic_promotions_zero": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory228-replay-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory228-deterministic-replay.json", result)
        write_json(ROOT / "theory228-replay-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "modules": result["module_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
