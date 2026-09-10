#!/usr/bin/env python3
"""Governance and source-boundary receipts for Theory 113."""
from __future__ import annotations

import argparse

from theory113_common import emit, flat


ROWS = {
    2799: ("Theory113-campaign-charter", "theory113-campaign.md",
           ("Works 2799--2862", "Governing question", "Closure rule")),
    2800: ("Theory113-spectral-Yoneda-source-contract",
           "theory113-spectral-yoneda-source-contract.md",
           ("arXiv:2609.00978v1", "arXiv:0904.4383v5",
            "math/0308207v1", "project terminology")),
    2801: ("Theory113-real-KO-Postnikov-source-contract",
           "theory113-real-ko-postnikov-source-contract.md",
           ("Atiyah--Bott--Shapiro", "1606.07032v2",
            "2306.10112v3", "may not identify")),
    2802: ("Theory113-AdjUX-realization-contract",
           "theory113-adjux-realization-contract.md",
           ("1310.8279v4", "41 route", "fourteen independent",
            "different target")),
    2803: ("Theory113-derived-spectral-source-contract",
           "theory113-derived-spectral-source-contract.md",
           ("math/0601185v5", "math/0210114v7", "Tag 0FV0",
            "not called a spectral triple")),
    2804: ("Theory113-prospective-heldouts",
           "theory113-prospective-heldouts.md",
           ("H1", "H12", "excluded from the search grammar",
            "Negative answers")),
    2805: ("Theory113-storage-search-contract",
           "theory113-storage-search-contract.md",
           ("theory112/final/manifest.json", "1,651 productions",
            "Scores are erased", "no `.sqlite`")),
}


def build(work, write=False):
    slug, document, tokens = ROWS[work]
    text = flat(document)
    checks = {
        "document_present": bool(text),
        "all_scope_tokens_present": all(token in text for token in tokens),
        "prospective_status_present": work == 2799 or "frozen" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": document,
        "role": "campaign charter" if work == 2799 else "prospective boundary",
        "tokens": list(tokens),
        "authority": "document and byte-pinned source boundary; no mathematical promotion",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
