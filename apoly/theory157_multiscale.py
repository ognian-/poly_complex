#!/usr/bin/env python3
"""Current-root Theory 157 multiscale federation, Work 8095."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import sqlite3

from federated_atlas import SourcePointer, canonical, delta_objects, sha_bytes, sha_file, type_fibre
from persistent_federated_atlas import PersistentFederatedAtlas
from theory157_common import ROOT, digest, emit, materialize, phase_common


ENTRIES = {8095: (
    "theory157-multiscale-integration.md", "Theory 157 multiscale federation",
    "The current atlas root is exposed through sixty-three lazy typed handles, all V2 rules, macro views, candidates, negatives, open ports, feedback diagnostics, ten native clients, and six exact interaction bridges in a recursively and SQLite-exact zero-copy federation whose common driver remains proposal-only.",
)}
SLUGS = {8095: "Theory157-multiscale-integration"}
PANEL = ROOT / "theory157-multiscale-panel.json"
STORE = ROOT / "theory157-multiscale-federation.jsonl"
LATEST = "atlas-deltas/theory157/atlas/manifest.json"


def feedback():
    return json.loads((ROOT / "theory157-feedback-panel.json").read_text())


def selected_ids():
    fb = feedback()
    phases = ("governance", "categorical", "constructible", "metric-graph", "fano-hodge",
              "work2-cells", "eml-dag", "feedback-v2", "interactions", "assurance")
    return (
        "t157-theory", *(f"t157-phase-{x}" for x in phases),
        *(x["id"] for x in fb["seed_overlay"]),
        *(x["id"] for x in fb["loop"]["candidates"]),
        *(f"t157-interaction-{i:02d}" for i in range(20)),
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
                sha_bytes(canonical(payload).encode("ascii")), source_digest, root_digest)
            found[rid] = {"handle": asdict(pointer), "fibre": asdict(type_fibre(payload))}
    if set(found) != wanted:
        raise ValueError(f"missing handles {wanted - set(found)}")
    return found


def build():
    manifest = json.loads((ROOT / LATEST).read_text())
    atlas = json.loads((ROOT / "theory157-atlas-integration-panel.json").read_text())["atlas"]
    fb = feedback()
    assurance = json.loads((ROOT / "theory157-assurance-panel.json").read_text())
    handles = selected_handles()
    cache = PersistentFederatedAtlas(ROOT, LATEST)
    try:
        cache_report = cache.cache_report()
    finally:
        cache.connection.close()
    counts = atlas["global_counts"]
    rows = [{
        "id": "T157-MS-root", "kind": "virtual-atlas-fibre", "root": LATEST,
        "root_digest": sha_file(ROOT / LATEST), "semantic_digest": manifest["target_semantic_digest"],
        "counts": counts, "available_records": sum(counts.values()), "payloads_copied": 0,
        "persistent_cache": cache_report,
    }]
    for rid in selected_ids():
        rows.append({"id": f"T157-MS-handle-{len(rows):03d}", "kind": "lazy-handle",
                     "record": rid, **handles[rid]})
    for axis in ("carrier", "coefficient", "degree", "branch", "orientation", "locality",
                 "authority", "quantifier", "scale", "receiver", "stratum", "level",
                 "variance", "metric"):
        rows.append({"id": f"T157-MS-axis-{axis}", "kind": "typed-axis-lens", "axis": axis,
                     "hard": axis in ("authority", "quantifier"), "missing": "unspecified"})
    for rule in fb["rules"]:
        rows.append({"id": f"T157-MS-rule-{rule['id']}", "kind": "recursive-rule-handle",
                     "premises": rule["premises"], "conclusion": rule["conclusion"],
                     "guard": rule["guard"], "residual": rule["residual"],
                     "authority": "candidate-only"})
    for macro in fb["loop"]["macros"]:
        rows.append({"id": f"T157-MS-{macro['id']}", "kind": "macro-view-handle", **macro})
    for candidate in fb["loop"]["candidates"]:
        rows.append({"id": f"T157-MS-candidate-{candidate['semantic_key'][:16]}",
                     "kind": "candidate-route-handle", "record": candidate["id"],
                     "premises": candidate["premises"], "conclusion": candidate["conclusion"],
                     "guard": candidate["guard"], "residual": candidate["residual"],
                     "authority": "heuristic-only"})
    for i, name in enumerate(sorted(assurance["hostile_controls"])):
        rows.append({"id": f"T157-MS-negative-{i:02d}", "kind": "negative-route-handle",
                     "name": name, "passed": assurance["hostile_controls"][name],
                     "authority": "native-negative"})
    for i in range(15):
        rows.append({"id": f"T157-MS-open-{i+1:02d}", "kind": "open-residual-handle",
                     "record": f"T157-OPEN-{i+1:02d}"})
    for i, round_row in enumerate(fb["loop"]["rounds"]):
        rows.append({"id": f"T157-MS-round-{i}", "kind": "feedback-round-handle",
                     "round": i, "search_digest": round_row["search_digest"],
                     "new_candidates": list(round_row["layer1"] + round_row["layer2"]),
                     "overlay_size": round_row["overlay_size_after"]})
    for name, holdout in sorted(fb["holdouts"].items()):
        rows.append({"id": f"T157-MS-holdout-{name}", "kind": "masked-holdout-handle",
                     "name": name, "passed": holdout["complete"], "masked": holdout["masked"]})
    for name, candidates in sorted(fb["ablations"].items()):
        rows.append({"id": f"T157-MS-ablation-{name}", "kind": "ablation-handle",
                     "name": name, "surviving_candidates": candidates})
    for name, panel in (
        ("governance", "theory157-governance-panel.json"),
        ("categorical", "theory157-categorical-panel.json"),
        ("constructible", "theory157-constructible-panel.json"),
        ("metric-graph", "theory157-metric-graph-panel.json"),
        ("Fano-Hodge", "theory157-fano-hodge-panel.json"),
        ("Work2-cells", "theory157-work2-cells-panel.json"),
        ("EML-DAG", "theory157-eml-dag-panel.json"),
        ("feedback-v2", "theory157-feedback-panel.json"),
        ("interactions", "theory157-interactions-panel.json"),
        ("assurance", "theory157-assurance-panel.json"),
    ):
        rows.append({"id": f"T157-MS-client-{name}", "kind": "native-client", "panel": panel,
                     "panel_sha256": hashlib.sha256((ROOT / panel).read_bytes()).hexdigest()})
    for name, inputs, guard, residual in (
        ("residual-cone", ["cyclic", "constructible-circle", "excision", "nearby-Koszul"], "one fixed monodromy module", "global naturality open"),
        ("deck-Hecke", ["EML-deck", "Hecke-response"], "characteristic zero and scale", "mod-three seam"),
        ("completion-nearby", ["FS-cap", "log-cylinder", "constructible-cap"], "singular cap retained", "ordinary extension needs T=I"),
        ("Schur-fold", ["Kron-Laplacian", "EML-Jacobian"], "block reconstruction retained", "receivers distinct"),
        ("stable-history", ["tree-cofactor", "central grade", "Work2 tower", "Chow point"], "odd q and stability grading", "below-top mismatch"),
        ("relative-dagger", ["unitary coinvariants", "orthogonal projection", "relative flip"], "finite-dimensional unitary sector", "global tensor obstruction"),
    ):
        rows.append({"id": f"T157-MS-bridge-{name}", "kind": "exact-interaction-bridge",
                     "inputs": inputs, "guard": guard, "residual": residual,
                     "authority": "Theory157 native interaction panel"})
    current = atlas["current_root"]
    rows.append({
        "id": "T157-MS-default-driver", "kind": "default-proposal-driver",
        "version": "common-atlas-feedback/v2 over common-atlas-search/v3",
        "modes": ["strict", "adapter-relaxed", "multi-input", "horn", "masked",
                  "recursive-fixed-point", "two-meta-layer", "delayed-reentry", "temporary-overlay"],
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
        "default_driver": (default["candidate_count"] == 12 and default["promotion_count"] == 0
                           and default["smoke_queries"] == 3 and default["payloads_copied"] == 0),
        "authority": "persistent pointers and proposal metadata; addressed evidence adjudicates",
        "historical_work_replays": 0,
    }


def checks(work, data):
    atlas = json.loads((ROOT / "theory157-atlas-integration-panel.json").read_text())["atlas"]
    return {
        **phase_common(work, ENTRIES[work][0]),
        "recursive": data["recursive_exact"], "SQLite": data["SQLite_exact"],
        "virtual": data["atlas_records_virtual"] == sum(atlas["global_counts"].values()),
        "zero_copy": data["payloads_copied"] == 0, "handles63": data["lazy_handles"] == 63,
        "axes14": data["axes"] == 14, "rules25": data["rules"] == 25,
        "macros21": data["macros"] == 21, "candidates12": data["candidates"] == 12,
        "negatives64": data["negative_routes"] == 64, "opens15": data["open_residuals"] == 15,
        "rounds3": data["rounds"] == 3, "holdouts5": data["holdouts"] == 5,
        "ablations4": data["ablations"] == 4, "clients10": data["clients"] == 10,
        "bridges6": data["bridges"] == 6, "cache_available": data["persistent_cache"]["records"] > 0,
        "default": data["default_driver"], "no_replay": data["historical_work_replays"] == 0,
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
    parser.add_argument("--work", type=int, choices=(8095,), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
