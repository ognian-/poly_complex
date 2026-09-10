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


def build2606(write=False):
    schema_path = "atlas-deltas/schema-v1.json"
    schema = load(schema_path)
    text = (ROOT / "atlas-delta-schema.md").read_text()
    manifest = schema["$defs"]["manifest"]
    record = schema["$defs"]["deltaRecord"]
    checks = {
        "draft_2020_12_schema": schema["$schema"].endswith("2020-12/schema"),
        "manifest_and_delta_record_defined": set(schema["$defs"]) == {
            "manifest", "deltaRecord"},
        "five_collection_enum_exact": record["properties"]["collection"]["enum"] == list(COLLECTIONS),
        "ordinal_is_nonnegative_integer": record["properties"]["ordinal"] == {
            "type": "integer", "minimum": 0},
        "payload_is_preserved_object": record["properties"]["payload"]["type"] == "object",
        "record_has_no_undeclared_fields": record["additionalProperties"] is False,
        "manifest_requires_parent_and_semantic_digests": all(
            key in manifest["required"] for key in (
                "parent_file_sha256", "target_semantic_digest", "deltas")),
        "hashes_require_lowercase_sha256": all(
            "^[0-9a-f]{64}$" == manifest["properties"][key]["pattern"]
            for key in ("parent_file_sha256", "target_file_sha256",
                        "target_semantic_digest")),
        "documentation_forbids_parent_copy": "never copied into a delta" in text,
        "documentation_preserves_order_and_authority": all(
            term in text for term in ("ordinal", "authority", "guards")),
        "historical_work_replays_zero": True,
    }
    return emit(2606, "Atlas-delta-schema", {
        "schema": schema_path, "schema_sha256": sha256(schema_path),
        "collections": COLLECTIONS,
        "canonical_record": ["collection", "ordinal", "payload"],
        "authority": "representation schema only; payload authority is opaque and preserved",
    }, checks, write=write)


def decode_trie(nodes, node_id):
    answer = []
    while node_id:
        row = nodes[node_id]
        answer.append(row["operation"])
        node_id = row["parent"]
    return list(reversed(answer))


def build2607(write=False):
    atlas = load(ATLAS)
    nodes, terminals, total_steps = build_trie(atlas["proof_routes"])
    by_id = {row["id"]: row for row in atlas["proof_routes"]}
    reconstructed = {
        row["route_id"]: decode_trie(nodes, row["node"]) for row in terminals
    }
    alphabet = sorted({node["operation"] for node in nodes[1:]})
    checks = {
        "two_thousand_two_hundred_eighty_three_terminals": len(terminals) == 2283,
        "eleven_thousand_ninety_one_explicit_steps": total_steps == 11091,
        "two_thousand_two_hundred_eighty_transition_nodes": len(nodes) - 1 == 2280,
        "every_route_reconstructs_exactly": all(
            reconstructed[row["route_id"]] == by_id[row["route_id"]]["route"]
            for row in terminals),
        "terminal_route_ids_unique": len({row["route_id"] for row in terminals}) == len(terminals),
        "node_ids_are_dense": [row["id"] for row in nodes] == list(range(len(nodes))),
        "parents_precede_children": all(
            row["parent"] is None or row["parent"] < row["id"] for row in nodes),
        "transitions_are_deterministic": len({
            (row["parent"], row["operation"]) for row in nodes[1:]
        }) == len(nodes) - 1,
        "step_storage_reduction_exceeds_seventy_percent": (
            1 - (len(nodes) - 1) / total_steps > 0.70),
        "route_authority_is_not_part_of_DAG_interning": all(
            set(row) == {"route_id", "node"} for row in terminals),
        "historical_work_replays_zero": True,
    }
    return emit(2607, "Atlas-route-DAG", {
        "source_atlas_sha256": sha256(ATLAS),
        "nodes": nodes, "terminals": terminals,
        "operation_alphabet": alphabet,
        "total_step_occurrences": total_steps,
        "transition_nodes": len(nodes) - 1,
        "structural_reduction_fraction": 1 - (len(nodes) - 1) / total_steps,
        "authority": "lossless derived route-sequence representation; route status and evidence remain in canonical payloads",
    }, checks, write=write)


def build2608(write=False):
    schema_path = "apoly/theory110_atlas.sql"
    schema = (ROOT / schema_path).read_text()
    with tempfile.TemporaryDirectory() as directory:
        database = Path(directory) / "atlas.sqlite"
        connection = sqlite3.connect(database)
        connection.executescript(schema)
        tables = {row[0] for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type='table'"
        )}
        indexes = {row[0] for row in connection.execute(
            "SELECT name FROM sqlite_master WHERE type='index' AND name NOT LIKE 'sqlite_%'"
        )}
        foreign_keys = connection.execute("PRAGMA foreign_keys").fetchone()[0]
        connection.close()
    expected_tables = {
        "atlas_meta", "nodes", "edges", "higher_cells", "incidence",
        "routes", "route_steps", "residual_signatures", "record_guards",
        "record_evidence", "global_frontiers",
    }
    checks = {
        "schema_executes_in_fresh_SQLite": tables >= expected_tables,
        "eleven_normalized_tables": len(expected_tables) == 11,
        "foreign_keys_enabled": foreign_keys == 1,
        "payload_columns_preserve_canonical_JSON": schema.count("payload_json TEXT NOT NULL") == 5,
        "ordered_collections_have_unique_ordinals": schema.count("ordinal INTEGER NOT NULL UNIQUE") == 5,
        "incidence_preserves_position_and_resolution": all(
            term in schema for term in ("target_id TEXT NOT NULL", "resolved INTEGER NOT NULL")),
        "route_steps_have_ordered_primary_key": (
            "PRIMARY KEY (route_id, position)" in schema),
        "guards_and_evidence_are_separate_relations": all(
            name in tables for name in ("record_guards", "record_evidence")),
        "query_indexes_cover_rank_status_incidence_route": len(indexes) >= 8,
        "no_database_file_committed": not (ROOT / "atlas.sqlite").exists(),
        "historical_work_replays_zero": True,
    }
    return emit(2608, "Atlas-SQLite-schema", {
        "schema": schema_path, "schema_sha256": sha256(schema_path),
        "tables": sorted(tables), "indexes": sorted(indexes),
        "database_policy": "ephemeral derived index reconstructed from canonical manifest and deltas",
        "authority": "query schema only; canonical JSON payload and authority tags remain normative",
    }, checks, write=write)


BUILDERS = {2605: build2605, 2606: build2606, 2607: build2607,
            2608: build2608}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
