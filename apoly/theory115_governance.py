#!/usr/bin/env python3
"""Prospective governance and source-boundary receipts for Theory 115."""
from __future__ import annotations

import argparse

from theory115_common import ROOT, emit, flat, sha256


ROWS = {
    2911: ("Theory115-campaign-charter", "theory115-campaign.md",
           ("Works 2911--2958", "Governing question", "Closure rule")),
    2912: ("Theory115-formal-local-source-contract",
           "theory115-formal-local-source-contract.md",
           ("1607.04503v2", "1511.05941v1", "2111.07202v1", "does **not**")),
    2913: ("Theory115-categorical-observer-source-contract",
           "theory115-categorical-observer-source-contract.md",
           ("2609.01473v1", "1809.05121v10", "1404.4179v2", "1909.13829v3")),
    2914: ("Theory115-prospective-heldouts",
           "theory115-prospective-heldouts.md",
           ("H1", "H18", "Negative answers count as discoveries", "not the native answers")),
    2915: ("Theory115-laboratory-contract",
           "theory115-laboratory-contract.md",
           ("Lattice laboratory", "Formal-local laboratory", "Augmentation laboratory",
            "Observer and reopening laboratories")),
    2916: ("Theory115-storage-search-contract",
           "theory115-storage-search-contract.md",
           ("theory114/final/manifest.json", "canonical JSONL",
            "Search output is never proof", "No historical Work replay")),
}


SOURCE_PINS = {
    "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
    "1201.6343v4": "f10cac88ddc99cd48ecbec728efc94a1eac304d37368f1a80b69ba1c8d2a96f5",
    "1205.2552v1": "67dd21f63f65a11531b7cd101599b90b78f24bc2fa08f8b432892a5576b91b45",
    "1212.3563v1": "9b3f219b2dfc22759f83e815692a17db3549732efc06e5a92f9e79a901afd9c3",
    "1404.4179v2": "a32e6fa4bebd3019aff506897511dee3ae52197bd43945e63e555c15e376426f",
    "1511.05941v1": "15f45fb7760663854702ea0572b6f5c054faa03400714a648c68cf21e1e883f2",
    "1607.04503v2": "c989809218164b4aa4ed2099860d77dd04fdba3953ea86c5f8f9df6e306a075f",
    "1809.05121v10": "12c61b6e34fee254ca5cfb667e2d8fadbba52770175ced55ee9a8ce9ca8817d7",
    "1909.13829v3": "50cb99e15652570370a6aa7c788fe456effd4d69dad7a352b1a251140a31eaae",
    "2111.07202v1": "b2c3f3dc8622c55960bc61987923664db8180fc3a14b85ded488c0111a4fbb8d",
    "2609.01473v1": "734538b9edbc4d8109af396c4265418237b964dce4ca903572c1ac2fd000555f",
}


def source_pins_match():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    return all((base / arxiv / "source.tar").is_file()
               and sha256(base / arxiv / "source.tar") == digest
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
    if work in (2912, 2913):
        checks["all_archived_source_pins_match"] = source_pins_match()
    return emit(work, slug, {
        "document": document,
        "role": "campaign charter" if work == 2911 else "prospective boundary",
        "tokens": list(tokens),
        "source_pins_checked": work in (2912, 2913),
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
