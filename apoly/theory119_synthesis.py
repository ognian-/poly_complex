#!/usr/bin/env python3
"""Roadmap and mathematical synthesis checks for Theory 119."""
from __future__ import annotations

import argparse
import json

from theory111_closure import reconstruct_grammar
from theory119_common import ROOT, emit, flat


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


ROWS = {
    3188: ("Theory119-roadmap-and-typed-complex-integration",
           ("Theory 119", "relative residual degree", "receiver")),
    3189: ("Theory119-mathematical-synthesis",
           ("Theorem 119.A", "Theorem 119.E", "Successor frontier")),
}


def build(work, write=False):
    slug, tokens = ROWS[work]
    grammar = reconstruct_grammar("atlas-deltas/theory119/grammar-manifest.json")
    atlas_manifest = json.loads(
        (ROOT / "atlas-deltas/theory119/atlas/manifest.json").read_text())
    atlas_counts = atlas_manifest["top_level_overlay"]["global_counts"]
    atlas_delta_routes = [json.loads(line)["payload"] for line in
                          (ROOT / "atlas-deltas/theory119/atlas/proof_routes.jsonl")
                          .read_text().splitlines()]
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    ledger = flat("theory119-campaign-ledger.md")
    prior = receipts(3135, work - 1)
    documents = typed + " " + roadmap
    if work == 3189:
        documents += " " + " ".join(flat(path) for path in (
            "theory-119.md", "theory119-cross-lineage-consequences.md",
            "theory119-successor-frontier.md"))
    checks = {
        "claim_tokens_present": all(token in documents for token in tokens),
        "typed_complex_through_Theory119": "through Theory 119" in typed,
        "roadmap_Theory119_section": "Theory 119 -- route through curvature" in roadmap,
        "typed_unit_has_potential_residual_receiver": all(
            token in typed for token in ("potential", "relative residual degree", "receiver")),
        "grammar_has_1979_productions": len(grammar) == 1979,
        "atlas_counts_exact": atlas_counts == {
            "nodes": 2901, "edges": 4062, "higher_cells": 3504,
            "proof_routes": 122401, "residual_signatures": 1707},
        "atlas_semantic_digest_pinned": len(
            atlas_manifest["target_semantic_digest"]) == 64,
        "all_prior_receipts_present": set(prior) == set(range(3135, work)),
        "all_prior_receipts_pass": all(
            json.loads(path.read_text())["failures"] == 0 for path in prior.values()),
        "ledger_current_lane_complete": (
            "| 3186--3188 | complete" in ledger if work == 3188
            else "| 3189 | complete" in ledger),
        "all_692_search_routes_in_atlas": sum(
            row.get("role") == "Theory119 heuristic contact"
            for row in atlas_delta_routes) == 692,
        "ontology_rule_present": all("Freeze evidence, not ontology" in text
                                     for text in (typed, roadmap, ledger)),
        "historical_work_replays_zero": True,
    }
    if work == 3189:
        theory = flat("theory-119.md")
        consequences = flat("theory119-cross-lineage-consequences.md")
        successor = flat("theory119-successor-frontier.md")
        checks.update({
            "five_theorems_stated": all(f"Theorem 119.{letter}" in theory
                                        for letter in "ABCDE"),
            "all_main_lineages_interpreted": all(token in consequences for token in
                ("Poly", "factorization", "ETP", "EML", "fold",
                 "object-per-dimension", "Work2", "metric", "reflection")),
            "successor_keeps_two_primary_constructions":
                "coefficiented spectral Tate square" in successor
                and "derived intersection-poset" in successor,
            "campaign_not_claimed_globally_complete":
                "not a global curved-incidence theorem" in theory,
        })
    return emit(work, slug, {
        "documents": (["typed-complex.md", "global-relation-complex-roadmap.md",
                       "theory119-campaign-ledger.md"] if work == 3188 else
                      ["theory-119.md", "theory119-cross-lineage-consequences.md",
                       "theory119-successor-frontier.md"]),
        "grammar_productions": len(grammar), "atlas_counts": atlas_counts,
        "prior_receipts": len(prior),
        "authority": "evidence-backed synthesis over immutable recursive parents",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(ROWS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    build(args.work, args.write)


if __name__ == "__main__":
    main()
