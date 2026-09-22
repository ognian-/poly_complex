#!/usr/bin/env python3
"""Deterministic replay of Theory234 construction panels."""
from __future__ import annotations

import argparse
import json

from theory234_common import ROOT, finalize_panel, load, seal, valid_digest, write_json
from theory234_governance import build as governance_build
from theory234_extremal_fold import build as extremal_build
from theory234_bellman import build as bellman_build
from theory234_markov import build as markov_build
from theory234_comparison import build as comparison_build
from theory234_frontier import build as frontier_build
from theory234_corpus import build as corpus_build
from theory234_halo import build as halo_build
from theory234_search import build as search_build
from theory234_adjudication import build as adjudication_build
from theory234_formal import build as formal_build
from theory234_reconstruction import build as reconstruction_build


BUILDERS = (
    ("governance", governance_build, "theory234-governance.json", "theory234-governance-computation-panel.json"),
    ("extremal", extremal_build, "theory234-extremal-fold.json", "theory234-extremal-fold-computation-panel.json"),
    ("bellman", bellman_build, "theory234-bellman.json", "theory234-bellman-computation-panel.json"),
    ("markov", markov_build, "theory234-markov.json", "theory234-markov-computation-panel.json"),
    ("comparison", comparison_build, "theory234-comparison.json", "theory234-comparison-computation-panel.json"),
    ("frontier", frontier_build, "theory234-frontier.json", "theory234-frontier-computation-panel.json"),
    ("corpus", corpus_build, "theory234-corpus.json", "theory234-corpus-computation-panel.json"),
    ("halo", halo_build, "theory234-halo.json", "theory234-halo-computation-panel.json"),
    ("search", search_build, "theory234-search.json", "theory234-search-computation-panel.json"),
    ("adjudication", adjudication_build, "theory234-adjudication.json", "theory234-adjudication-computation-panel.json"),
    ("reconstruction", reconstruction_build, "theory234-independent-reconstruction.json", "theory234-reconstruction-computation-panel.json"),
)


def build(write=False):
    rows = []
    for name, builder, result_path, panel_path in BUILDERS:
        panel, result = builder(False)
        frozen_result, frozen_panel = load(result_path), load(panel_path)
        rows.append({"name": name, "result": result_path, "panel": panel_path,
                     "result_digest_match": result["digest"] == frozen_result["digest"],
                     "panel_digest_match": panel["digest"] == frozen_panel["digest"],
                     "failures": panel["failures"]})
    formal_panel, formal_receipt, _ = formal_build(False)
    frozen_receipt, frozen_formal = load("theory234-lean-build-receipt.json"), load("theory234-formal-computation-panel.json")
    rows.append({"name": "formal", "result": "theory234-lean-build-receipt.json",
                 "panel": "theory234-formal-computation-panel.json",
                 "result_digest_match": formal_receipt["digest"] == frozen_receipt["digest"],
                 "panel_digest_match": formal_panel["digest"] == frozen_formal["digest"],
                 "failures": formal_panel["failures"]})
    result = seal({"schema": "Theory234-deterministic-replay-v1", "rows": rows,
                   "historical_work_replays": 0,
                   "meaning": "campaign constructors were re-executed; prior work ledgers were not replayed",
                   "automatic_promotions": 0})
    checks = {
        "twelve_builders": len(rows) == 12,
        "all_result_digests_match": all(row["result_digest_match"] for row in rows),
        "all_panel_digests_match": all(row["panel_digest_match"] for row in rows),
        "all_panels_green": all(row["failures"] == 0 for row in rows),
        "all_frozen_digests_valid": all(valid_digest(load(row["result"])) and valid_digest(load(row["panel"])) for row in rows),
        "historical_replays_zero": result["historical_work_replays"] == 0,
        "automatic_promotions_zero": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory234-replay-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory234-replay.json", result)
        write_json(ROOT / "theory234-replay-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "builders": len(result["rows"]),
                      "matches": sum(row["result_digest_match"] and row["panel_digest_match"] for row in result["rows"])}, indent=2))
    raise SystemExit(bool(panel["failures"]))

