#!/usr/bin/env python3
"""Guarded cross-lineage mechanism application on the exact weighted pilot."""
from __future__ import annotations

from copy import deepcopy
import json

from mechanism_discovery import append_guard_certificate, digest
from mechanism_runtime import contract_adapter, run_round
from theory241_common import ROOT, file_digest, seal, write_json


SOURCE = "../poly-assist/sources/arxiv/2609.04023v1/source/cleanedup.tex"


def build(write=False):
    rows = json.loads((ROOT / "theory251-techniques.json").read_text())["contracts"]
    contract = next(row for row in rows if row["id"] == "fold.nilpotent-fibre-residual.v1")
    source_sha = file_digest(SOURCE)
    state = {"id": "t251-weighted-fold-calibration",
             "question": "What does support-only fold lose on the pinned weighted fibre?",
             "objects": {
                 "E": {"sort": "ExceptionalCartierDivisor", "category": "carrier",
                       "axes": {"coefficient": "Q", "grading": "weights-2-3"},
                       "data": {"ideal": ["s"]}},
                 "F": {"sort": "OrdinaryCentreFibre", "category": "carrier",
                       "axes": {"coefficient": "Q", "grading": "weights-2-3"},
                       "data": {"ideal": ["s^2*u", "s^3*v"]}}},
             "relations": [["same_reduced_support", "E", "F"]],
             "guards": {"graded-fibre-presentation": "certified",
                        "named-base-map": "certified"},
             "source_versions": {SOURCE: source_sha},
             "events": [], "branches": [], "budgets": {"portfolio": 8}}
    for guard in contract["required_guards"]:
        state = append_guard_certificate(
            state, guard=guard, bindings={"exceptional": "E", "fibre": "F"},
            evidence="theory251-weighted-fold.md:graded ideal comparison",
            issuer="Theory251 receiver-local integrator",
            source_versions={SOURCE: source_sha})
    adapter = contract_adapter([contract])
    result = run_round(state, [adapter], round_id="weighted-positive")
    hostile = deepcopy(state)
    hostile["id"] = "t251-ordinary-weight-hostile"
    hostile["objects"]["F"]["axes"]["grading"] = "weights-1-1"
    hostile["objects"]["F"]["data"]["ideal"] = ["s*u", "s*v"]
    negative = run_round(hostile, [adapter], round_id="ordinary-hostile")
    assert len(result["portfolio"]) == 1
    assert result["portfolio"][0]["guard_debt"] == []
    assert len(negative["portfolio"]) == 1
    assert all(x.startswith("uncertified-context:")
               for x in negative["portfolio"][0]["guard_debt"])
    receipt = seal({"schema": "Theory251-cross-lineage-weighted-calibration-v1",
                    "contract_id": contract["id"],
                    "positive": {"state_digest": digest(state),
                                 "candidate": result["portfolio"][0]},
                    "ordinary_weight_hostile": {
                        "state_digest": digest(hostile),
                        "candidate": negative["portfolio"][0],
                        "exact_math": "I_11=(su,sv) equals (s) on U; no nilpotent fibre discrepancy"},
                    "authority": "known exact instance, not held-out discovery",
                    "automatic_promotions": 0})
    if write:
        write_json(ROOT / "theory251-weighted-calibration.json", receipt)
    return receipt


if __name__ == "__main__":
    result = build(True)
    print({"positive_guard_debt": result["positive"]["candidate"]["guard_debt"],
           "hostile_guard_debt": result["ordinary_weight_hostile"]["candidate"]["guard_debt"]})
