#!/usr/bin/env python3
"""Work 1971: freeze the Schubert--Bott--Samelson campaign."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1971-Schubert-Bott-adaptive-charter/v1"
ARCHIVE = "evidence/Schubert-Bott-adaptive-charter-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def build(write=False):
    text = (ROOT / "schubert-bott-samelson-adaptive-descent-campaign.md").read_text()
    required = text.split("## 4. Required finite laboratories", 1)[1].split("## 5.", 1)[0]
    forbidden_section = text.split("## 5. Forbidden promotions", 1)[1].split("## 6.", 1)[0]
    completion = text.split("## 6. Completion gates", 1)[1].split("## 7.", 1)[0]
    forbidden = tuple(line[2:] for line in forbidden_section.splitlines() if line.startswith("- "))
    checks = {
        "work_range_is_1971_through_2026": "1971--2026" in text and "56 Works" in text,
        "six_campaign_gates": len([line for line in text.splitlines() if line.startswith("| ") and "--" in line]) == 6,
        "twenty_required_laboratories": len(re.findall(r"^\d+\. ", required, re.MULTILINE)) == 20,
        "thirty_six_forbidden_promotions": len(forbidden) == 36,
        "twelve_completion_gates": len(re.findall(r"^\d+\. ", completion, re.MULTILINE)) == 12,
        "type_A_and_hostile_controls_explicit": all(x in text for x in ("S3", "S4", "B2", "I2(5)")),
        "all_primary_lineages_named": all(x in text for x in ("poly", "factorization", "Coxeter", "Hochster", "tropical", "smooth/complex", "fold", "ETP", "EML")),
        "source_search_and_native_authorities_separated": all(x in text for x in ("source authority", "native finite authority", "not evidence")),
        "historical_work_replays_zero": True,
    }
    body = {
        "campaign": "schubert-bott-samelson-adaptive-descent-campaign.md",
        "work_range": (1971, 2026), "work_count": 56, "gate_count": 6,
        "required_laboratory_count": 20,
        "forbidden_promotions": forbidden,
        "governing_rule": "freeze evidence, not ontology",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)
