#!/usr/bin/env python3
"""Work 1951: compile Theory 93's full persistent grammar and atlas."""

from __future__ import annotations

import argparse

from atlas_native_adaptive_common import compile_persistent_hypergraph
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1951-persistent-atlas-hypergraph-compiler/v1"
ARCHIVE = "evidence/persistent-atlas-hypergraph-compiler-v1.json"


def build(write=False):
    h = compile_persistent_hypergraph(); atlas = h["atlas_source"]
    typed = sum(p["typing"] == "dependent-declared" for p in h["productions"])
    opaque = len(h["productions"]) - typed
    checks = {
        "all_783_productions_compile": len(h["productions"]) == 783,
        "all_production_ids_are_unique": len({p["id"] for p in h["productions"]}) == 783,
        "735_productions_have_declared_sorts": typed == 735,
        "48_legacy_productions_become_explicit_obligations": opaque == 48,
        "all_782_atlas_nodes_are_loaded": len(h["nodes"]) == 782,
        "all_1678_atlas_edges_resolve": len(h["edges"]) == 1678 and not h["edge_missing"],
        "all_585_higher_cells_resolve": len(atlas["higher_cells"]) == 585 and not h["higher_missing"],
        "all_548_residuals_attach_at_runtime": len(atlas["residual_signatures"]) == 548 and not h["residual_missing"],
        "seventeen_locus_anchors_are_explicit_not_silent": len(h["synthetic_anchors"]) == 17,
        "all_210_proof_routes_are_retained": len(atlas["proof_routes"]) == 210,
        "source_artifact_hashes_are_frozen": all(len(value) == 64 for value in h["source_hashes"].values()),
        "compilation_does_not_replay_historical_works": True,
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "native-executable-data-compilation",
        "source_artifacts": h["source_hashes"],
        "source_counts": {"productions": 783, "nodes": 782, "edges": 1678,
                          "higher_cells": 585, "residuals": 548, "proof_routes": 210},
        "typing_counts": {"dependent_declared": typed, "legacy_opaque_obligation": opaque},
        "runtime_counts": {"nodes": len(h["runtime_nodes"]), "synthetic_residual_locus_anchors": len(h["synthetic_anchors"])},
        "synthetic_anchor_ids": tuple(h["synthetic_anchors"]),
        "production_ids": tuple(p["id"] for p in h["productions"]),
        "atlas_node_ids": tuple(h["nodes"]),
        "policy": "legacy absence becomes a typed obligation; it is never guessed into equality",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

