#!/usr/bin/env python3
"""Current-root multiscale integration, Work 7500."""
from __future__ import annotations

import argparse
import json

from theory154_common import ROOT, emit, materialize, phase_common
from theory154_multiscale import compute as multiscale_compute


ENTRIES = {
    7500: (
        "theory154-multiscale-integration.md", "Theory 154 multiscale federation",
        "The current Theory 154 root is federated through thirty-two lazy result handles, fourteen axis lenses, eleven adapter witnesses, eighteen proof routes, eight negatives, fourteen query receipts, eight native clients, and one default v2 proposal driver without copying semantic payloads.",
    ),
}
SLUGS = {7500: "Theory154-multiscale-integration"}
PANEL = ROOT / "theory154-multiscale-panel.json"


def checks(work, data):
    atlas = json.loads((ROOT / "theory154-atlas-integration-panel.json").read_text())["atlas"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "recursive": data["recursive_exact"], "SQLite": data["SQLite_exact"],
        "virtual": data["atlas_records_virtual"] == sum(atlas["global_counts"].values()) == 175048,
        "zero_copy": data["payloads_copied"] == 0,
        "handles32": data["lazy_handles"] == 32, "axes14": data["axes"] == 14,
        "adapters11": data["adapters"] == 11, "routes18": data["routes"] == 18,
        "negatives8": data["negative_routes"] == 8, "queries14": data["queries"] == 14,
        "clients8": data["clients"] == 8, "default": data["default_driver"],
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
    parser.add_argument("--work", type=int, choices=(7500,), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
