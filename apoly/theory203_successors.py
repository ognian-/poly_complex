#!/usr/bin/env python3
"""Structure and validate the independently researched Theory203 frontier.

The result is a comprehensive curated thematic catalog.  It deliberately does
not claim a mechanically proved residual-by-residual exhaustion of the whole
repository.
"""
from __future__ import annotations

import argparse
import json
import re

from theory203_common import ROOT, finalize_panel, seal, write_json


SOURCE = ROOT / "theory203-agent-frontier-cartography.md"
OUTPUT = ROOT / "theory203-successor-catalog.json"
PANEL = ROOT / "theory203-successor-cartography-panel.json"


def compact(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def parse_catalog() -> list[dict]:
    text = SOURCE.read_text()
    pattern = re.compile(
        r"(?ms)^####\s+(\d+)\.\s+(.+?)\n\n(.*?)(?=^####\s+\d+\.|^###\s+P\d|^##\s+Suggested|\Z)"
    )
    rows = []
    for match in pattern.finditer(text):
        number = int(match.group(1))
        prefix = text[:match.start()]
        priorities = re.findall(r"(?m)^###\s+(P\d)\.", prefix)
        priority = priorities[-1] if priorities else "unranked"
        body = match.group(3)
        fields = {}
        bullets = re.finditer(
            r"(?ms)^- \*\*(.+?):\*\*\s*(.*?)(?=^- \*\*|\Z)", body
        )
        for bullet in bullets:
            key = bullet.group(1).lower().replace("/", "_").replace(" ", "_")
            fields[key] = compact(bullet.group(2))
        row = {
            "id": f"T203-SUCCESSOR-{number:02d}",
            "ordinal": number,
            "priority": priority,
            "title": compact(match.group(2)),
            "repository_anchors": fields.get("repository_anchors", ""),
            "new_formal_premise": fields.get("new_formal_premise", ""),
            "missing_adapter_theorem": fields.get("missing_adapter_theorem", ""),
            "hostile_guard": fields.get("hostile_guard", ""),
            "benchmark_impact": fields.get("benchmark_impact", ""),
            "lean_tractability": fields.get("lean_tractability", ""),
            "campaign_grouping": fields.get("campaign_grouping", ""),
            "authority": "researched proposal; no automatic promotion",
        }
        rows.append(row)
    return rows


def build(write: bool = False):
    rows = parse_catalog()
    coverage = {
        "theory202_successor_residuals": list(range(4, 7)) + [17, 18, 21],
        "astra_A_to_D": [14],
        "astra_E": [13],
        "astra_F": [16, 23],
        "astra_G": [15],
        "roadmap_descent_fold_residual": [7, 8, 11, 17, 20],
        "roadmap_jacobian_ramification_factorization": [12, 23],
        "roadmap_coherence_integration_dynamics": [2, 9, 14, 15, 18],
    }
    catalog = seal({
        "schema": "Theory203-successor-theme-catalog-v2",
        "scope": "curated repository-bounded themes from Theory168--203, Theory202 residuals, Astra A--G, and roadmap transversals",
        "completeness_claim": "comprehensive thematic cartography, not mechanically proved corpus exhaustion",
        "themes": rows,
        "theme_count": len(rows),
        "priority_counts": {
            key: sum(row["priority"] == key for row in rows) for key in ("P0", "P1", "P2")
        },
        "coverage": coverage,
        "recommended_next_bundle": [1, 3, 4, 5, 2],
        "recommended_order": "finite clients and authority round trip; then guarded K7 facet-to-tube lift",
        "automatic_promotions": 0,
    })
    required = (
        "repository_anchors", "new_formal_premise", "missing_adapter_theorem",
        "hostile_guard", "benchmark_impact", "lean_tractability", "campaign_grouping",
    )
    checks = {
        "twenty_three_themes": len(rows) == 23,
        "ordinals_contiguous": [row["ordinal"] for row in rows] == list(range(1, 24)),
        "unique_ids": len({row["id"] for row in rows}) == 23,
        "all_fields_present": all(all(row[field] for field in required) for row in rows),
        "three_priorities": {row["priority"] for row in rows} == {"P0", "P1", "P2"},
        "declared_crosswalk_nonempty": all(values for values in coverage.values()),
        "zero_automatic_promotion": catalog["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory203-successor-cartography-panel-v1",
        "catalog_digest": catalog["digest"],
        "source": SOURCE.name,
        "source_scope": catalog["scope"],
    }, checks)
    if write:
        write_json(OUTPUT, catalog)
        write_json(PANEL, panel)
    return panel


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    panel = build(args.write)
    print(json.dumps({"failures": panel["failures"], "checks": panel["checks"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
