#!/usr/bin/env python3
"""Work 2341: close the ledger and freeze the earned successor frontier."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2341-Witt-Cech-successor-frontier/v1"
ARCHIVE = "evidence/Witt-Cech-successor-frontier-v1.json"


def build(write=False):
    ledger = (ROOT / "witt-cech-strong-morse-campaign-ledger.md").read_text()
    frontier = (ROOT / "relative-strategy-derived-effectivity-frontier.md").read_text()
    flat = " ".join(frontier.split())
    theory = json.loads((ROOT / "evidence/Witt-Cech-theory105-v1.json").read_text())
    source_controls = json.loads((ROOT / "evidence/Strong-Morse-source-controls-v1.json").read_text())
    checks = {
        "Theory105_passes": theory["failures"] == 0,
        "ledger_covers_2297_through_2341": "2297--2300" in ledger and "2338--2341" in ledger,
        "six_frontier_lanes": all(f"## {letter}." in frontier for letter in "ABCDEF"),
        "C4_resolution_first": "Resolve the isolated `C4`" in frontier,
        "relative_boundary_required": "semantic boundary" in frontier,
        "object_strategy_bicomplex_required": "Strategy/object spectral coupling" in frontier,
        "genuine_effectivity_required": "finite stack in groupoids" in flat,
        "infinite_completion_source_gate": "Mittag--Leffler" in frontier,
        "metric_connection_cochain_required": "Cech 1-cochain" in frontier,
        "full_not_pure_search_test": "Use full, not pure" in frontier,
        "finite_relative_target_theorem": "boundary-preserving strategy/object descent theorem" in frontier,
        "near_miss_matches_evidence": "unresolved_C4_near_miss" in source_controls,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "successor": "RelativeStrategyDerivedEffectivity",
        "lanes": ("relative strong Morse", "strategy/object spectral coupling", "genuine effectivity", "infinite arithmetic completion", "connection-valued apartments", "comparative search experiment"),
        "first_target": "finite boundary-preserving strategy/object descent theorem",
        "authority": "earned prospective frontier",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
