#!/usr/bin/env python3
"""Theory 155 current-root multiscale federation and V3 persistence."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
import sqlite3

from federated_atlas import SourcePointer, canonical, delta_objects, sha_bytes, sha_file, type_fibre
from persistent_federated_atlas import PersistentFederatedAtlas
from theory155_common import ROOT, digest
from theory155_search import registry_data


STORE = ROOT / "theory155-multiscale-federation.jsonl"
LATEST = "atlas-deltas/theory155/atlas/manifest.json"
SELECTED = (
    "t155-theory", *(f"t155-result-{i:02d}" for i in range(22)),
    "t155-modular-parity", "t155-threepoint", "t155-affine-projective",
    "t155-metric", "t155-winding", "t155-spherical-wall", "t155-pairwise-only",
    "t155-work-7658", "t155-work-7661",
)


def selected_handles():
    manifest_path = ROOT / LATEST
    manifest = json.loads(manifest_path.read_text())
    segment = manifest["deltas"]["nodes"]
    path = ROOT / segment["path"]
    source_digest = sha_file(path)
    if source_digest != segment["file_sha256"]:
        raise ValueError("node delta digest")
    root_digest = sha_file(manifest_path)
    found = {}
    for offset, length, ordinal, payload in delta_objects(path, "nodes"):
        rid = payload["id"]
        if rid in SELECTED:
            pointer = SourcePointer(
                "nodes", ordinal, rid, segment["path"], offset, length,
                "jsonl", sha_bytes(canonical(payload).encode("ascii")),
                source_digest, root_digest,
            )
            found[rid] = {"handle": asdict(pointer), "fibre": asdict(type_fibre(payload))}
    if set(found) != set(SELECTED):
        raise ValueError(f"missing handles {set(SELECTED) - set(found)}")
    return found


def build():
    manifest = json.loads((ROOT / LATEST).read_text())
    atlas = json.loads((ROOT / "theory155-atlas-integration-panel.json").read_text())["atlas"]
    search = json.loads((ROOT / "theory155-search-panel.json").read_text())
    interactions = json.loads((ROOT / "theory155-interactions-panel.json").read_text())
    handles = selected_handles()
    registry = registry_data()
    cache = PersistentFederatedAtlas(ROOT, LATEST)
    try:
        cache_report = cache.cache_report()
    finally:
        cache.connection.close()
    counts = atlas["global_counts"]
    rows = [{
        "id": "T155-MS-root", "kind": "virtual-atlas-fibre", "root": LATEST,
        "root_digest": sha_file(ROOT / LATEST), "semantic_digest": manifest["target_semantic_digest"],
        "counts": counts, "available_records": sum(counts.values()), "payloads_copied": 0,
        "persistent_cache": cache_report,
    }]
    for rid in SELECTED:
        rows.append({"id": f"T155-MS-handle-{len(rows):02d}", "kind": "lazy-handle",
                     "record": rid, **handles[rid]})
    for axis in ("carrier", "coefficient", "degree", "branch", "orientation", "locality",
                 "authority", "quantifier", "scale", "receiver", "stratum", "level",
                 "variance", "metric"):
        rows.append({"id": f"T155-MS-axis-{axis}", "kind": "typed-axis-lens",
                     "axis": axis, "hard": axis in ("authority", "quantifier"),
                     "missing": "unspecified"})
    for i, adapter in enumerate(registry["adapters"]):
        rows.append({"id": f"T155-MS-adapter-{i:02d}", "kind": "adapter-witness-handle", **adapter})
    for i, square in enumerate(registry["commuting_squares"]):
        rows.append({"id": f"T155-MS-square-{i:02d}", "kind": "commuting-square-handle",
                     "adapters": square})
    for i, cube in enumerate(registry["commuting_cubes"]):
        rows.append({"id": f"T155-MS-cube-{i:02d}", "kind": "commuting-cube-handle",
                     "adapters": cube})
    for i, route in enumerate(interactions["strict"] + interactions["relaxed"]):
        rows.append({"id": f"T155-MS-route-{i:02d}", "kind": "proof-route-handle",
                     "name": route["name"], "status": route["status"],
                     "guard_debt": route.get("guard_debt", []), "steps": route["steps"]})
    for i, negative in enumerate(interactions["negatives"]):
        rows.append({"id": f"T155-MS-negative-{i:02d}", "kind": "negative-route-handle", **negative})
    for i in range(7):
        rows.append({"id": f"T155-MS-open-{i+1:02d}", "kind": "open-residual-handle",
                     "record": f"T155-OPEN-{i+1:02d}"})
    for i, query in enumerate(search["run"]["queries"]):
        rows.append({"id": f"T155-MS-query-{i:02d}", "kind": "search-query-handle",
                     "name": query["query_requested"]["name"], "digest": query["digest"],
                     "checker": query["external_checker"], "masked": query["holdout"]["masked"]})
    for name, panel in (
        ("governance", "theory155-governance-panel.json"),
        ("modular", "theory155-modular-panel.json"),
        ("threepoint", "theory155-threepoint-panel.json"),
        ("affine", "theory155-affine-category-panel.json"),
        ("metric", "theory155-metric-winding-panel.json"),
        ("search", "theory155-search-panel.json"),
        ("interactions", "theory155-interactions-panel.json"),
        ("assurance", "theory155-assurance-panel.json"),
    ):
        rows.append({"id": f"T155-MS-client-{name}", "kind": "native-client", "panel": panel,
                     "panel_sha256": hashlib.sha256((ROOT / panel).read_bytes()).hexdigest()})
    current = atlas["current_root"]
    rows.append({
        "id": "T155-MS-category-bridge", "kind": "exact-category-bridge",
        "source": "H_1(F2)-modules", "target": "F2[C2]-modules",
        "map": "T maps to sheet swap", "before_K0": True, "products_checked": 16,
    })
    rows.append({
        "id": "T155-MS-default-driver", "kind": "default-proposal-driver",
        "version": "common-atlas-search/v3",
        "modes": ["strict", "square-relaxed", "cube-relaxed", "multi-input", "horn", "residual", "masked"],
        "promotion": "external-checker-only", "root": LATEST,
        "smoke_digest": current["digest"],
        "smoke_complete": atlas["lower_horn_complete"] and atlas["strong_horn_one_missing"],
        "payloads_copied": current["payloads_copied"],
    })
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
            raise ValueError("ordinal")
        rows.append(item["payload"])
    return rows


def sqlite_report(rows):
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE records(id TEXT PRIMARY KEY, ordinal INTEGER UNIQUE, kind TEXT, payload TEXT)")
    for i, row in enumerate(rows):
        connection.execute("INSERT INTO records VALUES (?,?,?,?)",
                           (row["id"], i, row["kind"], canonical(row)))
    counts = dict(connection.execute("SELECT kind,COUNT(*) FROM records GROUP BY kind"))
    total = connection.execute("SELECT COUNT(*) FROM records").fetchone()[0]
    connection.close()
    return {"records": total, "kind_counts": counts, "semantic_digest": digest(rows)}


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
    root, kinds = rows[0], sql["kind_counts"]
    cache = root["persistent_cache"]
    return {
        "manifest": manifest, "kind_counts": kinds,
        "recursive_exact": digest(rebuilt) == manifest["semantic_digest"],
        "SQLite_exact": sql["records"] == len(rows) and sql["semantic_digest"] == manifest["semantic_digest"],
        "atlas_records_virtual": root["available_records"], "payloads_copied": root["payloads_copied"],
        "lazy_handles": kinds.get("lazy-handle", 0), "axes": kinds.get("typed-axis-lens", 0),
        "adapters": kinds.get("adapter-witness-handle", 0),
        "squares": kinds.get("commuting-square-handle", 0), "cubes": kinds.get("commuting-cube-handle", 0),
        "routes": kinds.get("proof-route-handle", 0),
        "negative_routes": kinds.get("negative-route-handle", 0),
        "open_residuals": kinds.get("open-residual-handle", 0),
        "queries": kinds.get("search-query-handle", 0), "clients": kinds.get("native-client", 0),
        "category_bridges": kinds.get("exact-category-bridge", 0),
        "default_driver": kinds.get("default-proposal-driver", 0) == 1 and rows[-1]["smoke_complete"],
        "persistent_cache": cache,
        "cache_speedup": cache["build_seconds"] / max(cache["open_seconds"], 1e-9),
        "authority": "persistent pointers and proposal metadata; addressed evidence promotes",
    }


if __name__ == "__main__":
    print(json.dumps(compute(True), sort_keys=True, indent=2))
