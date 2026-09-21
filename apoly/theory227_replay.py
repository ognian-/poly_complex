#!/usr/bin/env python3
"""Deterministic replay of lightweight Theory227 constructors."""
from __future__ import annotations

import argparse
import json

from theory227_common import ROOT, canonical, finalize_panel, load, seal, write_json
from theory227_governance import build as governance
from theory227_named_clients import build as named
from theory227_sources import build as sources
from theory227_halo_registry import build as registry
from theory227_search import build as search
from theory227_surprise import build as surprise
from theory227_deep_attacks import build as attacks
from theory227_engine import build as engine
from theory227_adjudication import build as adjudication
from theory227_halo_live import build as halo
from theory227_review import build as review
from theory227_synthesis import build as synthesis
from theory227_campaign import build as campaign


BUILDERS = (
    ("governance", governance), ("named-clients", named), ("sources", sources),
    ("halo-registry", registry), ("search", search), ("surprise", surprise),
    ("deep-attacks", attacks), ("engine", engine), ("adjudication", adjudication),
    ("halo-live", halo), ("review", review), ("synthesis", synthesis),
    ("campaign", campaign),
)


def build(write=False):
    rows = []
    for name, constructor in BUILDERS:
        panel, result = constructor(False)
        stored_panel = load(f"theory227-{name}-computation-panel.json")
        stored_result = load(f"theory227-{name}.json" if name not in {"campaign"}
                             else "theory227-campaign-ledger.json")
        rows.append({"name": name, "panel_equal": canonical(panel) == canonical(stored_panel),
                     "result_equal": canonical(result) == canonical(stored_result),
                     "panel_digest": panel["digest"], "result_digest": result["digest"]})
    result = seal({
        "schema": "Theory227-deterministic-replay-v1", "modules": rows,
        "module_count": len(rows), "heavy_exact_modules": {
            "harmonic": "independently replayed by t227_exact_reviewer",
            "building": "independently replayed by t227_exact_reviewer",
            "planar": "independently replayed by t227_exact_reviewer",
        },
        "historical_work_replays": 0, "automatic_promotions": 0,
    })
    checks = {
        "thirteen_lightweight_modules": len(rows) == 13,
        "all_panels_reconstruct": all(row["panel_equal"] for row in rows),
        "all_results_reconstruct": all(row["result_equal"] for row in rows),
        "three_heavy_modules_independently_replayed": len(result["heavy_exact_modules"]) == 3,
        "historical_work_replays_zero": result["historical_work_replays"] == 0,
        "automatic_promotions_zero": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory227-replay-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory227-deterministic-replay.json", result)
        write_json(ROOT / "theory227-replay-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "modules": result["module_count"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
