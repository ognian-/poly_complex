#!/usr/bin/env python3
"""Campaign inventory, assurance, and successor frontier, Works 4549--4550."""
from __future__ import annotations

import argparse
import json

from atlas_delta_adapter import digest_file, digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory135_common import ROOT, emit, flat, load, phase_common, scaffold


ENTRIES = {
    4549: ("theory135-campaign-inventory.md", "Frozen campaign inventory", r"""
The inventory freezes the 117 passing receipts for Works 4432--4548 by Work
number, path, and SHA-256 digest.  It records only completed current-campaign
evidence; it does not replay prior Works, absorb Work 4549 itself, or treat file
presence as mathematical proof.  The digest ledger gives the final capstone a
stable dependency boundary while future ontologies remain open.
"""),
    4550: ("theory135-successor-frontier.md", "Campaign assurance and successor frontier", r"""
Theory 135 passes its independent, formal, hostile, prospective, grammar, atlas,
and synthesis gates.  The high-value successor is a 24-step **higher-incidence
and canonical-residual campaign**:

1. Reconstruct an explicit cubical representative of the localization lift.
2. Check every Bloch face and degeneracy condition on that representative.
3. Compare formal doubled closure with a modulus-pair or relative-cycle model.
4. Decide whether the seam can be made algebraic without killing its trace.
5. Replace the finite plane packet by a positive-dimensional Hilbert--Chow chart.
6. Build a universal incidence correspondence over that chart.
7. Lift the root-boundary graph to a chain-level higher correspondence.
8. Push the explicit source higher cycle through it.
9. Compute target tame symbols and face-properness.
10. Test target nontriviality before invoking any regulator.
11. Construct the selected Deligne regulator and infinitesimal invariant.
12. Compare it with the existing nearby/period response and normal-function chart.
13. Search systematically for local tree fields with nonzero \([22]\) class.
14. Decompose their orbits and compare them with both factorization-ray orbits.
15. Seek an associahedral, quartet-split, or toric meaning for \([22]\).
16. Find a geometric principle selecting a seed in the regular orbit carrier.
17. Generalize the equivariant filler beyond \((n,k)=(3,4)\).
18. Build a higher-rank or vector-valued graph-directed transfer receiver.
19. Derive its fixed-point jet tower with multiplicities and bundle weights.
20. Compare its pressure form with metric residual and superconnection charts.
21. Replace Reynolds averaging when group order is not invertible.
22. Test that derived averaging on the condensed/profinite and \(p\)-adic lanes.
23. Run strict and relaxed reflection across the new incidence, \([22]\), and
    derived-average signatures, retaining all negative paths.
24. Finish with independent reconstruction, formal separators, hostile controls,
    and append-only atlas integration.

Success is evidence at any of these stopping gates: an explicit admissible source
cycle, a genuine higher incidence map, a witnessed \([22]\) obstruction, a
canonical factorization seed, or a derived averaging replacement.  Failure at a
gate is retained as geometry.  The arbitrary-cycle and universal classic-Hodge
tail remains outside the campaign's asserted scope.
"""),
}
DOCUMENTS = {work: row[0] for work, row in ENTRIES.items()}
SLUGS = {work: "Theory135-" + path[10:-3] for work, path in DOCUMENTS.items()}
INVENTORY = ROOT / "theory135-campaign-inventory.json"


def evidence_map(works):
    wanted, result = set(works), {}
    for path in sorted((ROOT / "evidence").glob("*.json")):
        try:
            row = json.loads(path.read_text())
        except Exception:
            continue
        work = row.get("work")
        if work in wanted and row.get("failures") == 0:
            if work in result:
                raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work] = path
    return result


def build_inventory():
    receipts = evidence_map(range(4432, 4549))
    return {"theory": 135, "works": [4432, 4548], "count": len(receipts),
            "entries": [{"work": work, "receipt": str(receipts[work].relative_to(ROOT)),
                         "sha256": digest_file(receipts[work])} for work in range(4432, 4549)],
            "historical_work_replays": 0, "ontology_frozen": False}


def run(work: int, write: bool = False):
    if work == 4549:
        inventory = build_inventory()
        if write:
            INVENTORY.write_text(json.dumps(inventory, sort_keys=True, indent=2) + "\n")
        extras = {"one_hundred_seventeen": inventory["count"] == 117,
                  "sequence": [row["work"] for row in inventory["entries"]] == list(range(4432, 4549)),
                  "all_digests": all(len(row["sha256"]) == 64 for row in inventory["entries"]),
                  "all_match": all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in inventory["entries"]),
                  "no_replay": inventory["historical_work_replays"] == 0,
                  "ontology_open": not inventory["ontology_frozen"]}
        body = {"document": DOCUMENTS[work], "inventory": INVENTORY.name,
                "entries": inventory["count"], "authority": "frozen digest ledger of passing current-campaign receipts"}
    else:
        inventory = load(INVENTORY.name)
        grammar = reconstruct_grammar("atlas-deltas/theory135/grammar-manifest.json")
        atlas = reconstruct("atlas-deltas/theory135/atlas/manifest.json")
        text = flat(DOCUMENTS[work])
        major = [load(f"evidence/{name}") for name in (
            "Theory135-governance-theorem-v1.json", "Theory135-relative-Kummer-theorem-v1.json",
            "Theory135-relative-Fano-comparison-v1.json", "Theory135-motivic-incidence-frontier-v1.json",
            "Theory135-geometric-transfer-operator-theorem-v1.json", "Theory135-Fredholm-jet-tower-theorem-v1.json",
            "Theory135-geometric-pressure-theorem-v1.json", "Theory135-integrability-factorization-theorem-v1.json",
            "Theory135-reflection-theorem-v1.json", "Theory135-independent-reconstruction-v1.json",
            "Theory135-formal-core-v1.json", "Theory135-hostile-control-results-v1.json",
            "Theory135-full-prospective-results-v1.json", "Theory135-grammar-integration-v1.json",
            "Theory135-atlas-integration-v1.json", "Theory135-scoped-synthesis-v1.json",
            "Theory135-classic-Hodge-gap-audit-v1.json", "Theory135-cross-lineage-consequences-v1.json",
            "Theory135-campaign-inventory-v1.json")]
        extras = {"twenty_four_steps": all(f"{i}. " in text for i in range(1, 25)),
                  "five_success_modes": all(token in text for token in ("explicit admissible source", "higher incidence map", "\\([22]\\) obstruction", "canonical factorization seed", "derived averaging replacement")),
                  "all_major_pass": all(row["failures"] == 0 for row in major),
                  "inventory117": inventory["count"] == 117,
                  "inventory_intact": all(digest_file(ROOT / row["receipt"]) == row["sha256"] for row in inventory["entries"]),
                  "grammar3467": len(grammar) == 3467 and digest_value(grammar) == load("atlas-deltas/theory135/grammar-manifest.json")["target_digest"],
                  "atlas_counts": atlas["global_counts"] == {"nodes": 4217, "edges": 5378, "higher_cells": 3983, "proof_routes": 134234, "residual_signatures": 1910},
                  "campaign_complete": "Status: complete discovery campaign pending independent capstone" in flat("theory135-campaign.md"),
                  "Hodge_open": "universal classic-Hodge" in text}
        body = {"document": DOCUMENTS[work], "steps": 24,
                "assurance": "all phase theorems, current-state checks, formal separators, controls, prospective masks, and append-only integrations pass",
                "authority": "campaign assurance plus discovery-driven successor plan"}
    result = emit(work, SLUGS[work], body,
                  {**phase_common(work, DOCUMENTS[work]), **extras}, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS))
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--scaffold", action="store_true")
    args = parser.parse_args()
    if args.scaffold:
        scaffold(ENTRIES, SLUGS)
    elif args.work is not None:
        run(args.work, args.write)
    else:
        parser.error("choose --scaffold or --work")
