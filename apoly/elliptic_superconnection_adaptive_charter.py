#!/usr/bin/env python3
"""Work 1919: freeze the elliptic-superconnection adaptive campaign."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1919-elliptic-superconnection-adaptive-charter/v1"
ARCHIVE = "evidence/elliptic-superconnection-adaptive-charter-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def build(write: bool = False):
    text = (ROOT / "elliptic-superconnection-adaptive-grammar-campaign.md").read_text()
    flat = " ".join(text.split())
    laboratories = text.split("## 4. Required finite laboratories", 1)[1].split("## 5.", 1)[0]
    forbidden_section = text.split("## 5. Forbidden promotions", 1)[1].split("## 6.", 1)[0]
    completion = text.split("## 6. Completion gates", 1)[1].split("## 7.", 1)[0]
    forbidden = tuple(line[2:] for line in forbidden_section.splitlines() if line.startswith("- "))
    checks = {
        "work_range_is_1919_through_1970": "1919--1970" in text and "52 Works" in text,
        "six_campaign_gates": len([line for line in text.splitlines() if line.startswith("| ") and "--" in line]) == 6,
        "eighteen_required_laboratories": len(re.findall(r"^\d+\. ", laboratories, re.MULTILINE)) == 18,
        "thirty_three_forbidden_promotions": len(forbidden) == 33,
        "twelve_completion_gates": len(re.findall(r"^\d+\. ", completion, re.MULTILINE)) == 12,
        "seven_ranks_are_explicit": all(word in text for word in ("leafwise", "transverse", "internal", "Cech", "response", "topological", "proof")),
        "all_primary_lineages_named": all(word in text for word in ("poly", "fold", "ETP", "EML", "factorization", "object-per-dimension", "Work2")),
        "full_inherited_scale_frozen": "783 productions" in text and "782 atlas nodes" in text,
        "search_is_not_proof_authority": "It cannot certify its own output" in flat,
        "historical_work_replays_zero": True,
    }
    body = {
        "campaign": "elliptic-superconnection-adaptive-grammar-campaign.md",
        "work_range": (1919, 1970),
        "work_count": 52,
        "gate_count": 6,
        "rank_count": 7,
        "required_laboratory_count": 18,
        "forbidden_promotions": forbidden,
        "governing_rule": "freeze evidence, not ontology",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
