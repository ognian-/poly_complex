#!/usr/bin/env python3
"""Current-root multiscale integration, Work 7666."""
from __future__ import annotations

import argparse
import json

from theory155_common import ROOT, emit, materialize, phase_common
from theory155_multiscale import compute as multiscale_compute


ENTRIES = {
    7666: (
        "theory155-multiscale-integration.md", "Theory 155 multiscale federation",
        "The current Theory 155 root is federated through thirty-two lazy result handles, fourteen axis lenses, eight adapters, nine squares, one cube, twenty-one positive routes, ten negatives, seven residuals, eighteen queries, eight native clients, and the exact pre-K0 category bridge without copying semantic payloads.",
    ),
}
SLUGS = {7666: "Theory155-multiscale-integration"}
PANEL = ROOT / "theory155-multiscale-panel.json"


def checks(work, data):
    atlas = json.loads((ROOT / "theory155-atlas-integration-panel.json").read_text())["atlas"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "recursive": data["recursive_exact"], "SQLite": data["SQLite_exact"],
        "virtual": data["atlas_records_virtual"] == sum(atlas["global_counts"].values()) == 176165,
        "zero_copy": data["payloads_copied"] == 0,
        "handles32": data["lazy_handles"] == 32, "axes14": data["axes"] == 14,
        "adapters8": data["adapters"] == 8, "squares9": data["squares"] == 9,
        "cube1": data["cubes"] == 1, "routes21": data["routes"] == 21,
        "negatives10": data["negative_routes"] == 10, "residuals7": data["open_residuals"] == 7,
        "queries18": data["queries"] == 18, "clients8": data["clients"] == 8,
        "category_bridge": data["category_bridges"] == 1,
        "warm_cache": data["persistent_cache"]["reused"] and data["cache_speedup"] > 10,
        "default": data["default_driver"],
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = multiscale_compute(write)
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(7666,), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
