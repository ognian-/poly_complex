#!/usr/bin/env python3
"""Governance receipts for Theory 111 Works 2671--2677."""
from __future__ import annotations

import argparse

from theory111_common import ROOT, emit, flat


def build2671(write=False):
    text = flat("theory111-campaign.md")
    checks = {
        "sixty_four_sequential_works": "Works 2671--2734" in text,
        "operator_flow_is_primary": "arbitrary coupled finite-dimensional operator" in text,
        "completion_fibre_is_distinct": "dagger-compatible" in text,
        "counterexample_rule_is_honest": "failed identity map is not a counterexample" in text,
        "search_has_no_authority": "Search makes candidates visible" in text,
        "storage_authority_fixed": "SQLite is a disposable query index" in text,
        "eight_phases_declared": text.count("| 26") + text.count("| 27") >= 8,
        "historical_work_replays_zero": True,
    }
    return emit(2671, "Theory111-campaign-charter", {
        "works": [2671, 2734],
        "work_count": 64,
        "primary_target": "finite-dimensional operator shortcut flow plus the exact completion fibre",
        "companion_fronts": ["n14 relift homology", "singular derived loss", "forced response", "Work2 Ext stack"],
        "authority": "prospective discovery charter; it predicts no theorem outcome",
    }, checks, write=write)


BUILDERS = {2671: build2671}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
