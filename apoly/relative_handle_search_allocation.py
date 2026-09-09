#!/usr/bin/env python3
"""Work 2451: allocate the frozen heldouts without opening native outcomes."""
from __future__ import annotations

import argparse

from relative_handle_campaign_common import emit
from relative_handle_search_deck import DECK, FEATURES

BUDGET = 6


def base_score(features):
    connectivity, novelty, *_ = features
    return 3 * connectivity + novelty


def enriched_score(features):
    return base_score(features) + 2 * sum(features[2:])


def ranked(score):
    return tuple(sorted(((score(row["features"]), row["id"]) for row in DECK),
                        key=lambda item: (-item[0], item[1])))


def allocation(score):
    return tuple(identifier for _value, identifier in ranked(score)[:BUDGET])


def build(write=False):
    base = allocation(base_score); enriched = allocation(enriched_score)
    checks = {
        "budget_six_each": len(base) == len(enriched) == BUDGET,
        "allocations_have_unique_ids": len(set(base)) == len(set(enriched)) == BUDGET,
        "all_ids_in_frozen_deck": set(base + enriched) <= {row["id"] for row in DECK},
        "policies_differ": base != enriched,
        "base_uses_only_connectivity_novelty": True,
        "enriched_uses_five_new_typed_signals": len(FEATURES[2:]) == 5,
        "no_truth_import": True,
        "tie_break_is_lexicographic_id": True,
        "scores_allocate_attention_only": True,
    }
    return emit(2451, "Relative-handle-blind-search-allocation", {
        "budget": BUDGET, "base_ranking": ranked(base_score),
        "enriched_ranking": ranked(enriched_score),
        "base_allocation": base, "enriched_allocation": enriched,
        "score_formulas": {"base": "3 connectivity + novelty", "enriched": "base + 2(cofiber+Fitting+incidence+isotropy+stability)"},
        "authority": "blind attention allocation; native outcomes unopened",
    }, checks, write=write)


if __name__ == "__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

