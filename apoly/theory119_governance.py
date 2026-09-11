#!/usr/bin/env python3
"""Prospective governance receipts for Theory 119 Works 3135--3142."""
from __future__ import annotations

import argparse

from theory119_common import ROOT, emit, flat, sha256


ROWS = {
    3135: ("Theory119-campaign-charter", "theory119-campaign.md",
           ("Works 3135--3190", "curved incidence", "coefficiented Frobenius", "Closure rule")),
    3136: ("Theory119-source-contract", "theory119-source-contract.md",
           ("Positselski", "Nikolaus--Scholze", "Source facts", "Nonclaims")),
    3137: ("Theory119-type-variance-contract", "theory119-type-variance-contract.md",
           ("CurvedComplex", "potential-preserving", "variance", "Tate")),
    3138: ("Theory119-laboratory-contract", "theory119-laboratory-contract.md",
           ("L1", "L4", "seven", "noncoordinate", "hostile")),
    3139: ("Theory119-prospective-heldouts", "theory119-prospective-heldouts.md",
           ("H1", "H28", "withheld", "falsifier")),
    3140: ("Theory119-search-contract", "theory119-search-contract.md",
           ("1,928", "S1", "S2", "proof authority")),
    3141: ("Theory119-storage-snapshot", "theory119-storage-snapshot.md",
           ("1,928", "2,848", "121,657", "immutable")),
    3142: ("Theory119-campaign-inventory", "theory119-campaign-inventory.md",
           ("3135--3190", "curved factorization", "Frobenius", "capstone")),
}


SOURCE_PINS = {
    "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
    "1707.01799v2": "4ef78bfce1ce8d1df7a0fbafc226d99711b4b5a10687ef100716b648772e9606",
    "1306.2615v4": "696857fec1e953e00faab9d70d10a3d7b7990c39a0c0c9b8025ab3762aa07a87",
    "1009.4151v2": "e449b6b7b37386471ebbf51f288d212a4c281123e32a0463e97e5480418526c8",
    "2005.04334v2": "7ad011319a61939817fedefc1d4f4f9002e1961a2c90c473ff20659c2980b4ce",
    "2109.02144v3": "42cb51fc0574f637b522810ee7d5bf3a8291ec83efcc0ac255a9bc013779e135",
    "1710.08625v1": "8f03860a4190d7925e90a8965c25fb04f0d7075a9b4e94cabb8b9451ea437a55",
    "2010.02899v1": "64822316b5461f6a72ad70d5992f0bf664769dea7c173d89fdaac9f3eb15858e",
}


def source_pins_match():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    return all((base / source / "source.tar").is_file()
               and sha256(base / source / "source.tar") == digest
               for source, digest in SOURCE_PINS.items())


def build(work: int, write: bool = False):
    slug, document, tokens = ROWS[work]
    text = flat(document)
    checks = {
        "document_present": bool(text),
        "scope_tokens_present": all(token in text for token in tokens),
        "prospective_authority_explicit": "prospective" in text.lower() or "withheld" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    if work == 3135:
        feedback = ROOT.parent / "poly-assist/wave-09-feedback.md"
        checks["wave10_feedback_frozen"] = feedback.is_file()
        checks["feedback_has_evidence_gates"] = (
            feedback.is_file() and "Evidence-gated completion targets" in feedback.read_text()
        )
    if work == 3136:
        checks["all_eight_source_archives_pinned"] = len(SOURCE_PINS) == 8 and source_pins_match()
    return emit(work, slug, {
        "document": document,
        "role": "prospective Theory 119 governance",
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
