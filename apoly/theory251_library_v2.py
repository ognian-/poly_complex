#!/usr/bin/env python3
"""Append-only provenance correction to the frozen search library."""
from __future__ import annotations

from copy import deepcopy
import json

from mechanism_discovery import validate_library
from theory241_common import ROOT, file_digest, seal, write_json
from theory250_library import c


def build(write=False):
    parent = json.loads((ROOT / "theory251-techniques.json").read_text())
    rows = deepcopy(parent["contracts"])
    target = next(row for row in rows if row["id"] == "fold.nilpotent-fibre-residual.v1")
    old = target["reviewed_by"]
    target["reviewed_by"] = "Theory251 main integrator; exact weighted-fibre receiver proof"
    overlap = c(
        "equivariance.pointwise-kernel-overlap.v1", "equivariant-overlap",
        "research-recipe", "discrete-Lie/fold/Work2",
        "theory251-w33-kernel-overlap.md",
        "pointwise isotropy invisible on one apartment",
        ["t227-client-building-overlap", "t227-coordinate-buildinghomologyranks"],
        {"apartment": {"category": "carrier"},
         "kernel": {"category": "action"},
         "ambient": {"category": "carrier"}},
        [("pointwise_fixed_by", "apartment", "kernel"),
         ("acts_on", "kernel", "ambient")],
        {"kind": "construct-first-k-stable-overlap-and-test-action",
         "comparison_debt": "finite overlap action does not give full-normalizer or measurable globalization"},
        "Choose a moved adjacent apartment, compute its k-stable union's integral H1 and k-minus-identity rank.",
        guards=("oriented-incidence", "registered-involution", "k-stable-overlap"),
        preserves=("pointwise kernel", "integral occurrence incidence",
                   "ambient H1 inclusion"),
        forgets=("one-apartment triviality as a false global action test",),
        positive="W(3,3) first canonical moved overlap has H1 rank 3 and k-minus-identity rank 1.",
        hostile="One apartment sees trivial k action; quotienting the kernel to D8 erases it.",
        expansion=("choose-k-and-A", "find-first-moved-adjacent-A-prime",
                   "form-k-stable-union", "compute-integral-graph-H1",
                   "compare-with-ambient-inclusion"),
    )
    overlap["reviewed_by"] = "Theory251 main integrator; exact finite W(3,3) overlap proof"
    rows.append(overlap)
    audit = validate_library(rows, ROOT)
    result = seal({"schema": "Theory251-TechniqueContract-library-v2",
                   "parent_path": "theory251-techniques.json",
                   "parent_sha256": file_digest("theory251-techniques.json"),
                   "correction": {"contract_id": target["id"], "field": "reviewed_by",
                                  "old_value": old,
                                  "new_value": target["reviewed_by"],
                                  "reason": "the Theory250 helper supplied a stale reviewer string to a newly Theory251-reviewed contract"},
                   "addition": {"contract_id": overlap["id"],
                                "origin": "post-probe exact finite W(3,3) overlap result, not available to frozen preprobe"},
                   "audit": audit, "contracts": rows,
                   "automatic_promotions": 0})
    if write:
        write_json(ROOT / "theory251-techniques-v2.json", result)
    return result


if __name__ == "__main__":
    result = build(True)
    print(result["correction"])
