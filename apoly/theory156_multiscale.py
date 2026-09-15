#!/usr/bin/env python3
"""Current-root Theory 156 multiscale federation, Work 7860."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import sqlite3

from federated_atlas import SourcePointer, canonical, delta_objects, sha_bytes, sha_file, type_fibre
from persistent_federated_atlas import PersistentFederatedAtlas
from theory156_common import ROOT, digest, emit, materialize, phase_common


ENTRIES = {
    7860: (
        "theory156-multiscale-integration.md",
        "Theory 156 multiscale federation",
        "The current atlas root is exposed through sixty-eight lazy node handles, fourteen type-axis lenses, all feedback rules and macro views, all candidate, hostile, and open paths, nine native clients, and a zero-copy persistent index. The common driver sees the published candidates but cannot promote them.",
    ),
}
SLUGS = {7860: "Theory156-multiscale-integration"}
PANEL = ROOT / "theory156-multiscale-panel.json"
STORE = ROOT / "theory156-multiscale-federation.jsonl"
LATEST = "atlas-deltas/theory156/atlas/manifest.json"


def feedback():
    return json.loads((ROOT / "theory156-feedback-panel.json").read_text())


def selected_ids():
    fb = feedback()
    return (
        "t156-theory",
        *(f"t156-result-{i:02d}" for i in range(48)),
        *(x["id"] for x in fb["seed_overlay"]),
        *(x["id"] for x in fb["loop"]["candidates"]),
    )


def selected_handles():
    manifest_path = ROOT / LATEST
    manifest = json.loads(manifest_path.read_text())
    segment = manifest["deltas"]["nodes"]
    path = ROOT / segment["path"]
    source_digest = sha_file(path)
    if source_digest != segment["file_sha256"]:
        raise ValueError("node delta digest mismatch")
    root_digest = sha_file(manifest_path)
    wanted, found = set(selected_ids()), {}
    for offset, length, ordinal, payload in delta_objects(path, "nodes"):
        rid = payload["id"]
        if rid in wanted:
            pointer = SourcePointer(
                "nodes", ordinal, rid, segment["path"], offset, length, "jsonl",
                sha_bytes(canonical(payload).encode("ascii")), source_digest, root_digest,
            )
            found[rid] = {"handle": asdict(pointer), "fibre": asdict(type_fibre(payload))}
    if set(found) != wanted:
        raise ValueError(f"missing handles {wanted - set(found)}")
    return found


def build():
    manifest = json.loads((ROOT / LATEST).read_text())
    atlas = json.loads((ROOT / "theory156-atlas-integration-panel.json").read_text())["atlas"]
    fb = feedback()
    assurance = json.loads((ROOT / "theory156-assurance-panel.json").read_text())
    handles = selected_handles()
    cache = PersistentFederatedAtlas(ROOT, LATEST)
    try:
        cache_report = cache.cache_report()
    finally:
        cache.connection.close()
    counts = atlas["global_counts"]
    rows = [{
        "id": "T156-MS-root", "kind": "virtual-atlas-fibre", "root": LATEST,
        "root_digest": sha_file(ROOT / LATEST), "semantic_digest": manifest["target_semantic_digest"],
        "counts": counts, "available_records": sum(counts.values()), "payloads_copied": 0,
        "persistent_cache": cache_report,
    }]
    for rid in selected_ids():
        rows.append({"id": f"T156-MS-handle-{len(rows):03d}", "kind": "lazy-handle",
                     "record": rid, **handles[rid]})
    for axis in ("carrier", "coefficient", "degree", "branch", "orientation", "locality",
                 "authority", "quantifier", "scale", "receiver", "stratum", "level",
                 "variance", "metric"):
        rows.append({"id": f"T156-MS-axis-{axis}", "kind": "typed-axis-lens", "axis": axis,
                     "hard": axis in ("authority", "quantifier"), "missing": "unspecified"})
    for rule in fb["rules"]:
        rows.append({"id": f"T156-MS-rule-{rule['id']}", "kind": "recursive-rule-handle",
                     "premises": rule["premises"], "conclusion": rule["conclusion"],
                     "guard": rule["guard"], "residual": rule["residual"],
                     "authority": "candidate-only"})
    for macro in fb["loop"]["macros"]:
        rows.append({"id": f"T156-MS-{macro['id']}", "kind": "macro-view-handle", **macro})
    for candidate in fb["loop"]["candidates"]:
        rows.append({"id": f"T156-MS-candidate-{candidate['round']}",
                     "kind": "candidate-route-handle", "record": candidate["id"],
                     "premises": candidate["premises"], "conclusion": candidate["conclusion"],
                     "guard": candidate["guard"], "residual": candidate["residual"],
                     "authority": "heuristic-only"})
    for i, name in enumerate(sorted(assurance["hostile_controls"])):
        rows.append({"id": f"T156-MS-negative-{i:02d}", "kind": "negative-route-handle",
                     "name": name, "passed": assurance["hostile_controls"][name],
                     "authority": "native-negative"})
    for i in range(12):
        rows.append({"id": f"T156-MS-open-{i+1:02d}", "kind": "open-residual-handle",
                     "record": f"T156-OPEN-{i+1:02d}"})
    for i, round_row in enumerate(fb["loop"]["rounds"]):
        rows.append({"id": f"T156-MS-round-{i}", "kind": "feedback-round-handle",
                     "round": i, "search_digest": round_row["search_digest"],
                     "new_candidates": list(round_row["new_candidates"]),
                     "overlay_size": round_row["overlay_size_after"]})
    for name, holdout in sorted(fb["holdouts"].items()):
        rows.append({"id": f"T156-MS-holdout-{name}", "kind": "masked-holdout-handle",
                     "name": name, "passed": holdout["complete"], "masked": holdout["masked"]})
    for name, candidates in sorted(fb["ablations"].items()):
        rows.append({"id": f"T156-MS-ablation-{name}", "kind": "ablation-handle",
                     "name": name, "surviving_candidates": candidates})
    for name, panel in (
        ("governance", "theory156-governance-panel.json"),
        ("categorical", "theory156-categorical-panel.json"),
        ("multinearby", "theory156-multinearby-panel.json"),
        ("metric", "theory156-metric-compact-panel.json"),
        ("Fano", "theory156-fano-quiver-panel.json"),
        ("Work2", "theory156-work2-trees-panel.json"),
        ("feedback", "theory156-feedback-panel.json"),
        ("interactions", "theory156-interactions-panel.json"),
        ("assurance", "theory156-assurance-panel.json"),
    ):
        rows.append({"id": f"T156-MS-client-{name}", "kind": "native-client", "panel": panel,
                     "panel_sha256": hashlib.sha256((ROOT / panel).read_bytes()).hexdigest()})
    rows.append({
        "id": "T156-MS-same-graph-unifier", "kind": "exact-interaction-bridge",
        "inputs": ["Kirchhoff cofactor", "cotree complement", "stable coefficient", "Chow point", "Weyl Delta", "Work2 history"],
        "guard": "one fixed weighted graph", "residual": "cross-graph transport absent",
        "authority": "Theory156 native interaction panel",
    })
    current = atlas["current_root"]
    rows.append({
        "id": "T156-MS-default-driver", "kind": "default-proposal-driver",
        "version": "common-atlas-feedback/v1 over common-atlas-search/v3",
        "modes": ["strict", "adapter-relaxed", "multi-input", "horn", "masked", "recursive-fixed-point", "meta-layer", "temporary-overlay"],
        "promotion": "external-checker-only", "root": LATEST,
        "smoke_digest": current["digest"], "smoke_queries": len(current["queries"]),
        "candidate_count": len(fb["loop"]["candidates"]),
        "promotion_count": fb["loop"]["promotion_count"], "payloads_copied": current["payloads_copied"],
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
            raise ValueError("nonsequential federation ordinal")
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
        manifest = {"path": STORE.name, "records": len(rows),
                    "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                    "semantic_digest": digest(rows)}
    sql = sqlite_report(rebuilt)
    kinds, root, default = sql["kind_counts"], rows[0], rows[-1]
    return {
        "manifest": manifest, "kind_counts": kinds,
        "recursive_exact": digest(rebuilt) == manifest["semantic_digest"],
        "SQLite_exact": sql["records"] == len(rows) and sql["semantic_digest"] == manifest["semantic_digest"],
        "atlas_records_virtual": root["available_records"], "payloads_copied": root["payloads_copied"],
        "lazy_handles": kinds.get("lazy-handle", 0), "axes": kinds.get("typed-axis-lens", 0),
        "rules": kinds.get("recursive-rule-handle", 0), "macros": kinds.get("macro-view-handle", 0),
        "candidates": kinds.get("candidate-route-handle", 0),
        "negative_routes": kinds.get("negative-route-handle", 0),
        "open_residuals": kinds.get("open-residual-handle", 0),
        "rounds": kinds.get("feedback-round-handle", 0),
        "holdouts": kinds.get("masked-holdout-handle", 0), "ablations": kinds.get("ablation-handle", 0),
        "clients": kinds.get("native-client", 0), "bridges": kinds.get("exact-interaction-bridge", 0),
        "persistent_cache": root["persistent_cache"],
        "default_driver": default["candidate_count"] == 3 and default["promotion_count"] == 0 and default["smoke_queries"] == 3,
        "authority": "persistent pointers and proposal metadata; addressed evidence promotes",
    }


def checks(work, data):
    atlas = json.loads((ROOT / "theory156-atlas-integration-panel.json").read_text())["atlas"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "recursive": data["recursive_exact"], "SQLite": data["SQLite_exact"],
        "virtual": data["atlas_records_virtual"] == sum(atlas["global_counts"].values()),
        "zero_copy": data["payloads_copied"] == 0, "handles68": data["lazy_handles"] == 68,
        "axes14": data["axes"] == 14, "rules18": data["rules"] == 18,
        "macros18": data["macros"] == 18, "candidates3": data["candidates"] == 3,
        "negatives54": data["negative_routes"] == 54, "opens12": data["open_residuals"] == 12,
        "rounds4": data["rounds"] == 4, "holdouts5": data["holdouts"] == 5,
        "ablations4": data["ablations"] == 4, "clients9": data["clients"] == 9,
        "bridge1": data["bridges"] == 1, "cache_reused": data["persistent_cache"]["reused"],
        "default": data["default_driver"],
    }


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
    parser.add_argument("--work", type=int, choices=(7860,), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
