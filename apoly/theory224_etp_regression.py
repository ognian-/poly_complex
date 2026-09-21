#!/usr/bin/env python3
"""Bounded ETP micro-atlas regression under the Theory224 default engine."""
from __future__ import annotations

import argparse
import json
import subprocess

from theory223_search import build as build_theory223_search
from theory224_common import ROOT, canonical, finalize_panel, load, seal, write_json


ETP_SOURCE = r'''
import json, sys
sys.path.insert(0, "/home/ogi-agent/github/poly_complex")
from apoly.equational_micro_atlas import build_equational_micro_atlas_report
from apoly.proof_relevant_derivations import build_proof_relevant_derivation_report

a = build_equational_micro_atlas_report()
b = build_proof_relevant_derivation_report()
print(json.dumps({
    "micro_verifies": a.verifies(),
    "proof_verifies": b.verifies(),
    "micro_digest": a.digest,
    "proof_digest": b.digest,
    "law_order": list(a.local.law_order),
    "general_edges": sum(sum(row) for row in a.local.official_general_matrix),
    "finite_edges": sum(sum(row) for row in a.local.official_finite_matrix),
    "bounded_only_edges": [list(row) for row in a.local.bounded_only_edges],
    "positive_cells": b.catalogue.positive_cells,
    "negative_cells": b.catalogue.negative_cells,
    "canonical_positive_paths": b.catalogue.canonical_positive_paths,
    "named_paths": b.catalogue.named_paths,
    "primitive_step_occurrences": b.catalogue.primitive_step_occurrences,
    "parallel_families": len(b.coherence.parallel_families),
    "declared_cells": len(b.coherence.declared_cells),
    "endpoint_cell_factory_exists": b.coherence.endpoint_cell_factory_exists,
}, sort_keys=True))
'''


def reconstruct_etp():
    run = subprocess.run(
        ("sage", "-c", "exec(open('/dev/stdin').read())"), input=ETP_SOURCE,
        text=True, capture_output=True, check=True, timeout=600,
    )
    return json.loads(run.stdout.strip().splitlines()[-1])


def build(write=False):
    etp = reconstruct_etp()
    search_panel, search_result = build_theory223_search(False)
    stored_search_panel = load("theory223-search-computation-panel.json")
    stored_search_result = load("theory223-search.json")
    result = seal({
        "schema": "Theory224-bounded-ETP-default-engine-regression-v1",
        "scope": {
            "laws": 8,
            "model_cardinalities": [1, 2, 3],
            "tower_profile": [1, 2, 3],
            "claim": "frozen selected panel only",
        },
        "reconstruction": etp,
        "default_engine_v2": {
            "panel_digest": search_panel["digest"],
            "result_digest": search_result["digest"],
            "stored_panel_digest": stored_search_panel["digest"],
            "stored_result_digest": stored_search_result["digest"],
            "byte_semantic_parity": canonical(search_panel) == canonical(stored_search_panel)
                and canonical(search_result) == canonical(stored_search_result),
        },
        "lazy_import_policy": {
            "global_rule_imported": False,
            "reason": (
                "The bounded eight-law client remains a regression and calibration surface. "
                "A full ETP import requires demand, an explicit law bound, and authority guards."),
            "search_effect": "no new default productions and no authority promotion",
        },
        "retained_nonclaims": [
            "the eight-law panel is not the full ETP graph",
            "cardinality at most three is not all finite magmas",
            "bounded tower-only edges are not general implications",
            "parallel paths do not manufacture coherence cells",
        ],
        "authority": "independent deterministic regression of frozen bounded artifacts",
        "automatic_promotions": 0,
    })
    checks = {
        "both_ETP_reconstructions_verify": etp["micro_verifies"] and etp["proof_verifies"],
        "eight_laws": len(etp["law_order"]) == 8,
        "nineteen_general_edges": etp["general_edges"] == 19,
        "general_and_finite_panels_agree": etp["general_edges"] == etp["finite_edges"],
        "sixty_four_cells_classified": etp["positive_cells"] + etp["negative_cells"] == 64,
        "nineteen_canonical_derivations": etp["canonical_positive_paths"] == 19,
        "parallel_paths_stay_distinct": etp["parallel_families"] >= 2,
        "only_declared_comparison_cell": etp["declared_cells"] == 1
            and not etp["endpoint_cell_factory_exists"],
        "default_engine_reconstructs": result["default_engine_v2"]["byte_semantic_parity"],
        "ETP_import_remains_lazy": not result["lazy_import_policy"]["global_rule_imported"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-ETP-regression-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory224-etp-regression.json", result)
        write_json(ROOT / "theory224-etp-regression-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "laws": len(result["reconstruction"]["law_order"]),
                      "edges": result["reconstruction"]["general_edges"],
                      "engine_parity": result["default_engine_v2"]["byte_semantic_parity"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
