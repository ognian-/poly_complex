#!/usr/bin/env python3
"""Check actual git-tree visibility for two hindsight-only challenge cases."""
from __future__ import annotations

from mechanism_evaluation import historical_source_visible
from theory241_common import ROOT, seal, write_json


CASES = [
    {"id": "HIST-PRE-T247-QUOTIENT", "cutoff": "839b274c",
     "checks": [("theory247-explicit-correspondence.md", "quotient"),
                ("theory246-corpus.md", None),
                ("theory250-techniques.json", None)]},
    {"id": "HIST-PRE-T244-CONE", "cutoff": "37331696",
     "checks": [("theory244-cone-correspondence.md", "correspondence"),
                ("theory243-mixed-candidate.md", None),
                ("theory250-techniques.json", None)]},
]


def build():
    rows = []
    for case in CASES:
        checks = [historical_source_visible(ROOT, case["cutoff"], path,
                                            expected_anchor=anchor)
                  for path, anchor in case["checks"]]
        rows.append({"id": case["id"], "cutoff": case["cutoff"],
                     "checks": checks,
                     "interpretation": "current agent/code not blind; debugging only"})
    return seal({"schema": "Theory251-historical-leakage-check-v1",
                 "cases": rows, "first_origin_claim": False,
                 "automatic_promotions": 0})


if __name__ == "__main__":
    result = build()
    write_json(ROOT / "theory251-historical-leakage.json", result)
    print([(row["id"], [(x["path"], x["visible"]) for x in row["checks"]])
           for row in result["cases"]])
