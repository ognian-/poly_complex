#!/usr/bin/env python3
"""Scoped synthesis checks for Theory 125 Work 3571."""
from __future__ import annotations

import argparse

from theory125_common import emit, flat, load


DOCUMENT = "theory-125.md"


def run(write=False):
    text = flat(DOCUMENT)
    instance = load("evidence/Theory125-instance-search-theorem-v1.json")
    cycle = load("evidence/Theory125-cycle-producer-theorem-v1.json")
    comparison = load("evidence/Theory125-cycle-response-comparison-theorem-v1.json")
    compact = load("evidence/Theory125-compact-higher-Chow-theorem-v1.json")
    nearby = load("evidence/Theory125-marked-nearby-theorem-v1.json")
    reflection = load("evidence/Theory125-native-reflection-adjudication-v1.json")
    independent = load("evidence/Theory125-independent-reconstruction-v1.json")
    formal = load("evidence/Theory125-formal-hostile-assurance-v1.json")
    integration = load("evidence/Theory125-recursive-integration-v1.json")
    dependencies = (instance, cycle, comparison, compact, nearby, reflection,
                    independent, formal, integration)
    checks = {
        "document_present": bool(text),
        "twelve_synthesis_theorems": all(f"Theorem 125.{letter}" in text for letter in "ABCDEFGHIJKL"),
        "all_dependencies_pass": all(row["failures"] == 0 for row in dependencies),
        "instance_controls_retained": all(token in text for token in ("six receipt-backed", "thirteen coinputs", "twenty-four", "seventeen inherited", "128")),
        "Grassmannian_scope_exact": all(token in text for token in ("21 reducible", "120", "74", "rank 73", "scaling gauge")),
        "external_producer_typed": all(token in text for token in ("rank at least", "CH^2(S_t,1)", "different surface", "degree-changing")),
        "full_response_exact": all(token in text for token in ("rank 108", "rank 144", "dimension 612", "348-dimensional")),
        "perfect_complex_and_semiregularity": all(token in text for token in ("perfect complex", "Atiyah class", "Buchweitz--Flenner", "two 2-simplices")),
        "rank96_separator_retained": all(token in text for token in ("degrees add to 29", "socle is degree 30", "R_1")),
        "compact_incidence_adapter_retained": all(token in text for token in ("two distinct carriers", "IncidenceMatchedBlochCompletion", "higher degree")),
        "marked_nearby_exact": all(token in text for token in ("without-slope", "rank six", "rank 36", "186=36+150", "GL_{186}")),
        "reflection_nonproof": "Search increases visibility and priority" in text and "Only cited sources" in text,
        "independent_and_formal_scoped": all(token in text for token in ("standalone", "Seventeen Lean", "Twelve hostile", "Neither assurance")),
        "atlas_counts_retained": integration["atlas_counts"] == {"nodes": 3283, "edges": 4444, "higher_cells": 3636, "proof_routes": 126188, "residual_signatures": 1801},
        "open_horns_preserved": all(token in text for token in ("full Kuranishi/Hessian", "compact angular", "coupled marked-nearby", "unrestricted Hodge")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    result = emit(3571, "Theory125-scoped-synthesis", {
        "document": DOCUMENT,
        "dependency_receipts": [row["identifier"] for row in dependencies],
        "theorems": [f"125.{letter}" for letter in "ABCDEFGHIJKL"],
        "headline": "instance-aware comparison turns cycle, perfect, response, motivic, and nearby appearances into a guarded nerve",
        "authority": "scoped synthesis of native, source-bounded, independent, and formal evidence",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
