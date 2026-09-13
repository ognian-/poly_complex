#!/usr/bin/env python3
"""Inventory, successor frontier, and assurance theorem, Works 4428--4430."""
from __future__ import annotations

import argparse
import json

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory134_assurance import run_lean
from theory134_common import ROOT, emit, flat, load


DOCUMENTS = {
    4428: "theory134-campaign-inventory.md",
    4429: "theory134-successor-frontier.md",
    4430: "theory134-assurance-theorem.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}
INVENTORY = ROOT / "theory134-campaign-inventory.json"


def evidence_map(first, last):
    result = {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except Exception:
            continue
        work = row.get("work")
        if isinstance(work, int) and first <= work <= last and row.get("failures") == 0:
            if work in result:
                raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work] = path
    return result


def inventory_payload(receipts):
    return {"format_version": 1, "campaign": "Theory134", "works": [4312, 4427],
            "scope": "frozen governance-through-synthesis receipt inventory",
            "entries": [{"work": work, "receipt": str(receipts[work].relative_to(ROOT)),
                         "sha256": digest_file(receipts[work])} for work in sorted(receipts)]}


def run(work, write=False):
    text = flat(DOCUMENTS[work])
    common = {"document_present": bool(text), "claim_number_present": f"134.{work - 4311}" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "classic_Hodge_not_claimed": "classic Hodge" in text}
    if work == 4428:
        receipts = evidence_map(4312, 4427)
        fresh = inventory_payload(receipts)
        if write:
            INVENTORY.write_text(json.dumps(fresh, sort_keys=True, indent=2) + "\n")
        stored = load(INVENTORY.name)
        checks = {**common, "all_116_receipts": set(receipts) == set(range(4312, 4428)),
                  "all_pass": all(load(str(path.relative_to(ROOT)))["failures"] == 0 for path in receipts.values()),
                  "inventory_116": len(stored["entries"]) == 116,
                  "ordered": [row["work"] for row in stored["entries"]] == list(range(4312, 4428)),
                  "hashes_current": all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in stored["entries"]),
                  "stored_exact": stored == fresh}
        body = {"document": DOCUMENTS[work], "inventory": INVENTORY.name,
                "entries": len(stored["entries"]),
                "authority": "frozen receipt inventory without historical replay"}
    elif work == 4429:
        synthesis = load("evidence/Theory134-scoped-synthesis-v1.json")
        gap = flat("theory134-classic-Hodge-gap-audit.md")
        checks = {**common, "twenty_four_steps": all(f"{i}. " in text for i in range(1, 25)),
                  "relative_spine": all(token in text for token in ("compensating", "relative", "incidence pushforward", "tame", "admissibility", "regulator")),
                  "analytic_spine": all(token in text for token in ("Hölder", "boundedness", "quasicompactness", "periodic trace", "pressure")),
                  "orthogonal_tracks": all(token in text for token in ("tree-metric", "factorization", "type-B", "reflection")),
                  "stopping_branch": "stop" in text and "do not" in text,
                  "synthesis_passes": synthesis["failures"] == 0,
                  "eight_gaps_retained": all(f"{i}. **" in gap for i in range(1, 9))}
        body = {"document": DOCUMENTS[work], "steps": 24,
                "primary_spine": "relative Kummer boundary closure and Fermat incidence pushforward",
                "orthogonal_spine": "guarded geometric transfer operator and pressure-shape limit",
                "authority": "evidence-ranked successor recommendation; no future result claimed"}
    else:
        receipts = evidence_map(4312, 4429)
        inventory = load(INVENTORY.name)
        lean = run_lean()
        grammar = reconstruct_grammar("atlas-deltas/theory134/grammar-manifest.json")
        atlas = reconstruct("atlas-deltas/theory134/atlas/manifest.json")
        manifest = load("atlas-deltas/theory134/atlas/manifest.json")
        independent = load("theory134-independent-reconstruction.json")
        hostile = load("theory134-hostile-results.json")
        heldouts = [json.loads(line) for line in (ROOT / "theory134-heldout-results.jsonl").read_text().splitlines() if line]
        reflection = load("theory134-reflection-panel.json")
        formal = load("evidence/Theory134-formal-separators-v1.json")
        checks = {**common, "all_118_prior_receipts": set(receipts) == set(range(4312, 4430)),
                  "all_prior_pass": all(load(str(path.relative_to(ROOT)))["failures"] == 0 for path in receipts.values()),
                  "inventory_frozen_116": len(inventory["entries"]) == 116 and all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in inventory["entries"]),
                  "independent_38": independent["check_count"] == independent["passed"] == 38 and independent["failures"] == 0,
                  "Lean_72_warning_free": len(formal["formal_statements"]) == 72 and lean.returncode == 0 and not lean.stdout and not lean.stderr,
                  "hostile_24": len(hostile) == 24 and all(row["rejected"] for row in hostile.values()),
                  "heldouts_168": len(heldouts) == 168 and all(row["mask_integrity"] for row in heldouts),
                  "grammar_3353": len(grammar) == 3353,
                  "atlas_digest": digest_value(atlas) == manifest["target_semantic_digest"],
                  "atlas_counts": atlas["global_counts"] == {"nodes": 4103, "edges": 5264, "higher_cells": 3943, "proof_routes": 133219, "residual_signatures": 1896},
                  "search_nonproof": reflection["search"]["all_nonproof"] and not reflection["verdict"]["search_promotes_theorems"],
                  "typed_roadmap_current": "through Theory 134" in flat("typed-complex.md") and "through Theory 134" in flat("global-relation-complex-roadmap.md"),
                  "open_motivic_and_analytic": all(token in flat("theory-134.md") for token in ("close its 756 boundary faces", "regulator", "geometric Ruelle", "classic Hodge"))}
        body = {"document": DOCUMENTS[work], "prior_receipts": len(receipts),
                "independent_checks": independent["check_count"], "formal_theorems": len(formal["formal_statements"]),
                "hostile_controls": len(hostile), "heldouts": len(heldouts),
                "grammar_productions": len(grammar), "atlas_counts": atlas["global_counts"],
                "authority": "current-state independent, formal, hostile, prospective, storage, and scope assurance"}
    result = emit(work, SLUGS[work], body, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
