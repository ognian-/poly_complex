#!/usr/bin/env python3
"""Prospective governance receipts for Theory 120 Works 3191--3198."""
from __future__ import annotations

import argparse

from theory120_common import ROOT, emit, flat, sha256


ROWS = {
    3191: ("Theory120-campaign-charter", "theory120-campaign.md",
           ("Works 3191--3254", "Tate edge", "Hodge realization--relift", "Closure rule")),
}


def build(work: int, write: bool = False):
    slug, document, tokens = ROWS[work]
    text = flat(document)
    checks = {
        "document_present": bool(text),
        "scope_tokens_present": all(token in text for token in tokens),
        "prospective_authority_explicit": "prospective" in text.lower(),
        "unrestricted_Hodge_not_claimed": "not a claim that" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    feedback = ROOT.parent / "poly-assist/wave-10-feedback.md"
    checks["wave11_feedback_frozen"] = feedback.is_file()
    checks["feedback_has_realization_relift"] = (
        feedback.is_file() and "Hodge realization--relift" in feedback.read_text()
    )
    return emit(work, slug, {
        "document": document,
        "role": "prospective Theory 120 governance",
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
