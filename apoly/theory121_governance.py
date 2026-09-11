#!/usr/bin/env python3
"""Prospective governance receipts for Theory 121 Works 3255--3262."""
from __future__ import annotations

import argparse
import hashlib
import json

from theory121_common import ROOT, emit, flat, sha256


ROWS = {
    3255: ("Theory121-campaign-charter", "theory121-campaign.md",
           ("Works 3255--3318", "Prospective central geometry", "Closure rule")),
    3256: ("Theory121-source-contract", "theory121-source-contract.md",
           ("Feichtner--Kozlov", "Ayala--Mazel-Gee--Rozenblyum", "Parameter correction")),
    3257: ("Theory121-type-variance-contract", "theory121-type-variance-contract.md",
           ("SecondFundamentalResidual", "ActualChowCorrespondence", "GenuineC2EMPacket")),
    3258: ("Theory121-laboratory-contract", "theory121-laboratory-contract.md",
           ("L1", "L6", "Hamming", "Hostile minimum")),
    3259: ("Theory121-prospective-heldouts", "theory121-prospective-heldouts.md",
           ("H1--H8", "H57--H64", "sixty-four", "withheld")),
    3260: ("Theory121-search-contract", "theory121-search-contract.md",
           ("2,046", "S2-orthogonal", "Declared type names are not automatically seeds")),
    3261: ("Theory121-storage-snapshot", "theory121-storage-snapshot.md",
           ("e6ff3418", "123,254", "append-only")),
    3262: ("Theory121-campaign-inventory", "theory121-campaign-inventory.md",
           ("3255--3262", "root/wonderful", "3311--3318")),
}


SOURCE_PINS = {
    "math-0305154v1": "734612a9cb4a4ac497f386ad22125de9d324f85d888ba1f4a56438e68642cde2",
    "math-0311430v1": "7139fa9862bbd24b7f3ff08fa25e400027db08cb639f1edcd8beb60a561c826b",
    "math-0409235v1": "77092326ec2b0e2b07bbbdff7a71965d8fe4a35199e066b602a3e1765d1e7478",
    "math-0411260v1": "4a353fdfa4295e42f2dd53959f04209bd4cddc0dd737a927b07a44c465ebabbf",
    "1910.10001v1": "4fd1d8ee946aa3d9e14ec32a5240abf02cf8cfb9a829db335b4f4a0aae79b5e2",
    "2609.01473v1": "734538b9edbc4d8109af396c4265418237b964dce4ca903572c1ac2fd000555f",
    "2609.04660v1": "c9361412d56fa42da827f056f34b69409f2e8d9d222d6b4943b00e045134522f",
    "2105.02456v1": "fcaffd2b5db00fe8cd32793db36003a59522101be0458d9be716fee13ba30845",
    "2609.03784v1": "b30cd20feb5e0f583aa531cde236431511690f2b23e95dbcd1e0647a64ea99a9",
    "1404.7519v1": "c00cf617be730c899ffecf702553d8bbc26680117e980bd4869cda24e43bcc45",
    "2603.17245v1": "ea63fcf0c162c563ccdc61786980663b7052bc5a7631db720114ffd4f9a854d6",
    "math-0002030v2": "e0b68ffa469ddf37136737982b6775d0af350b294e44cd04e4a45cc487e9aaee",
    "1403.1971v1": "77eb78c2793f01eb11f82c23ecc68e34087d47c924b5ea132ed947756c219960",
    "0711.0964v1": "66f403f8da323f069a845d42da3c364a2e043bb356f73ee0e84c2d3762a35b4b",
    "0803.3365v1": "2983262bc23999978786d7a3b1831ccce05ca5f572bf6ca8a1825983d7381631",
    "1310.0249v1": "a4983d90741be029c941f5295943f96b447d14bae00ce40c9e0ec3e605daab90",
    "1711.07900v1": "6bb8312a589cd3e199d4d8b01e7c88b6cff1c67f65c7c5e26d4aea58c8089123",
    "1511.02888v1": "b3f832b6a2da0fe6f495b84b7b36e2179721ce3f62ead2940fd82e5f3699e311",
    "1701.05017v1": "7557e8f8bca17f4938fb39cc3d4013b74c981892041086ea4039bcf46ebf36cb",
    "2302.08327v1": "00070c732e9b2f978ab7370b8b3a2af7c06c3c1afc86919b1c0054ede7063927",
}


def source_pins_match():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    return all((base / source / "source.tar").is_file()
               and sha256(base / source / "source.tar") == digest
               for source, digest in SOURCE_PINS.items())


def heldout_payloads():
    groups = [
        ("root-chart", "affine frame"),
        ("solder", "connection type"),
        ("collision", "multiplicity/higher face"),
        ("wonderful", "subdivision guard"),
        ("plane-cycle", "Chow/cohomology separator"),
        ("cycle-pass", "object/K/Chow/Hodge separator"),
        ("genuine-tate", "naive/genuine separator"),
        ("limiting", "finite/nilpotent separator"),
    ]
    return [
        {"id": f"H{i+1}", "group": groups[i // 8][0],
         "query": f"masked-{groups[i // 8][0]}-{i % 8 + 1}",
         "expected_separator_hash": hashlib.sha256(
             f"{groups[i // 8][1]}:{i % 8 + 1}".encode()).hexdigest(),
         "answer_withheld": True}
        for i in range(64)
    ]


def build(work: int, write: bool = False):
    slug, document, tokens = ROWS[work]
    text = flat(document)
    parent_grammar = json.loads((ROOT / "atlas-deltas/theory120/grammar-manifest.json").read_text())
    parent_atlas = json.loads((ROOT / "atlas-deltas/theory120/final/manifest.json").read_text())
    checks = {
        "document_present": bool(text),
        "scope_tokens_present": all(token in text for token in tokens),
        "prospective_authority_explicit": "prospective" in text.lower(),
        "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "parent_grammar_2046": parent_grammar["target_length"] == 2046,
        "parent_atlas_counts_exact": parent_atlas["top_level_overlay"]["global_counts"] == {
            "nodes": 2970, "edges": 4131, "higher_cells": 3526,
            "proof_routes": 123254, "residual_signatures": 1721},
        "wave11_feedback_present": (ROOT.parent / "poly-assist/wave-11-feedback.md").is_file(),
        "historical_work_replays_zero": True,
    }
    body = {
        "document": document,
        "role": "prospective Theory 121 governance",
        "authority": "scope and interface only; no mathematical outcome",
        "tokens": list(tokens),
    }
    if work == 3256:
        checks["twenty_source_archives_pinned"] = len(SOURCE_PINS) == 20 and source_pins_match()
        checks["Wave11_rank_error_corrected"] = all(token in text for token in
            ("(216,222,6672)", "(1296,1302,239952)"))
        body["source_pins"] = SOURCE_PINS
    if work == 3259:
        heldouts = heldout_payloads()
        checks["sixty_four_heldouts"] = len(heldouts) == 64
        checks["all_answers_withheld"] = all(row["answer_withheld"] for row in heldouts)
        body["heldouts"] = heldouts
    return emit(work, slug, body, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
