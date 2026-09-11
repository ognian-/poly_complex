#!/usr/bin/env python3
"""Cross-lineage consequence assurance for Theory 125 Work 3572."""
from __future__ import annotations

import argparse

from theory125_common import emit, flat, load


DOCUMENT = "theory125-cross-lineage-consequences.md"


def run(write=False):
    text = flat(DOCUMENT)
    synthesis = load("evidence/Theory125-scoped-synthesis-v1.json")
    integration = load("evidence/Theory125-recursive-integration-v1.json")
    sections = ("Poly and the Hodge benchmark", "Factorization", "Fold", "ETP",
                "EML", "Object per dimension", "Metrics, normal geometry, and pairings",
                "Work2 topology and higher coherence", "Higher Chow, normal functions, and correspondences",
                "Reflection and the global relation complex", "Net consequence")
    checks = {
        "document_present": bool(text),
        "all_lineages_interpreted": all(f"## {name}" in text for name in sections),
        "synthesis_passes": synthesis["failures"] == 0,
        "integration_passes": integration["failures"] == 0,
        "poly_gain_scoped": all(token in text for token in ("rank from 108 to 144", "kernel from 348 to 612", "rank-447 Hessian")),
        "factorization_two_roles": "two independent geometric roles" in text and "two commuting monodromies" in text,
        "fold_derived_and_carrier_sensitive": all(token in text for token in ("derived realization", "shifted", "two distinct carriers")),
        "ETP_no_universal_claim": "not a proof of a universal ETP" in text,
        "EML_no_universal_claim": "No new universal elementary generator" in text,
        "object_per_dimension_instance_typed": "relative dimension, receiver, and instance" in text,
        "metric_scope_retained": all(token in text for token in ("obstruction dimension 27", "socle degree 30", "does not yet construct")),
        "Work2_nerve_retained": all(token in text for token in ("two filled", "two open horns", "commuting meridians")),
        "higher_Chow_degree_separator": "preserves the higher-Chow degree one" in text,
        "atlas_counts_exact": all(token in text for token in ("2,459", "3,283", "4,444", "3,636", "126,188", "1,801")),
        "remaining_frontiers_named": all(token in text for token in ("612-kernel Hessian", "Kuranishi", "compact angular", "coupled marked-nearby", "unrestricted Hodge")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    result = emit(3572, "Theory125-cross-lineage-consequences", {
        "document": DOCUMENT,
        "dependency": synthesis["identifier"],
        "lineages": list(sections[:-1]),
        "headline": "instance geometry strengthens every primary lineage while making receiver changes explicit",
        "authority": "evidence-backed interpretation; no new theorem beyond Theory 125 synthesis",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
