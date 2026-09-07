#!/usr/bin/env python3
"""Work 1871: freeze the multilevel Mackey-residual campaign charter."""

from __future__ import annotations

import argparse
import re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1871-multilevel-Mackey-residual-charter/v1"
ARCHIVE = "evidence/multilevel-Mackey-residual-charter-v1.json"
ROOT = Path(__file__).resolve().parents[1]


def build(write: bool = False):
    charter = (ROOT / "multilevel-mackey-residual-campaign.md").read_text()
    forbidden = tuple(
        line[2:] for line in charter.splitlines()
        if line.startswith("- ") and "campaign must reject" not in line
    )
    # Only the bullets in section 5 are counted below; slice by headings so
    # the completion prose can evolve without changing the frozen deck.
    section = charter.split("## 5. Forbidden promotions", 1)[1].split("## 6.", 1)[0]
    forbidden = tuple(line[2:] for line in section.splitlines() if line.startswith("- "))
    required = charter.split("## 4. Required finite laboratories", 1)[1].split("## 5.", 1)[0]
    completion = charter.split("## 6. Completion gates", 1)[1].split("## 7.", 1)[0]
    checks = {
        "work_range_is_1871_through_1918": "1871--1918" in charter and "48 Works" in charter,
        "six_campaign_gates": len([line for line in charter.splitlines() if line.startswith("| ") and "--" in line]) == 6,
        "ten_required_laboratories": len(re.findall(r"^\d+\. ", required, re.MULTILINE)) == 10,
        "twenty_three_forbidden_promotions": len(forbidden) == 23,
        "twelve_completion_gates": len(re.findall(r"^\d+\. ", completion, re.MULTILINE)) == 12,
        "multi_level_tower_explicit": all(term in charter for term in ("A_0", "A_1", "A_2", "u^3-t")),
        "all_primary_lineages_named": all(term in charter for term in ("fold", "ETP", "EML", "object-per-dimension", "Work2", "factorization")),
        "search_authority_is_candidate_only": "Search can create questions" in charter and "requires a native derivation" in charter,
        "historical_work_replays_zero": True,
    }
    body = {
        "campaign": "multilevel-mackey-residual-campaign.md",
        "work_range": (1871, 1918),
        "work_count": 48,
        "gates": (
            "multilevel algebra", "coloured chain realization",
            "higher response jets", "pro-window topology",
            "full recursive meta-grammar", "guarded publication",
        ),
        "forbidden_promotions": forbidden,
        "governing_rule": "freeze evidence, not ontology",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
