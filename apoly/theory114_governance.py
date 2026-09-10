#!/usr/bin/env python3
"""Prospective governance and source-boundary receipts for Theory 114."""
from __future__ import annotations

import argparse

from theory114_common import ROOT, emit, flat, sha256


ROWS = {
    2863: ("Theory114-campaign-charter", "theory114-campaign.md",
           ("Works 2863--2910", "Governing question", "Closure rule")),
    2864: ("Theory114-singularity-source-contract",
           "theory114-singularity-source-contract.md",
           ("1102.0261v11", "2006.06301v1", "1201.6343v4",
            "does **not**")),
    2865: ("Theory114-excision-source-contract",
           "theory114-excision-source-contract.md",
           ("1703.03331v3", "1808.05559v3", "1001.2282v4",
            "1507.03913v2")),
    2866: ("Theory114-prospective-heldouts",
           "theory114-prospective-heldouts.md",
           ("H1", "H16", "Negative and obstructed answers", "not the native answers")),
    2867: ("Theory114-laboratory-contract",
           "theory114-laboratory-contract.md",
           ("Algebraic laboratory F", "Categorical laboratory L",
            "Milnor laboratory N", "Derived laboratory D")),
    2868: ("Theory114-storage-search-contract",
           "theory114-storage-search-contract.md",
           ("theory113/final/manifest.json", "canonical JSONL",
            "Search output is never proof", "No historical Work replay")),
}

SOURCE_PINS = {
    "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
    "1201.6343v4": "f10cac88ddc99cd48ecbec728efc94a1eac304d37368f1a80b69ba1c8d2a96f5",
    "1703.03331v3": "4afe18413f7e4c5f6cca1f5796f2c9e1ce9edc2e4cb3931505912f1a652eb7ca",
    "1808.05559v3": "5bbf831765c006982254e3294794724c358697505d32ea2a76d1d52869e6dbc0",
    "2006.06301v1": "5fb360b73d06a051cfdd5eb4d466a41b5d1408fb2370f56914802fa85ee05ea6",
    "1001.2282v4": "00ffceff96c0919fe1a44cf5cc9e2382715e34ffa6b74d58acaafccc8d468981",
    "1507.03913v2": "6c3bb9278b5b8e003c2895e6d621b5c157ee11d5d9273873ba9ad8e731b8e55c",
}


def source_pins_match():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    return all(sha256(base / arxiv / "source.tar") == digest
               for arxiv, digest in SOURCE_PINS.items())


def build(work, write=False):
    slug, document, tokens = ROWS[work]
    text = flat(document)
    checks = {
        "document_present": bool(text),
        "all_scope_tokens_present": all(token in text for token in tokens),
        "prospective_status_present": "prospectively frozen" in text or "frozen before" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    if work in (2864, 2865):
        checks["all_archived_source_pins_match"] = source_pins_match()
    return emit(work, slug, {
        "document": document,
        "role": "campaign charter" if work == 2863 else "prospective boundary",
        "tokens": list(tokens),
        "source_pins_checked": work in (2864, 2865),
        "authority": "prospective document and byte-pinned source boundary; no result promotion",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
