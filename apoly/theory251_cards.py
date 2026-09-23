#!/usr/bin/env python3
"""Export genuinely arm-blind Theory251 candidate cards for local reviewers."""
from __future__ import annotations

from theory241_common import ROOT, load, seal, write_json


def build():
    preprobe = load("theory251-preprobe.json")
    by_id = {}
    for case in preprobe["cases"]:
        for card in case["blinded_cards"]:
            by_id.setdefault(card["card_id"], card)
    return seal({"schema": "Theory251-blind-review-cards-v1",
                 "preprobe_digest": preprobe["digest"],
                 "cards": [by_id[key] for key in sorted(by_id)],
                 "redacted": ["arm", "score", "rank", "crosswalk", "expected_answer"],
                 "automatic_promotions": 0})


if __name__ == "__main__":
    receipt = build()
    write_json(ROOT / "theory251-review-cards.json", receipt)
    print({"cards": len(receipt["cards"]), "digest": receipt["digest"]})
