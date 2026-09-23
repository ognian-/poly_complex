#!/usr/bin/env python3
"""Append one receiver-reviewed weighted-fold mechanism to Theory250's library."""
from __future__ import annotations

import argparse

from mechanism_discovery import validate_library
from theory241_common import ROOT, file_digest, seal, write_json
from theory250_library import c, library as parent_library


def library():
    rows = parent_library()
    rows.append(c(
        "fold.nilpotent-fibre-residual.v1", "fold-residual", "research-recipe",
        "toric/Work2/fold", "theory251-weighted-fold.md",
        "A faithful typed residual for this example", [],
        {"exceptional": {"category": "carrier"},
         "fibre": {"category": "carrier"}},
        [("same_reduced_support", "exceptional", "fibre")],
        {"kind": "retain-fibre-ideal-and-nilpotent-comparison",
         "comparison_debt": "reduced exceptional support does not certify a native Cartesian fibre"},
        "On a named weighted chart, compare fibre and exceptional ideals; find a nilpotent witness.",
        guards=("graded-fibre-presentation", "named-base-map"),
        preserves=("source grading", "ordinary fibre ideal", "exceptional ideal",
                   "nilpotent comparison"),
        forgets=("support-only false Cartesian conclusion",),
        positive="The (2,3) weighted chart has K^2 nonzero and K^3 zero.",
        hostile="Ordinary (1,1) weights have F=E; reduced support alone cannot distinguish.",
        expansion=("compare-I-and-J", "localize-on-graded-charts",
                   "test-kernel-nilpotence", "retain-native-comparison-debt"),
    ))
    return rows


def build(write=False):
    rows = library()
    audit = validate_library(rows, ROOT)
    result = seal({
        "schema": "Theory251-TechniqueContract-library-v1",
        "parent_path": "theory250-techniques.json",
        "parent_sha256": file_digest("theory250-techniques.json"),
        "baseline_atlas": "30c5546304d2c9e25783b193da22031b3ecf4f59d4625bb97cf9d91609db98f1",
        "source_review": "one exact receiver-local weighted-fold proof added; all other contracts preserved",
        "audit": audit, "contracts": rows, "automatic_promotions": 0,
    })
    if write:
        write_json(ROOT / "theory251-techniques.json", result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(build(args.write)["audit"])
