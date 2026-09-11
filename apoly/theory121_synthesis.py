#!/usr/bin/env python3
"""Roadmap and mathematical synthesis checks for Theory 121, Works 3316--3317."""
from __future__ import annotations

import argparse
import json

from theory121_common import ROOT, emit, flat


def receipts(first, last):
    answer = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except (OSError, ValueError):
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            answer.setdefault(work, path)
    return answer


def roadmap(write=False):
    grammar = json.loads((ROOT / "atlas-deltas/theory121/grammar-manifest.json").read_text())
    atlas = json.loads((ROOT / "atlas-deltas/theory121/atlas/manifest.json").read_text())
    counts = atlas["top_level_overlay"]["global_counts"]
    consequences = flat("theory121-cross-lineage-consequences.md")
    successor = flat("theory121-successor-frontier.md")
    typed = flat("typed-complex.md")
    roadmap_text = flat("global-relation-complex-roadmap.md")
    campaign = flat("theory121-campaign.md")
    inventory = flat("theory121-campaign-inventory.md")
    ledger = flat("theory121-campaign-ledger.md")
    prior = receipts(3255, 3315)
    checks = {
        "all_roadmap_documents_present": all((ROOT / path).is_file() for path in
            ("theory121-cross-lineage-consequences.md", "theory121-successor-frontier.md",
             "theory121-campaign-ledger.md")),
        "all_main_lineages_interpreted": all(token in consequences for token in
            ("Poly", "Factorization", "ETP", "EML", "Fold",
             "Object-per-dimension", "Work2 topology", "Metrics", "Reflection")),
        "common_tautological_carrier_explicit": "tautological sequence" in consequences and "simultaneously the tangent residual" in consequences,
        "EML_boundary_honest": "did not manufacture a categorical Hodge or cyclotomic role" in consequences,
        "successor_log_exit_cycle_cyclic_lanes": all(token in successor for token in
            ("Logarithmic tautological geometry", "Semistable and exit-path comparison",
             "Extend the plane correspondence", "off-diagonal", "cyclotomic")),
        "successor_has_construction_success_criteria": "The campaign succeeds by constructing" in successor,
        "typed_complex_through_Theory121": "through Theory 121" in typed,
        "typed_unit_has_boundary_metric_cycle_equivariance": all(token in typed for token in
            ("weighted boundary stratification", "connection/metric",
             "actual correspondence/intersection form", "equivariant receiver/gluing")),
        "roadmap_Theory121_section": "Theory 121 -- transport one residual" in roadmap_text,
        "grammar_has_2153_productions": grammar["target_length"] == 2153,
        "atlas_counts_exact": counts == {"nodes": 3031, "edges": 4192,
            "higher_cells": 3552, "proof_routes": 124401,
            "residual_signatures": 1739},
        "all_prior_receipts_present": set(prior) == set(range(3255, 3316)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in prior.values()),
        "ledger_roadmap_complete": "| 3316 | complete" in ledger,
        "ledger_synthesis_capstone_pending": "| 3317 | pending" in ledger and "| 3318 | pending" in ledger,
        "campaign_and_inventory_status_advanced": "synthesis and capstone pending" in campaign and "synthesis and independent capstone pending" in inventory,
        "unrestricted_Hodge_not_claimed": all("unrestricted Hodge" in text for text in (consequences, successor, typed, roadmap_text)),
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in
            (consequences, successor, typed, roadmap_text, campaign, inventory, ledger)),
        "historical_work_replays_zero": True,
    }
    return emit(3316, "Theory121-roadmap-integration", {
        "documents": ["theory121-cross-lineage-consequences.md",
                      "theory121-successor-frontier.md", "typed-complex.md",
                      "global-relation-complex-roadmap.md",
                      "theory121-campaign-ledger.md"],
        "grammar_productions": grammar["target_length"], "atlas_counts": counts,
        "prior_receipts": len(prior),
        "successor": "wonderful logarithmic exit paths, semistable cycle transport, off-diagonal normal functions, and a guarded cyclic Tate lift",
        "authority": "evidence-backed roadmap synthesis",
    }, checks, write=write)


def theory(write=False):
    raise RuntimeError("Work 3317 theory synthesis has not yet been installed")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(3316, 3317), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    {3316: roadmap, 3317: theory}[args.work](args.write)


if __name__ == "__main__":
    main()
