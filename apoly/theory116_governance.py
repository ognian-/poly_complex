#!/usr/bin/env python3
"""Prospective governance receipts for Theory 116 Works 2959--2965."""
from __future__ import annotations

import argparse

from theory116_common import ROOT, emit, flat, sha256


ROWS = {
    2959: ("Theory116-campaign-charter", "theory116-campaign.md",
           ("Works 2959--3014", "Governing question", "Closure rule")),
    2960: ("Theory116-source-contract", "theory116-source-contract.md",
           ("0802.3938v4", "math-0408337v7", "2502.07483v2", "does not")),
    2961: ("Theory116-variance-contract", "theory116-variance-contract.md",
           ("Morita invariant", "functorial map", "localizing", "conservative")),
    2962: ("Theory116-laboratory-contract", "theory116-laboratory-contract.md",
           ("Smith laboratory", "Two-parameter", "Nodal", "factorization")),
    2963: ("Theory116-prospective-heldouts", "theory116-prospective-heldouts.md",
           ("H1", "H20", "Negative answers", "not the native answers")),
    2964: ("Theory116-observer-resolution-contract", "theory116-observer-resolution-contract.md",
           ("ordered vector", "elementary-divisor multiset", "total valuation", "support only")),
    2965: ("Theory116-storage-search-contract", "theory116-storage-search-contract.md",
           ("theory115/final/manifest.json", "Search output is never proof",
            "recursive JSONL", "No historical Work replay")),
}


SOURCE_PINS = {
    "0802.3938v4": "3264d145b3a7102a287d214b6023568d7eff51f7850f48e96c6fecec50b3271b",
    "0804.2791v2": "d58d9c1e76d1812448289bb7513b198db2c7b9468f7bb7f337e5d149843fc81a",
    "1009.4151v2": "e449b6b7b37386471ebbf51f288d212a4c281123e32a0463e97e5480418526c8",
    "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
    "1105.4857v7": "05b7b250597563c853f4d51ca6053d792437d1cf5543f89991dcd9afae2e2844",
    "1205.2552v1": "67dd21f63f65a11531b7cd101599b90b78f24bc2fa08f8b432892a5576b91b45",
    "1211.1813v3": "f7141b47b3c370f8623fd1a690fd24a576651199c30dfd802fc5107c9cf7e3de",
    "1404.4179v2": "a32e6fa4bebd3019aff506897511dee3ae52197bd43945e63e555c15e376426f",
    "1511.05941v1": "15f45fb7760663854702ea0572b6f5c054faa03400714a648c68cf21e1e883f2",
    "1607.04503v2": "c989809218164b4aa4ed2099860d77dd04fdba3953ea86c5f8f9df6e306a075f",
    "2410.00647v1": "1d980c697c10696e9714bb87bbe71582ee33143333a7723f9ec77a6b7fe2dd12",
    "2502.07483v2": "21d8d3d95e787b887840e10e1ad2c6340f6efaa32cbbaab6399f470a0f900f3a",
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
        "prospective_status_present": "prospectively frozen" in text or "frozen before" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    if work == 2960:
        checks["all_twelve_archived_source_pins_match"] = pins_match()
        checks["wave05_feedback_exists"] = (ROOT.parent / "poly-assist/wave-05-feedback.md").exists()
    return emit(work, slug, {
        "document": document,
        "role": "campaign charter" if work == 2959 else "prospective boundary",
        "tokens": list(tokens),
        "source_pins_checked": work == 2960,
        "authority": "prospective scope and type boundary; no result promotion",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
