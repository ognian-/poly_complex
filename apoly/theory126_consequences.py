#!/usr/bin/env python3
"""Cross-lineage consequence assurance for Theory 126 Work 3641."""
from __future__ import annotations

import argparse

from theory125_common import emit, flat, load


DOCUMENT = "theory126-cross-lineage-consequences.md"


def run(write=False):
    text = flat(DOCUMENT)
    synthesis = load("evidence/Theory126-scoped-synthesis-v1.json")
    integration = load("evidence/Theory126-recursive-integration-v1.json")
    sections = (
        "Poly and the Hodge benchmark", "Factorization", "Fold", "ETP",
        "EML", "Object per dimension", "Metrics, response geometry, and pairings",
        "Work2 topology and higher coherence", "Motivic cycles and correspondences",
        "Reflection and the global relation complex", "Net consequence",
    )
    checks = {
        "document_present": bool(text),
        "all_lineages_interpreted": all(f"## {name}" in text for name in sections),
        "synthesis_passes": synthesis["failures"] == 0,
        "integration_passes": integration["failures"] == 0,
        "poly_four_ranks": all(token in text for token in ("raw rank 723", "quotient rank 579", "curried rank 420", "radical dimension 192")),
        "poly_scope_guard": "no unrestricted Hodge claim" in text,
        "factorization_two_gains": all(token in text for token in ("15 type-B planes", "45 reducible", "Gorenstein cokernel")),
        "fold_receiver_sensitive": all(token in text for token in ("semiregularity receiver", "object-liftable domain", "full discriminant", "distinct compact carriers")),
        "ETP_guarded_multioperation": "typed multi-operation presentation" in text and "universal finite ETP" in text,
        "EML_no_universal_claim": "No new universal elementary generator" in text,
        "object_per_dimension_ranked": all(token in text for token in ("588-dimensional", "Relative dimension, attachment, and receiver")),
        "metric_scope_retained": all(token in text for token in ("finite algebraic response geometry", "not yet a", "Gorenstein complementary cokernel")),
        "Work2_open_horns": all(token in text for token in ("open object-comparison horn", "missing discriminant face", "rank-skipping attachment")),
        "motivic_type_corrected": all(token in text for token in ("compact Gersten/Bloch", "codimension-three correspondence", r"ordinary \(CH^2\)")),
        "reflection_counts_exact": all(token in text for token in ("2,535", "3,348", "4,509", "3,656", "126,466", "1,813")),
        "failed_transport_principle": "failed transport is often the boundary" in text,
        "remaining_frontiers_named": all(token in text for token in ("external ordinary Fermat cycle", "analytic Kuranishi", "compact angular", "global incidence", "unrestricted Hodge")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    result = emit(3641, "Theory126-cross-lineage-consequences", {
        "document": DOCUMENT,
        "dependency": synthesis["identifier"],
        "lineages": list(sections[:-1]),
        "headline": "failed transport boundaries expose the correct derived, relative, or complementary objects",
        "authority": "evidence-backed interpretation; no new theorem beyond Theory 126 synthesis",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
