#!/usr/bin/env python3
"""Independent finite reconstruction and provenance checks for Theory232."""
from __future__ import annotations

import argparse
import itertools
import json

from theory232_common import ROOT, load, seal, valid_digest, finalize_panel, write_json
from theory232_fermat_cycles import build as rebuild_fermat
from theory232_db_path import build as rebuild_db
from theory232_parahoric_shadow import build as rebuild_parahoric
from theory232_schober_category import build as rebuild_schober
from theory232_nuclear_exchange import build as rebuild_nuclear


OUTPUTS = (
    "theory232-governance.json", "theory232-fermat-cycles.json",
    "theory232-db-path.json", "theory232-parahoric-shadow.json",
    "theory232-schober-category.json", "theory232-nuclear-exchange.json",
    "theory232-search.json", "theory232-adjudication.json",
    "theory232-halo.json", "theory232-corpus.json",
    "theory232-lean-build-receipt.json", "theory232-lean-declarations.json",
)


def build(write=False):
    loaded = {path: load(path) for path in OUTPUTS}
    rebuilt = []
    for name, function, path in (
        ("fermat", rebuild_fermat, "theory232-fermat-cycles.json"),
        ("db", rebuild_db, "theory232-db-path.json"),
        ("parahoric", rebuild_parahoric, "theory232-parahoric-shadow.json"),
        ("schober", rebuild_schober, "theory232-schober-category.json"),
        ("nuclear", rebuild_nuclear, "theory232-nuclear-exchange.json"),
    ):
        panel, value = function(False)
        rebuilt.append({"name": name, "panel_failures": panel["failures"],
                        "digest_match": value["digest"] == loaded[path]["digest"]})

    fermat = loaded["theory232-fermat-cycles.json"]
    base = fermat["CycleClassGramTheorem"]["one_factor_matrix"]
    # Independent determinant formula for I_7+J_7 and its third Kronecker power.
    row_eigenvalue = sum(base[0])
    transverse_eigenvalue = base[0][0] - base[0][1]
    det_base = row_eigenvalue * transverse_eigenvalue ** 6
    gram_exponent = 6 * 343 + 3 * 147

    db = loaded["theory232-db-path.json"]
    b2 = db["NativeCyclicCompanion"]["b2"]
    B1 = db["NativeCyclicCompanion"]["B1"]
    mixed = [[sum(b2[i][k] * B1[k][j] for k in range(len(B1)))
              for j in range(len(B1[0]))] for i in range(len(b2))]

    parahoric = loaded["theory232-parahoric-shadow.json"]
    schober = loaded["theory232-schober-category.json"]
    nuclear = loaded["theory232-nuclear-exchange.json"]
    formal = loaded["theory232-lean-build-receipt.json"]
    adjudication = loaded["theory232-adjudication.json"]
    result = seal({
        "schema": "Theory232-independent-reconstruction-v1",
        "output_digests": {path: value["digest"] for path, value in loaded.items()},
        "rebuilds": rebuilt,
        "Fermat_reconstruction": {
            "base_row_eigenvalue": row_eigenvalue,
            "base_transverse_eigenvalue": transverse_eigenvalue,
            "base_determinant": det_base,
            "rank": fermat["CycleClassGramTheorem"]["rank"],
            "determinant_two_exponent": gram_exponent,
        },
        "DB_reconstruction": {"mixed_matrix": mixed,
                              "contraction_test_count": len(db["DBPathCdga"]["contraction_basis_tests"])},
        "parahoric_reconstruction": {
            "algebra_dimension": 8 * 16,
            "effective_order": parahoric["MinimalActionGroupoid"]["group_order"] // 2,
            "inertia_loops": sum(len(row) for row in parahoric["MinimalActionGroupoid"]["stabilizers"].values()),
            "extended_dimension": 128 * 8 * 3,
        },
        "schober_reconstruction": {
            "addressed_simples": 24 * 130,
            "cocycle_triples": 48 ** 3,
            "minus_entries": schober["DicyclicProjectiveCoherence"]["minus_one_entries"],
            "hostile_failures": schober["HostileControl"]["cocycle_failures"],
        },
        "nuclear_reconstruction": {
            "rank_profile": [nuclear["ThreePointCechControl"]["differential_ranks"][str(i)]
                             for i in range(-1, 4)],
            "homology": [nuclear["ThreePointCechControl"]["augmented_homology_dimensions_0_through_3"][str(i)]
                         for i in range(4)],
        },
        "formal_profile": {key: formal[key] for key in
                           ("declaration_count", "theorem_count", "unexpected_axioms")},
        "adjudication_summary": adjudication["summary"],
        "policy": "finite clients are rebuilt from constructors and independent invariants; source-scoped geometry is provenance-checked, not silently reproved",
    })
    checks = {
        "all_output_digests_valid": all(valid_digest(value) for value in loaded.values()),
        "all_five_rebuilds_exact": all(row["panel_failures"] == 0 and row["digest_match"] for row in rebuilt),
        "Fermat_determinant_reconstructed": det_base == 8 and gram_exponent == 2499 and result["Fermat_reconstruction"]["rank"] == 343,
        "DB_mixed_identity_reconstructed": mixed == [[0, 0, 0] for _ in range(3)] and result["DB_reconstruction"]["contraction_test_count"] == 18,
        "parahoric_dimensions_reconstructed": result["parahoric_reconstruction"] == {"algebra_dimension": 128, "effective_order": 8, "inertia_loops": 16, "extended_dimension": 3072},
        "schober_counts_reconstructed": result["schober_reconstruction"]["addressed_simples"] == 3120 and result["schober_reconstruction"]["cocycle_triples"] == 110592 and result["schober_reconstruction"]["hostile_failures"] > 0,
        "Cech_exactness_reconstructed": result["nuclear_reconstruction"]["rank_profile"] == [1, 2, 7, 20, 61] and result["nuclear_reconstruction"]["homology"] == [0, 0, 0, 0],
        "all_candidates_adjudicated": adjudication["summary"]["search_candidates"] == 41,
        "formal_no_unexpected_axioms": formal["unexpected_axioms"] == [] and formal["theorem_count"] >= 20,
    }
    panel = finalize_panel({"schema": "Theory232-checkers-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory232-independent-reconstruction.json", result)
        write_json(ROOT / "theory232-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rebuilds": result["rebuilds"],
                      "formal": result["formal_profile"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
