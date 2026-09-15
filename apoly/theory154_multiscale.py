#!/usr/bin/env python3
"""Theory 154 current-root multiscale federation and v2 search persistence."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
import sqlite3

from federated_atlas import SourcePointer, canonical, delta_objects, sha_bytes, sha_file, type_fibre
from theory154_common import ROOT, digest


STORE = ROOT / "theory154-multiscale-federation.jsonl"
LATEST = "atlas-deltas/theory154/atlas/manifest.json"
SELECTED = tuple(f"t154-result-{i:02d}" for i in (
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11,
    14, 15, 16, 17, 18, 19, 20, 21, 22, 23,
    24, 25, 26, 27, 28, 29, 30, 31, 32, 37,
))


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
    atlas = json.loads((ROOT / "theory154-atlas-integration-panel.json").read_text())["atlas"]
    search = json.loads((ROOT / "theory154-search-panel.json").read_text())
    interactions = json.loads((ROOT / "theory154-interactions-panel.json").read_text())
    registry = json.loads((ROOT / "theory154-adapter-registry.json").read_text())
    handles = selected_handles()
    counts = atlas["global_counts"]
    rows = [{
        "id": "T154-MS-root", "kind": "virtual-atlas-fibre", "root": LATEST,
        "root_digest": sha_file(ROOT / LATEST), "semantic_digest": manifest["target_semantic_digest"],
        "counts": counts, "available_records": sum(counts.values()), "payloads_copied": 0,
    }]
    for rid in SELECTED:
        rows.append({"id": f"T154-MS-handle-{len(rows):02d}", "kind": "lazy-handle", "record": rid, **handles[rid]})
    for axis in ("carrier", "coefficient", "degree", "branch", "orientation", "locality", "authority", "quantifier", "scale", "receiver", "stratum", "level", "variance", "metric"):
        rows.append({"id": f"T154-MS-axis-{axis}", "kind": "typed-axis-lens", "axis": axis, "hard": axis in ("authority", "quantifier"), "missing": "unspecified"})
    for i, adapter in enumerate(registry["adapters"]):
        rows.append({"id": f"T154-MS-adapter-{i:02d}", "kind": "adapter-witness-handle", **adapter})
    for i, route in enumerate(interactions["strict"] + interactions["relaxed"]):
        rows.append({"id": f"T154-MS-route-{i:02d}", "kind": "proof-route-handle", "name": route["name"], "status": route["status"], "guard_debt": route.get("guard_debt", []), "steps": route["steps"]})
    for i, negative in enumerate(interactions["negatives"]):
        rows.append({"id": f"T154-MS-negative-{i:02d}", "kind": "negative-route-handle", **negative})
    for i, query in enumerate(search["run"]["queries"]):
        rows.append({"id": f"T154-MS-query-{i:02d}", "kind": "search-query-handle", "name": query["query"]["name"], "digest": query["digest"], "checker": query["external_checker"], "masked": query["holdout"]["masked"]})
    for name, panel in (
        ("governance", "theory154-governance-panel.json"),
        ("categorical", "theory154-categorical-panel.json"),
        ("collision", "theory154-collision-panel.json"),
        ("metric", "theory154-metric-panel.json"),
        ("affine", "theory154-affine-panel.json"),
        ("search", "theory154-search-panel.json"),
        ("interactions", "theory154-interactions-panel.json"),
        ("assurance", "theory154-assurance-panel.json"),
    ):
        rows.append({"id": f"T154-MS-client-{name}", "kind": "native-client", "panel": panel, "panel_sha256": hashlib.sha256((ROOT / panel).read_bytes()).hexdigest()})
    current = atlas["current_root"]
    rows.append({
        "id": "T154-MS-default-driver", "kind": "default-proposal-driver",
        "version": "common-atlas-search/v2", "modes": ["strict", "adapter-relaxed", "four-input", "horn", "residual", "masked"],
        "promotion": "external-checker-only", "root": LATEST,
        "smoke_digest": current["digest"],
        "smoke_complete": any(x["arity"] == 4 and not x["missing"] for x in current["multi_input"]),
        "payloads_copied": current["payloads_copied"],
    })
    return rows


def write_store():
    rows = build()
    raw = "".join(canonical({"ordinal": i, "payload": row}) + "\n" for i, row in enumerate(rows))
    STORE.write_text(raw)
    return rows, {
        "path": STORE.name, "records": len(rows),
        "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
        "semantic_digest": digest(rows),
    }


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
        connection.execute("INSERT INTO records VALUES (?,?,?,?)", (row["id"], i, row["kind"], canonical(row)))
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
        manifest = {"path": STORE.name, "records": len(rows), "file_sha256": hashlib.sha256(raw.encode()).hexdigest(), "semantic_digest": digest(rows)}
    sql = sqlite_report(rebuilt)
    root = rows[0]
    kinds = sql["kind_counts"]
    return {
        "manifest": manifest, "kind_counts": kinds,
        "recursive_exact": digest(rebuilt) == manifest["semantic_digest"],
        "SQLite_exact": sql["records"] == len(rows) and sql["semantic_digest"] == manifest["semantic_digest"],
        "atlas_records_virtual": root["available_records"], "payloads_copied": root["payloads_copied"],
        "lazy_handles": kinds.get("lazy-handle", 0), "axes": kinds.get("typed-axis-lens", 0),
        "adapters": kinds.get("adapter-witness-handle", 0), "routes": kinds.get("proof-route-handle", 0),
        "negative_routes": kinds.get("negative-route-handle", 0), "queries": kinds.get("search-query-handle", 0),
        "clients": kinds.get("native-client", 0),
        "default_driver": kinds.get("default-proposal-driver", 0) == 1 and rows[-1]["smoke_complete"],
        "authority": "persistent pointers and proposal metadata; addressed evidence promotes",
    }


if __name__ == "__main__":
    print(json.dumps(compute(True), sort_keys=True, indent=2))
