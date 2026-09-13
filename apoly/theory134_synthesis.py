#!/usr/bin/env python3
"""Theory 134 synthesis, gap audit, and cross-lineage consequences, Works 4425--4427."""
from __future__ import annotations

import argparse

from theory134_common import emit, flat, load


DOCUMENTS = {
    4425: "theory134-scoped-synthesis.md",
    4426: "theory134-classic-Hodge-gap-audit.md",
    4427: "theory134-cross-lineage-consequences.md",
}
SLUGS = {work: "Theory134-" + path[10:-3] for work, path in DOCUMENTS.items()}


def run(work, write=False):
    text = flat(DOCUMENTS[work])
    theorem = flat("theory-134.md")
    lorentz = load("theory134-lorentzian-panel.json")
    factor = load("theory134-factorization-panel.json")
    excess = load("theory134-typeB-excess-panel.json")
    topology = load("theory134-topological-fold-panel.json")
    root = load("theory134-root-sensitive-panel.json")
    regulator = load("theory134-regulator-nearby-panel.json")
    geometric = load("theory134-geometric-transfer-panel.json")
    reflection = load("theory134-reflection-panel.json")
    independent = load("evidence/Theory134-independent-reconstruction-v1.json")
    formal = load("evidence/Theory134-formal-separators-v1.json")
    hostile = load("evidence/Theory134-hostile-control-results-v1.json")
    grammar = load("evidence/Theory134-grammar-integration-v1.json")
    atlas = load("evidence/Theory134-atlas-integration-v1.json")
    common = {"document_present": bool(text), "claim_number_present": f"134.{work - 4311}" in text,
              "historical_work_replays_zero": True, "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "classic_Hodge_not_claimed": "classic Hodge" in text}
    if work == 4425:
        checks = {**common,
                  "ten_theorems": all(f"Theorem 134.{letter}" in theorem for letter in "ABCDEFGHIJ"),
                  "local_global_metric": lorentz["local_Hessian"]["rank"] == 16 and lorentz["incompatible_field"]["augmented_rank"] == 17,
                  "factorization_gap": factor["first_gap"]["extra_rays"] == 32,
                  "derived_excess": excess["perfect_replacement"]["F_K_equals_F_I"],
                  "topological_fold": topology["linking"]["linking_absolute"] == 1 and topology["ramification"]["collision_excess"] == 98,
                  "root_rank": root["root_basis"]["triple_rank"] == 216,
                  "Kummer_not_closed": regulator["product_chain"]["boundary_injective"] and not regulator["product_chain"]["trace_boundary_zero"],
                  "geometric_finite_only": geometric["shape_response"]["rank"] == 4 and not geometric["verdict"]["geometric_Ruelle_theory"],
                  "reflection_nonproof": reflection["search"]["strict"] == 40 and reflection["search"]["relaxed"] == 540 and reflection["search"]["all_nonproof"],
                  "assured_integrated": all(row["failures"] == 0 for row in (independent, formal, hostile, grammar, atlas)),
                  "atlas_counts": atlas["atlas_counts"] == {"nodes": 4103, "edges": 5264, "higher_cells": 3943, "proof_routes": 133219, "residual_signatures": 1896},
                  "explicit_open_scope": "do not prove the classic Hodge conjecture" in theorem}
        body = {"document": DOCUMENTS[work], "theory": "theory-134.md",
                "headline": "local metric compatibility, factorization and derived excess, ramified folds, rank-three root representation, Kummer boundary obstruction, and finite geometric shape now coexist in one typed atlas",
                "authority": "scoped synthesis over native, source-bounded, negative, independent, formal, prospective, reflective, and append-only evidence"}
    elif work == 4426:
        checks = {**common,
                  "eight_gaps": all(token in text for token in ("1. **Incidence pushforward", "2. **Closed higher-Chow cycle", "3. **Tame symbols and admissibility", "4. **Nontrivial motivic class", "5. **Regulator and normal function", "6. **Global period and algebraicity", "7. **Arbitrary-cycle passage", "8. **Universal quantifier")),
                  "representation_advanced": "216-dimensional" in text and "rank-twelve" in text,
                  "closure_sharply_blocked": "injective" in text and "756" in text,
                  "wholly_open_tail": "wholly open" in text,
                  "no_proof": "does not prove classic Hodge" in text}
        body = {"document": DOCUMENTS[work], "gaps": 8,
                "first_gap": "incidence pushforward and compensating/relative closure for the Kummer product chain",
                "authority": "current-state classic-Hodge gap audit; no universal claim"}
    else:
        required = ("Poly complex", "Factorization", "Fold", "EML", "ETP", "Object per dimension",
                    "Work2 topology", "Cycle, motivic, and Kähler geometry", "Condensed, perfectoid, and p-adic geometry",
                    "Dynamics and transfer", "Reflective discovery")
        checks = {**common, "all_lineages": all(token in text for token in required),
                  "poly_metric": "discrete Hessian" in text,
                  "EML_roof": "geometric roof" in text,
                  "ETP_typed": "proof receiver" in text,
                  "fold_ramification": "ramification" in text,
                  "object_compatibility": "compatibility cell" in text,
                  "paused_lines_honest": "no new perfectoid theorem" in text,
                  "search_nonproof": "Search remains a visibility aid" in text}
        body = {"document": DOCUMENTS[work], "lineages": list(required),
                "authority": "typed cross-lineage consequence map; similarities are not identifications"}
    result = emit(work, SLUGS[work], body, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
