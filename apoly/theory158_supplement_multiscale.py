#!/usr/bin/env python3
"""Current-root zero-copy Theory 158 supplement federation, Work 8356."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import sqlite3

from federated_atlas import canonical, sha_file
from persistent_federated_atlas import PersistentFederatedAtlas
from theory158_common import ROOT, digest, emit, load, materialize, phase_common, sha256


ENTRIES = {8356: (
    "theory158-supplement-multiscale.md",
    "Theory 158 current-root multiscale federation",
    "The new atlas root exposes all 179,605 semantic records virtually and all 358 supplement records as lazy content-addressed handles, alongside fourteen type lenses, six client panels, eight interaction bridges, and the proposal-only common V3 driver. Recursive JSONL and SQLite reconstructions agree with zero copied semantic payloads.",
)}
SLUGS = {8356: "Theory158-supplement-multiscale"}
PANEL = ROOT / "theory158-supplement-multiscale-panel.json"
STORE = ROOT / "theory158-supplement-multiscale-federation.jsonl"
LATEST = "atlas-deltas/theory158-supplement/atlas/manifest.json"
CLIENTS = (
    ("low-toric", "theory158-low-dimensional-toric-panel.json"),
    ("non-toric-Chow-Weyl", "theory158-nontoric-chow-weyl-panel.json"),
    ("EML-cost", "theory158-eml-hardware-cost-panel.json"),
    ("interactions", "theory158-supplement-interactions-panel.json"),
    ("reflection", "theory158-supplement-reflection-panel.json"),
    ("assurance", "theory158-supplement-assurance-panel.json"),
)


def build():
    manifest = load(LATEST)
    atlas_panel = load("theory158-supplement-atlas-integration-panel.json")["atlas"]
    interactions = load("theory158-supplement-interactions-panel.json")
    reflection = load("theory158-supplement-reflection-panel.json")
    cache = PersistentFederatedAtlas(ROOT, LATEST)
    try:
        cache_report = cache.cache_report()
        ids = [x[0] for x in cache.connection.execute(
            "SELECT id FROM records WHERE id LIKE 't158s-%' OR id LIKE 'T158S-%' ORDER BY collection,ordinal")]
        handles = {rid: {"handle": asdict(cache.handle(rid)),
                         "fibre": asdict(cache.fibre(rid))} for rid in ids}
    finally:
        cache.connection.close()
    counts = atlas_panel["global_counts"]
    rows = [{"id": "T158S-MS-root", "kind": "virtual-atlas-fibre", "root": LATEST,
             "root_digest": sha_file(ROOT / LATEST),
             "semantic_digest": manifest["target_semantic_digest"],
             "counts": counts, "available_records": sum(counts.values()),
             "payloads_copied": 0, "persistent_cache": cache_report}]
    for rid in ids:
        rows.append({"id": f"T158S-MS-handle-{len(rows):04d}", "kind": "lazy-handle",
                     "record": rid, **handles[rid]})
    for axis in ("carrier", "coefficient", "degree", "branch", "orientation", "locality",
                 "authority", "quantifier", "scale", "receiver", "stratum", "level",
                 "variance", "metric"):
        rows.append({"id": f"T158S-MS-axis-{axis}", "kind": "typed-axis-lens",
                     "axis": axis, "hard": axis in ("authority", "quantifier"),
                     "missing": "unspecified"})
    for name, panel in CLIENTS:
        rows.append({"id": f"T158S-MS-client-{name}", "kind": "native-client",
                     "panel": panel, "panel_sha256": sha256(ROOT / panel)})
    for bridge in interactions["bridges"]:
        rows.append({"id": f"T158S-MS-bridge-{bridge['id']}",
                     "kind": "interaction-bridge", "status": bridge["status"],
                     "inputs": bridge["inputs"], "map": bridge["map"],
                     "receiver": bridge["receiver"], "residual": bridge["residual"],
                     "authority": "supplement interaction panel"})
    rows.append({"id": "T158S-MS-default-driver", "kind": "default-proposal-driver",
                 "version": "common-atlas-search/v3 plus bounded three-layer supplement feedback",
                 "modes": ["strict", "adapter-relaxed", "multi-input", "horn-first",
                           "masked", "recursive-fixed-point", "three-meta-layer",
                           "delayed-reentry", "temporary-overlay"],
                 "promotion": "external-checker-only", "root": LATEST,
                 "smoke_digest": atlas_panel["current_root"]["digest"],
                 "smoke_queries": len(atlas_panel["current_root"]["queries"]),
                 "candidate_count": len(reflection["loop"]["candidates"]),
                 "promotion_count": reflection["loop"]["promotion_count"],
                 "payloads_copied": atlas_panel["current_root"]["payloads_copied"]})
    return rows


def write_store():
    rows = build()
    raw = "".join(canonical({"ordinal": i, "payload": row}) + "\n" for i, row in enumerate(rows))
    STORE.write_text(raw)
    return rows, {"path": STORE.name, "records": len(rows),
                  "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                  "semantic_digest": digest(rows)}


def reconstruct():
    rows = []
    for line in STORE.read_text().splitlines():
        item = json.loads(line)
        if item["ordinal"] != len(rows):
            raise ValueError("nonsequential federation ordinal")
        rows.append(item["payload"])
    return rows


def sqlite_report(rows):
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE records(id TEXT PRIMARY KEY, ordinal INTEGER UNIQUE, kind TEXT, payload TEXT)")
    for i, row in enumerate(rows):
        connection.execute("INSERT INTO records VALUES (?,?,?,?)",
                           (row["id"], i, row["kind"], canonical(row)))
    kinds = dict(connection.execute("SELECT kind,COUNT(*) FROM records GROUP BY kind"))
    total = connection.execute("SELECT COUNT(*) FROM records").fetchone()[0]
    connection.close()
    return {"records": total, "kind_counts": kinds, "semantic_digest": digest(rows)}


def compute(write=False):
    if write:
        rows, manifest = write_store()
        rebuilt = reconstruct()
    else:
        rows = build()
        rebuilt = json.loads(json.dumps(rows))
        raw = "".join(canonical({"ordinal": i, "payload": row}) + "\n" for i, row in enumerate(rows))
        manifest = {"path": STORE.name, "records": len(rows),
                    "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                    "semantic_digest": digest(rows)}
    sql = sqlite_report(rebuilt)
    kinds, root, default = sql["kind_counts"], rows[0], rows[-1]
    handle_collections = {}
    for row in rows:
        if row["kind"] == "lazy-handle":
            collection = row["handle"]["collection"]
            handle_collections[collection] = handle_collections.get(collection, 0) + 1
    return {"manifest": manifest, "kind_counts": kinds,
        "recursive_exact": digest(rebuilt) == manifest["semantic_digest"],
        "SQLite_exact": sql["records"] == len(rows) and sql["semantic_digest"] == manifest["semantic_digest"],
        "atlas_records_virtual": root["available_records"], "payloads_copied": root["payloads_copied"],
        "lazy_handles": kinds.get("lazy-handle", 0), "handle_collections": handle_collections,
        "axes": kinds.get("typed-axis-lens", 0), "clients": kinds.get("native-client", 0),
        "bridges": kinds.get("interaction-bridge", 0),
        "persistent_cache": root["persistent_cache"],
        "default_driver": default["candidate_count"] == 9 and default["promotion_count"] == 0
                          and default["smoke_queries"] == 4 and default["payloads_copied"] == 0,
        "authority": "persistent pointers and proposal metadata; addressed evidence adjudicates",
        "historical_work_replays": 0}


def checks(work, data):
    atlas = load("theory158-supplement-atlas-integration-panel.json")["atlas"]
    return {**phase_common(work, ENTRIES[work][0]),
        "recursive": data["recursive_exact"], "SQLite": data["SQLite_exact"],
        "virtual179605": data["atlas_records_virtual"] == 179605 == sum(atlas["global_counts"].values()),
        "zero_copy": data["payloads_copied"] == 0,
        "handles358": data["lazy_handles"] == 358,
        "all_collection_handles": data["handle_collections"] == {"edges": 59, "higher_cells": 19,
            "nodes": 59, "proof_routes": 152, "residual_signatures": 69},
        "axes14": data["axes"] == 14, "clients6": data["clients"] == 6,
        "bridges8": data["bridges"] == 8,
        "cache_exact": data["persistent_cache"]["records"] == 179605
                       and data["persistent_cache"]["unique_ids"] == 179605,
        "default": data["default_driver"], "no_replay": data["historical_work_replays"] == 0}


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute(write)
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(8356,), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
