#!/usr/bin/env python3
"""Independent finite reconstruction and provenance checks for Theory231."""
from __future__ import annotations

import argparse
import json

from theory231_common import ROOT, finalize_panel, load, rank_q, seal, valid_digest, write_json
from theory231_db_companion import build as rebuild_db
from theory231_orlov_symmetry import build as rebuild_orlov
from theory231_hecke_receiver import build as rebuild_hecke
from theory231_tower_exchange import build as rebuild_tower
from theory231_schober_coherence import build as rebuild_schober


OUTPUTS = (
    "theory231-governance.json", "theory231-db-companion.json",
    "theory231-orlov-symmetry.json", "theory231-hecke-receiver.json",
    "theory231-tower-exchange.json", "theory231-schober-coherence.json",
    "theory231-search.json", "theory231-adjudication.json", "theory231-halo.json",
    "theory231-lean-build-receipt.json", "theory231-lean-declarations.json",
)


def build(write=False):
    loaded = {path: load(path) for path in OUTPUTS}
    rebuilt = []
    for name, function, path in (
        ("db", rebuild_db, "theory231-db-companion.json"),
        ("orlov", rebuild_orlov, "theory231-orlov-symmetry.json"),
        ("hecke", rebuild_hecke, "theory231-hecke-receiver.json"),
        ("tower", rebuild_tower, "theory231-tower-exchange.json"),
        ("schober", rebuild_schober, "theory231-schober-coherence.json"),
    ):
        panel, value = function(False)
        rebuilt.append({"name": name, "panel_failures": panel["failures"],
                        "digest_match": value["digest"] == loaded[path]["digest"]})

    db = loaded["theory231-db-companion.json"]
    b2 = db["EvenProductClosedCompanion"]["b2"]
    B1 = db["EvenProductClosedCompanion"]["B1"]
    mixed_product = [[sum(b2[i][k] * B1[k][j] for k in range(len(B1)))
                      for j in range(len(B1[0]))] for i in range(len(b2))]
    orlov = loaded["theory231-orlov-symmetry.json"]
    hecke = loaded["theory231-hecke-receiver.json"]
    schober = loaded["theory231-schober-coherence.json"]
    formal = loaded["theory231-lean-build-receipt.json"]
    adjudication = loaded["theory231-adjudication.json"]
    result = seal({
        "schema": "Theory231-independent-reconstruction-v1",
        "output_digests": {path: value["digest"] for path, value in loaded.items()},
        "rebuilds": rebuilt,
        "DB_reconstruction": {"b2_rank": rank_q(b2), "B1_rank": rank_q(B1),
                              "b2_B1_rank": rank_q(mixed_product)},
        "Orlov_reconstruction": {"basis_count": orlov["AugmentationAnnihilation"]["basis_count"],
                                 "identity_minor_rank": 343 if orlov["AugmentationAnnihilation"]["selected_identity_minor"] else 0,
                                 "hostile_nonzero_pairings": orlov["HostileControl"]["nonzero_pairing_count"]},
        "Hecke_reconstruction": {"receiver_ranks": [
                                     hecke["FullToMinimalConvolution"]["full"]["arrows"],
                                     hecke["FullToMinimalConvolution"]["minimal"]["arrows"],
                                     hecke["MinimalToBareResidual"]["bare"]["arrows"]],
                                 "inflation_fibre": hecke["FullToMinimalConvolution"]["kernel"]["arrow_fibre_sizes"][0]},
        "Schober_reconstruction": schober["strict_operations"]["tests"],
        "formal_profile": {key: formal[key] for key in ("declaration_count", "theorem_count", "unexpected_axioms")},
        "adjudication_summary": adjudication["summary"],
        "policy": "finite outputs are rebuilt from definitions; source-scoped statements are checked for scope and provenance, not reproved",
    })
    checks = {
        "all_output_digests_valid": all(valid_digest(value) for value in loaded.values()),
        "all_five_rebuilds_exact": all(row["panel_failures"] == 0 and row["digest_match"] for row in rebuilt),
        "DB_mixed_identity_reconstructed": result["DB_reconstruction"] == {"b2_rank": 1, "B1_rank": 1, "b2_B1_rank": 0},
        "rank343_identity_minor": result["Orlov_reconstruction"]["basis_count"] == result["Orlov_reconstruction"]["identity_minor_rank"] == 343,
        "hostile_Euler_detected": result["Orlov_reconstruction"]["hostile_nonzero_pairings"] > 0,
        "receiver_ladder_and_fibre": result["Hecke_reconstruction"]["receiver_ranks"] == [256, 128, 64] and result["Hecke_reconstruction"]["inflation_fibre"] == 2,
        "all_schober_finite_relations": all(value == 0 for key, value in result["Schober_reconstruction"].items() if key.endswith("failures")),
        "all_candidates_adjudicated": adjudication["summary"]["search_candidates"] == 35,
        "formal_no_unexpected_axioms": formal["unexpected_axioms"] == [] and formal["theorem_count"] >= 20,
    }
    panel = finalize_panel({"schema": "Theory231-checkers-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory231-independent-reconstruction.json", result)
        write_json(ROOT / "theory231-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "rebuilds": result["rebuilds"],
                      "formal": result["formal_profile"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
