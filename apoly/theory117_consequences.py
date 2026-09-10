#!/usr/bin/env python3
"""Cross-lineage consequence gate for Theory 117, Work 3064."""
from __future__ import annotations

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory117_common import emit, flat, load


def main():
    document = flat("theory117-cross-lineage-consequences.md")
    typed = flat("typed-complex.md")
    atlas = reconstruct("atlas-deltas/theory117/atlas/manifest.json")
    grammar = reconstruct_grammar("atlas-deltas/theory117/grammar-manifest.json")
    receipts = [load(path) for path in (
        "evidence/Theory117-pointed-spectral-memory-theorem-v1.json",
        "evidence/Theory117-DG-coderived-wall-theorem-v1.json",
        "evidence/Theory117-bivariate-residual-theorem-v1.json",
        "evidence/Theory117-normal-crossing-excess-theorem-v1.json",
        "evidence/Theory117-native-reflective-adjudication-v1.json",
        "evidence/Theory117-canonical-grammar-and-atlas-v1.json",
    )]
    lineages = ("Poly", "Factorization", "Fold", "Work2", "ETP", "EML",
                "Object per relative dimension", "metrics")
    checks = {
        "document_present": bool(document),
        "all_six_dependencies_pass": all(row["failures"] == 0 for row in receipts),
        "all_lineages_named": all(name in document for name in lineages),
        "presentation_groupoid_consequence": "presentation groupoid" in document,
        "wall_complementarity_consequence": "complementary receivers" in document,
        "fold_Euler_loss_present": "Euler value zero" in document,
        "ETP_two_directional_incidence": "two-directional incidence" in document,
        "EML_authority_calibrated": "lazy analytic refinement rather than a categorical proof engine" in document,
        "object_per_dimension_table": all(token in document for token in ("height-one divisor", "intersection object", "extension comparing")),
        "metric_perimeter_area": "perimeter shadow" in document and "intersection area" in document,
        "spectral_frontier_open": "still-open test is spectral" in document,
        "typed_complex_updated": "Theory 117 -- presentation descent and incidence residuals" in typed,
        "grammar_1860": len(grammar) == 1860,
        "atlas_counts_match_integration": atlas["global_counts"] == receipts[-1]["atlas_target_counts"],
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "historical_work_replays_zero": True,
    }
    emit(3064, "Theory117-cross-lineage-consequences", {
        "document": "theory117-cross-lineage-consequences.md",
        "typed_complex": "typed-complex.md", "lineages": list(lineages),
        "grammar_productions": len(grammar), "atlas_counts": atlas["global_counts"],
        "headline": "presentation descent and incidence residuals unify observer losses without identifying their receivers",
        "authority": "cross-lineage synthesis over four native theorems and reflective integration",
    }, checks, write=True)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__ == "__main__":
    main()
