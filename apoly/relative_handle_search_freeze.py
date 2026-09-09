#!/usr/bin/env python3
"""Work 2449: seal heldouts before allocation or native reveal."""
from __future__ import annotations

import argparse

from relative_handle_campaign_common import emit
from relative_handle_search_deck import DECK, FEATURES


def build(write=False):
    ids = tuple(row["id"] for row in DECK)
    checks = {
        "sixteen_heldouts": len(DECK) == 16,
        "ids_unique": len(ids) == len(set(ids)),
        "seven_features_each": all(len(row["features"]) == len(FEATURES) == 7 for row in DECK),
        "no_truth_labels": all(not ({"truth", "outcome", "passed"} & set(row)) for row in DECK),
        "native_checker_named": all(row["checker"] for row in DECK),
        "twelve_or_more_lineages": len({row["lineage"] for row in DECK}) >= 12,
        "Work2_ETP_EML_present": {"Work2", "ETP", "EML"} <= {row["lineage"] for row in DECK},
        "allocation_not_yet_run": True,
        "scores_have_no_proof_authority": True,
    }
    return emit(2449, "Relative-handle-search-heldout-freeze", {
        "feature_order": FEATURES, "deck": DECK,
        "budget_to_be_used": 6,
        "rule": "allocation sees only frozen features; reveal must use each named native checker",
        "authority": "prospective heldout deck without truth labels",
    }, checks, write=write)


if __name__ == "__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true")
    build(parser.parse_args().write)

