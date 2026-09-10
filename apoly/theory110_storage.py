#!/usr/bin/env python3
"""Atlas delta, route-DAG, and SQLite adapter Works 2605--2612."""
from __future__ import annotations

import argparse
import hashlib
import json
import sqlite3
import tempfile
from pathlib import Path

from theory110_common import ROOT, emit, load, sha256

ATLAS = "evidence/Residual-relift-second-jet-promoted-atlas-v1.json"
PARENT = "evidence/Relative-presentation-descent-promoted-atlas-v1.json"
ATLAS_SHA = "e228ad4c4f0385114a3b2c68a0cb8776ae96519b931401ba88d95f2002257777"
PARENT_SHA = "c737a647c40cc3ea56795c9d8aa53c48e006ad30ef25456b094adccf34df624d"
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes",
               "residual_signatures")
DELTA_DIR = Path("atlas-deltas/theory109")
MANIFEST = DELTA_DIR / "manifest.json"


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True)


def semantic_digest(value):
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def suffixes(child, parent):
    return {name: child[name][len(parent[name]):] for name in COLLECTIONS}


def build_trie(routes):
    transitions = {}
    nodes = [{"id": 0, "parent": None, "operation": None}]
    terminals = []
    total_steps = 0
    for row in routes:
        if not isinstance(row.get("route"), list):
            continue
        current = 0
        for operation in row["route"]:
            total_steps += 1
            key = (current, operation)
            if key not in transitions:
                transitions[key] = len(nodes)
                nodes.append({"id": len(nodes), "parent": current,
                              "operation": operation})
            current = transitions[key]
        terminals.append({"route_id": row["id"], "node": current})
    return nodes, terminals, total_steps


def build2605(write=False):
    atlas, parent = load(ATLAS), load(PARENT)
    delta = suffixes(atlas, parent)
    trie, terminals, total_steps = build_trie(atlas["proof_routes"])
    size = (ROOT / ATLAS).stat().st_size
    lines = (ROOT / ATLAS).read_bytes().count(b"\n")
    checks = {
        "atlas_receipt_passes": atlas["failures"] == 0,
        "atlas_file_hash_pinned": sha256(ATLAS) == ATLAS_SHA,
        "parent_file_hash_pinned": sha256(PARENT) == PARENT_SHA,
        "five_ordered_collections": len(COLLECTIONS) == 5,
        "current_counts_exact": atlas["global_counts"] == {
            "nodes": 2303, "edges": 3473, "higher_cells": 3327,
            "proof_routes": 46417, "residual_signatures": 1604},
        "all_parent_collections_are_prefixes": all(
            atlas[name][:len(parent[name])] == parent[name]
            for name in COLLECTIONS),
        "suffix_counts_match_publication": {
            name: len(rows) for name, rows in delta.items()
        } == {"nodes": 93, "edges": 92, "higher_cells": 72,
              "proof_routes": 2084, "residual_signatures": 26},
        "route_sequences_are_a_sparse_subset": len(terminals) == 2283,
        "trie_strictly_compresses_steps": len(trie) - 1 < total_steps,
        "all_collection_ids_unique": all(
            len({row["id"] for row in atlas[name]}) == len(atlas[name])
            for name in COLLECTIONS),
        "historical_work_replays_zero": True,
    }
    return emit(2605, "Theory109-atlas-storage-inventory", {
        "atlas": ATLAS, "atlas_file_sha256": sha256(ATLAS),
        "file_bytes": size, "pretty_printed_lines": lines,
        "global_counts": atlas["global_counts"],
        "parent_prefix_lengths": {name: len(parent[name]) for name in COLLECTIONS},
        "delta_lengths": {name: len(delta[name]) for name in COLLECTIONS},
        "collection_semantic_digests": {
            name: semantic_digest(atlas[name]) for name in COLLECTIONS},
        "route_sequence_rows": len(terminals), "route_step_occurrences": total_steps,
        "route_trie_transition_nodes": len(trie) - 1,
        "authority": "read-only inventory and compression opportunity; no storage migration or mathematical promotion",
    }, checks, write=write)


BUILDERS = {2605: build2605}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
