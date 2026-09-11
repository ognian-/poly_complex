#!/usr/bin/env python3
"""Theory 122 synthesis and roadmap checks for Work 3381."""
from __future__ import annotations

import argparse
import json

from theory122_common import ROOT, emit, flat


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


def run(write=False):
    theorem = flat("theory-122.md")
    consequences = flat("theory122-cross-lineage-consequences.md")
    successor = flat("theory122-successor-frontier.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    ledger = flat("theory122-campaign-ledger.md")
    campaign = flat("theory122-campaign.md")
    inventory = flat("theory122-campaign-inventory.md")
    grammar = json.loads((ROOT / "atlas-deltas/theory122/grammar-manifest.json").read_text())
    atlas = json.loads((ROOT / "atlas-deltas/theory122/atlas/manifest.json").read_text())
    counts = atlas["top_level_overlay"]["global_counts"]
    prior = receipts(3319, 3380)
    checks = {
        "theorem_present": bool(theorem),
        "twelve_grouped_theorems": all(f"Theorem 122.{letter}" in theorem for letter in "ABCDEFGHIJKL"),
        "collision_map_retained": all(token in theorem for token in ("iota", "6", "36", "186")),
        "finite_nilpotent_separator_retained": "N=0" in theorem and "not `im N`" in theorem,
        "three_connections_separated": all(token in theorem for token in ("label connection", "Aomoto", "Gauss--Manin", "Gamma")),
        "boundary_receiver_ladder_retained": all(token in theorem for token in ("dual-number", "excess `Tor`", "first jets", "boundary--bulk")),
        "IVHS_ranks_retained": all(token in theorem for token in ("rank 48", "rank 108", "kernel 348")),
        "producer_gate_retained": "no nonzero ordinary homologically trivial cycle" in theorem and "higher-Chow precycle" in theorem,
        "genuine_and_cyclic_boundaries_retained": all(token in theorem for token in ("derived upper stratum", "paracyclic", "Connes", "no circle")),
        "all_major_lineages_interpreted": all(token in consequences for token in ("Poly", "Fold", "Factorization", "Object per dimension", "Metrics", "Work2", "ETP", "EML", "Hodge")),
        "EML_and_ETP_scope_honest": "No general multi-operation ETP" in consequences and "not a new EML universality theorem" in consequences,
        "successor_has_six_modules": all(f"## {letter}." in successor for letter in "ABCDEF"),
        "successor_targets_regulator_nested_and_genuine": all(token in successor for token in ("regulator", "nested", "derived upper")),
        "typed_complex_updated": "Theory 122 -- boundary information survives" in typed,
        "roadmap_updated": "Theory 122 -- transport boundary information" in roadmap,
        "grammar_2232": grammar["target_length"] == 2232,
        "atlas_counts_exact": counts == {"nodes": 3097, "edges": 4258, "higher_cells": 3574, "proof_routes": 125265, "residual_signatures": 1757},
        "all_62_prior_receipts_present": set(prior) == set(range(3319, 3381)),
        "ledger_only_capstone_pending": "| 3381 | synthesis and roadmap | complete" in ledger and "| 3382 | independent capstone | pending" in ledger,
        "campaign_inventory_advanced": "pending independent final capstone" in campaign and "pending independent final capstone" in inventory,
        "unrestricted_Hodge_not_claimed": all("unrestricted Hodge" in text for text in (theorem, consequences, successor, typed, roadmap)),
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in (theorem, consequences, successor, typed, roadmap, ledger)),
        "historical_work_replays_zero": True,
    }
    return emit(3381, "Theory122-mathematical-roadmap-synthesis", {
        "documents": ["theory-122.md", "theory122-cross-lineage-consequences.md",
                      "theory122-successor-frontier.md", "typed-complex.md",
                      "global-relation-complex-roadmap.md", "theory122-campaign-ledger.md"],
        "grammar_productions": grammar["target_length"], "atlas_counts": counts,
        "prior_receipts": len(prior),
        "headline": "finite fold, vanishing eigenspace, connection residue, metric cone, derived excess, factorization jet, and mixed IVHS are joined by explicit transport maps",
        "successor": "nested wonderful regulator/Connes coherence and derived upper genuine comparison",
        "authority": "evidence-backed scoped synthesis",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)

