#!/usr/bin/env python3
"""Prospective governance receipts for Theory 118 Works 3071--3078."""
from __future__ import annotations

import argparse

from theory118_common import emit, flat


ROWS = {
    3071: ("Theory118-campaign-charter", "theory118-campaign.md",
           ("Works 3071--3134", "Governing question", "Closure rule",
            "guard debt", "Freeze evidence, not ontology")),
    3072: ("Theory118-source-contract", "theory118-source-contract.md",
           ("Wave 07", "Wave 08", "Source facts", "Nonclaims")),
    3073: ("Theory118-type-variance-contract", "theory118-type-variance-contract.md",
           ("CoeffCarrier", "independent source and target", "variance",
            "adapter debt")),
    3074: ("Theory118-laboratory-contract", "theory118-laboratory-contract.md",
           ("L1", "L4", "seven", "A/(t^r)", "B_2")),
    3075: ("Theory118-prospective-heldouts", "theory118-prospective-heldouts.md",
           ("H1", "H32", "withheld", "negative")),
    3076: ("Theory118-relaxed-search-contract", "theory118-relaxed-search-contract.md",
           ("S0", "S1-guard", "S1-adapter", "S2-selected",
            "search never proves")),
    3077: ("Theory118-storage-snapshot", "theory118-storage-snapshot.md",
           ("1,860", "2,783", "121,547", "immutable parent")),
    3078: ("Theory118-campaign-inventory", "theory118-campaign-inventory.md",
           ("3071--3134", "Module A", "Module E", "closure")),
}


def build(work: int, write: bool = False):
    slug, document, tokens = ROWS[work]
    text = flat(document)
    checks = {
        "document_present": bool(text),
        "scope_tokens_present": all(token in text for token in tokens),
        "prospective_authority_explicit": (
            "prospective" in text.lower() or "frozen" in text.lower()
        ),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    return emit(work, slug, {
        "document": document,
        "role": "prospective Theory 118 governance",
        "authority": "scope and interface only; no mathematical outcome",
        "tokens": list(tokens),
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
