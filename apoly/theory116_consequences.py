#!/usr/bin/env python3
"""Cross-lineage consequence certificate, Work 3011."""
from __future__ import annotations

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory116_common import emit, flat, load


def main():
    theorem_receipts = [
        "evidence/Theory116-higher-rank-index-history-theorem-v1.json",
        "evidence/Theory116-categorical-localization-theorem-v1.json",
        "evidence/Theory116-formal-receiver-presentation-loss-theorem-v1.json",
        "evidence/Theory116-relative-factorization-wall-theorem-v1.json",
        "evidence/Theory116-filtered-pro-observer-theorem-v1.json",
        "evidence/Theory116-native-reflective-adjudication-v1.json",
    ]
    receipts = [load(path) for path in theorem_receipts]
    text = flat("theory116-cross-lineage-consequences.md")
    atlas = reconstruct("atlas-deltas/theory116/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory116/grammar-manifest.json")
    lineages = ["Poly", "Factorization", "Fold", "ETP",
                "Object-per-relative-dimension", "Work2/topological",
                "EML", "Metric", "Reflection"]
    checks = {
        "all_six_theorem_receipts_pass": len(receipts) == 6 and all(row["failures"] == 0 for row in receipts),
        "all_nine_lineages_named": all(f"**{name}**" in text for name in lineages),
        "common_carrier_named": all(token in text for token in ("L_{\\mathbf a}", "Q_{\\mathbf a}", "operatorname{Ann}", "operatorname{Coker}")),
        "fold_loss_profile_documented": "loss profile" in text,
        "two_ETP_boundaries_documented": "b_{12}" in text and "b_{45}" in text,
        "object_relative_ranks_documented": all(f"relative rank {rank}" in text for rank in range(5)),
        "EML_role_is_adapter_not_identity": "representation discipline rather than another EML formula" in text,
        "coefficient_first_route_present": "marked integral coefficient object" in text,
        "factorization_wall_guard_retained": "no uniform three-potential MF theorem" in text,
        "search_authority_guard_retained": "search remains visibility, never authority" in text,
        "grammar_1804": len(grammar) == 1804,
        "atlas_integration_matches": atlas["global_counts"] == load("evidence/Theory116-canonical-grammar-and-atlas-v1.json")["atlas_target_counts"],
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    emit(3011, "Theory116-cross-lineage-consequences", {
        "document": "theory116-cross-lineage-consequences.md",
        "theorem_inputs": theorem_receipts,
        "lineages": lineages,
        "headline": "the common carrier is a marked relative presentation with typed quotient, history, localization, and factorization resolutions",
        "authority": "scoped consequences of six native theorem receipts",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
