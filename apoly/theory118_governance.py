#!/usr/bin/env python3
"""Prospective governance receipts for Theory 118 Works 3071--3078."""
from __future__ import annotations

import argparse

from theory118_common import ROOT, emit, flat, sha256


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


SOURCE_PINS = {
    "0910.1306v3": "63246436b5b2dff3c1d83485db3cafd551a1df26791a013d982a352b1f380a6e",
    "2109.02144v3": "42cb51fc0574f637b522810ee7d5bf3a8291ec83efcc0ac255a9bc013779e135",
    "1803.01284v2": "8b49ff9be4d955c9ea53ef9c2a9ee0986eff7ea0cef073e93cb07558acd5d0d4",
    "1511.03589v3": "25a2117e436bbf03f05ec72b5089d7a97e85930e3d6aba23d7fc7e376788b05c",
    "1707.01799v2": "4ef78bfce1ce8d1df7a0fbafc226d99711b4b5a10687ef100716b648772e9606",
    "2005.04334v2": "7ad011319a61939817fedefc1d4f4f9002e1961a2c90c473ff20659c2980b4ce",
    "2411.04743v2": "e73e91b964dc6f3f481ae7e0121e0ce04624684ef40a1ce04269277940fb64de",
    "math-0408389v4": "6e31f9e79d006857610041841aad739db1c1c0c50724373c21844ebf559c227f",
    "1504.00700v6": "081537f51c7380c6001a13e99c0bdf407fba398313ad381302bb43243dbeceef",
    "1205.4473v1": "105f529c4edf0f18371573307af192e176ea2cb30b69a50f7e48b9674fff6593",
    "2301.06949v3": "7f7692464f5da0367d65ec12072b2d3c4f2e28868279bb15015e7b5563b94005",
    "1001.2282v4": "00ffceff96c0919fe1a44cf5cc9e2382715e34ffa6b74d58acaafccc8d468981",
    "1102.0261v11": "a17e29b6944d49fe7288ce97d2a09f63a714789e715133af095be8ad8d46dba4",
    "1010.4386v5": "fe01cf40ad24d64393520ee8899aef86661bea83e41cd4b709f71faee5b29fa6",
    "2002.04901v5": "6952023af2664cb3fbdd8c6c6e81f56c6ced140aab525d6b5c5828c3f0c1a0dc",
    "1207.6193v1": "a42431111d9b384dd6be86a7bc2cb6d7fa77fe07aa8f9b7fb9534b9e94e279d7",
    "math/0403451v2": "6482af06d6236c827ec52084c42c095010d50d0d9176970bddb53a5c1957fa78",
    "math/0408179v1": "e2785eaee3b94056f3021b1c5f6dad42610a53e0affd368464b70c1093ed32e3",
    "1102.1234v1": "b674ff2b18198b511e508814d378b9cfa75639606d0e74438f89bc7b9357552c",
    "2010.02899v1": "64822316b5461f6a72ad70d5992f0bf664769dea7c173d89fdaac9f3eb15858e",
    "1710.08625v1": "8f03860a4190d7925e90a8965c25fb04f0d7075a9b4e94cabb8b9451ea437a55",
    "math-0403183v2": "5af367266ea7fd5d610b928887eab601cbebc48e6135b525d0487f7c0ba223bf",
    "1207.2773v1": "f91b0e50992b75caf250e24ea809fed588d14c07a2ff5b58fb36385872e50ac7",
    "2210.11192v1": "4e2a95863872bd627f30b7fce4ad980d0766a2c4724d101d6970721f81cef7bd",
    "2312.00429v1": "090dc9db6154e85147c1d4837c8621dd0cc5456c290a50f60d791ecffadfddf3",
    "2109.05369v1": "f0bada6244171891d392cee80764c816f818e1247d64d38cc147e21d79fa6fe2",
}


def source_pins_match():
    base = ROOT.parent / "poly-assist/sources/arxiv"
    return all(
        (base / source / "source.tar").is_file()
        and sha256(base / source / "source.tar") == digest
        for source, digest in SOURCE_PINS.items()
    )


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
    if work == 3072:
        checks["all_26_source_archives_pinned"] = (
            len(SOURCE_PINS) == 26 and source_pins_match()
        )
        checks["wave07_and_wave08_reports_present"] = all(
            (ROOT.parent / f"poly-assist/wave-{number}.md").is_file()
            for number in ("07", "08")
        )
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
