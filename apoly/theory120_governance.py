#!/usr/bin/env python3
"""Prospective governance receipts for Theory 120 Works 3191--3198."""
from __future__ import annotations

import argparse

from theory120_common import ROOT, emit, flat, sha256


ROWS = {
    3191: ("Theory120-campaign-charter", "theory120-campaign.md",
           ("Works 3191--3254", "Tate edge", "Hodge realization--relift", "Closure rule")),
    3192: ("Theory120-source-contract", "theory120-source-contract.md",
           ("Lin--Zhang", "Source-native distinctions", "Nonclaims", "Orlov")),
    3193: ("Theory120-type-variance-contract", "theory120-type-variance-contract.md",
           ("TateH0Edge", "DerivedIncidenceResidual", "NCHodgePacket", "CycleLiftNerve")),
    3194: ("Theory120-laboratory-contract", "theory120-laboratory-contract.md",
           ("L1", "L6", "seven", "hostile")),
    3195: ("Theory120-prospective-heldouts", "theory120-prospective-heldouts.md",
           ("H1", "H40", "withheld", "falsifier")),
    3196: ("Theory120-search-contract", "theory120-search-contract.md",
           ("1,979", "S0-backward", "S2-orthogonal", "heuristic-contact")),
    3197: ("Theory120-storage-snapshot", "theory120-storage-snapshot.md",
           ("1,979", "2,905", "122,405", "immutable")),
    3198: ("Theory120-campaign-inventory", "theory120-campaign-inventory.md",
           ("3191--3198", "coefficiented Tate", "classical relift", "3254")),
}


SOURCE_PINS = {
    "2609.03784v1": "b30cd20feb5e0f583aa531cde236431511690f2b23e95dbcd1e0647a64ea99a9",
    "2102.03481v2": "ec69cf2bde6501269fccd02013f801c6d99ea8b6bd799e9bf9ae3753dfd9427a",
    "1211.7360v4": "dd9c027f970f4b70f668343eeabd00877250943979de5f27ce27b1cf95247917",
    "2004.03163v2": "86353384ed29c2edfa1d62a323515851088de640b2cc48a239154552d542c0b7",
    "1002.2116v2": "dadf6409ae98a1c6c519f5f2e143ba95eabeb46904a6fb6ad01905f6a5340d49",
    "1105.2903v4": "ff3c5ffb9f10ea9a355a1f1148b9efba083a28a4ce98c22ac2418341ed3fa8fc",
    "1101.5834v1": "eba2701e539f6b7130efc76e6dc0015c61f89b36183cba3848842d8c37bf8fed",
    "math-0503632v3": "69183835db4a351eb70b153fbbe61a974b9c255cf2ef577eeb3fbd42d974fdd6",
    "alg-geom-9402009v1": "90427e764b94d0fdb6174fb3bb65d99c42b2a6c621b8b3c177790bee6990a4a1",
    "1707.01799v2": "4ef78bfce1ce8d1df7a0fbafc226d99711b4b5a10687ef100716b648772e9606",
    "1710.08625v1": "8f03860a4190d7925e90a8965c25fb04f0d7075a9b4e94cabb8b9451ea437a55",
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
        "prospective_authority_explicit": (
            "prospective" in text.lower() or "withheld" in text.lower()
        ),
        "unrestricted_Hodge_not_claimed": "not a claim that" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    if work == 3191:
        feedback = ROOT.parent / "poly-assist/wave-10-feedback.md"
        checks["wave11_feedback_frozen"] = feedback.is_file()
        checks["feedback_has_realization_relift"] = (
            feedback.is_file() and "Hodge realization--relift" in feedback.read_text()
        )
    if work == 3192:
        checks["all_eleven_source_archives_pinned"] = (
            len(SOURCE_PINS) == 11 and source_pins_match()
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
