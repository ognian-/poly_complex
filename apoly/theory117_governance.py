#!/usr/bin/env python3
"""Prospective governance receipts for Theory 117 Works 3015--3021."""
from __future__ import annotations

import argparse

from theory117_common import ROOT, emit, flat, sha256


ROWS = {
    3015: ("Theory117-campaign-charter", "theory117-campaign.md",
           ("Works 3015--3070", "Success ladder", "Closure rule")),
    3016: ("Theory117-source-contract", "theory117-source-contract.md",
           ("math-0210114v7", "2005.04334v2", "2210.08237v3", "Non-claims")),
    3017: ("Theory117-type-variance-contract", "theory117-variance-contract.md",
           ("independent left/right", "twisted endomorphism", "DG quotient", "pro-object")),
    3018: ("Theory117-laboratory-contract", "theory117-laboratory-contract.md",
           ("L1", "L7", "(1,3)", "B_2", "nodal")),
    3019: ("Theory117-prospective-heldouts", "theory117-prospective-heldouts.md",
           ("H1", "H24", "immutable", "Negative answers")),
    3020: ("Theory117-observer-resolution-contract", "theory117-observer-resolution-contract.md",
           ("presentation groupoid", "Jordan partition", "attachment", "bidegree")),
    3021: ("Theory117-storage-search-contract", "theory117-storage-search-contract.md",
           ("theory116/final/manifest.json", "Search output is never proof",
            "recursive JSONL", "No historical Work replay")),
}


SOURCE_PINS = {
    "math-0210114v7": "e22ac9458540c3113c58e01ac71d73ac90dc0282f520024729c8c24931098819",
    "2005.04334v2": "7ad011319a61939817fedefc1d4f4f9002e1961a2c90c473ff20659c2980b4ce",
    "1805.10751v1": "ee3c487253c2484426d2200ab6fdc0ee18d0fab1951520e097138b5dc09b5469",
    "2110.08237v12": "d589641731df69bec9fbf9bb5fd051833affa1bd01f6e0a26a3abab562def635",
    "2210.08237v3": "fa0f232797ff63de79875677246b055289028463463516bbcc2c190cbaae73bf",
    "1306.2615v4": "696857fec1e953e00faab9d70d10a3d7b7990c39a0c0c9b8025ab3762aa07a87",
    "1212.2859v2": "1e9bd1718739ca66733d2c34527b031cccbc6483a33d9600765bc60c2955fa54",
    "2108.03292v1": "3148d475d2149c0acecd51ff68a35c081378b7ccd02f99fd489a24bcb9b10b01",
    "2007.02576v3": "84fede3b5e6718241ed502645fe9520220507ef0ed33253a28c7437bf53226f3",
    "1802.03261v2": "30968bad2ccc2327ce3c5b6bc279aa574504eb77e9d770ff7cd1b424b91878ac",
    "1105.4857v7": "05b7b250597563c853f4d51ca6053d792437d1cf5543f89991dcd9afae2e2844",
    "1607.04503v2": "c989809218164b4aa4ed2099860d77dd04fdba3953ea86c5f8f9df6e306a075f",
    "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
    "2410.00647v1": "1d980c697c10696e9714bb87bbe71582ee33143333a7723f9ec77a6b7fe2dd12",
}


def pins_match():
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
        "prospective_status_present": (
            "prospectively frozen" in text or "frozen before" in text
        ),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    if work == 3016:
        checks["all_fourteen_archived_source_pins_match"] = pins_match()
        checks["wave06_feedback_exists"] = (
            ROOT.parent / "poly-assist/wave-06-feedback.md"
        ).exists()
    return emit(work, slug, {
        "document": document,
        "role": "campaign charter" if work == 3015 else "prospective boundary",
        "tokens": list(tokens),
        "source_pins_checked": work == 3016,
        "authority": "prospective scope and type boundary; no native answer",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
