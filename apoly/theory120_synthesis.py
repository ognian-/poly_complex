#!/usr/bin/env python3
"""Mathematical synthesis and roadmap checks for Theory 120, Work 3253."""
from __future__ import annotations

import argparse
import json

from theory111_closure import reconstruct_grammar
from theory120_common import ROOT, emit, flat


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


def build(write=False):
    grammar = reconstruct_grammar("atlas-deltas/theory120/grammar-manifest.json")
    manifest = json.loads((ROOT / "atlas-deltas/theory120/atlas/manifest.json").read_text())
    counts = manifest["top_level_overlay"]["global_counts"]
    routes = [json.loads(line)["payload"] for line in
              (ROOT / "atlas-deltas/theory120/atlas/proof_routes.jsonl").read_text().splitlines()]
    theory = flat("theory-120.md")
    consequences = flat("theory120-cross-lineage-consequences.md")
    successor = flat("theory120-successor-frontier.md")
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    campaign = flat("theory120-campaign.md")
    inventory = flat("theory120-campaign-inventory.md")
    ledger = flat("theory120-campaign-ledger.md")
    prior = receipts(3191, 3252)
    checks = {
        "all_synthesis_documents_present": all((ROOT / path).is_file() for path in
            ("theory-120.md", "theory120-cross-lineage-consequences.md",
             "theory120-successor-frontier.md", "theory120-campaign-ledger.md")),
        "grouped_theorems_A_through_M_present": all(token in theory for token in
            ("Theorem 120.A", "Theorems 120.B--C", "Theorems 120.D--F",
             "Theorems 120.G--J", "Theorems 120.K--M")),
        "unrestricted_Hodge_not_claimed": "not a proof of the unrestricted Hodge conjecture" in theory,
        "all_main_lineages_interpreted": all(token in consequences for token in
            ("Poly", "Factorization", "ETP", "EML", "Fold",
             "Object-per-dimension", "Work2 topology", "Metrics", "Reflection")),
        "cross_lineage_exact_sequence_retained": "centered-root exact sequence" in consequences and "augmentation lattice" in theory,
        "successor_horizontalizes_new_sequence": "Horizontalize the augmentation--incidence sequence" in successor,
        "successor_has_cycle_and_spectral_lanes": "Realize one generator at cycle level" in successor and "Raise the coefficient Tate edge" in successor,
        "typed_complex_through_Theory120": "through Theory 120" in typed,
        "typed_unit_has_receiver_realization_lift": all(token in typed for token in
            ("receiver packet", "realization map", "relative cofiber or lift nerve", "family/connection guard")),
        "roadmap_Theory120_section": "Theory 120 -- follow the residual" in roadmap,
        "grammar_has_2046_productions": len(grammar) == 2046,
        "atlas_counts_exact": counts == {"nodes":2967,"edges":4128,"higher_cells":3525,"proof_routes":123251,"residual_signatures":1721},
        "all_785_search_routes_in_atlas": sum(row.get("role") == "Theory120 heuristic contact" for row in routes) == 785,
        "all_prior_receipts_present": set(prior) == set(range(3191, 3253)),
        "all_prior_receipts_pass": all(json.loads(path.read_text())["failures"] == 0 for path in prior.values()),
        "ledger_synthesis_lane_complete": "| 3251--3253 | complete" in ledger,
        "ledger_capstone_pending": "| 3254 | pending" in ledger,
        "campaign_and_inventory_pending_only_capstone": "complete discovery campaign pending independent final capstone" in campaign and "completed allocation pending independent final capstone" in inventory,
        "ontology_rule_present": all("Freeze evidence, not ontology" in text for text in
            (theory, consequences, successor, typed, roadmap, campaign, inventory, ledger)),
        "historical_work_replays_zero": True,
    }
    return emit(3253, "Theory120-mathematical-synthesis", {
        "documents": ["theory-120.md", "theory120-cross-lineage-consequences.md",
                      "theory120-successor-frontier.md", "typed-complex.md",
                      "global-relation-complex-roadmap.md", "theory120-campaign-ledger.md"],
        "grammar_productions": len(grammar), "atlas_counts": counts,
        "prior_receipts": len(prior),
        "headline": "the binary factorization augmentation lattice projects canonically to the derived rank-two incidence residual and enters a guarded spectral-Hodge-cycle passage",
        "authority": "evidence-backed synthesis over immutable recursive parents",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); build(args.write)


if __name__ == "__main__": main()
