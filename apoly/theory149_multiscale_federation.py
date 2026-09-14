#!/usr/bin/env python3
"""Persistent lazy bridge from the global atlas to the multiscale engine."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
from pathlib import Path
import sqlite3

from federated_atlas import FederatedAtlas, pointer_dict
from theory149_common import ROOT, serial
from typed_interactions import standard_calculus


STORE = ROOT / "theory149-multiscale-federation.jsonl"


def canonical(value):
    return json.dumps(serial(value), sort_keys=True, separators=(",", ":"))


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def build_records():
    atlas = FederatedAtlas(ROOT)
    calculus = standard_calculus()
    corpus = json.loads((ROOT / "theory149-proof-skeleton-corpus.json").read_text())
    selected = [
        atlas.by_name("FermatPrimitiveRank1860")[0],
        "T148-OPEN-03", "T148-OPEN-04", "T148-OPEN-09",
        atlas.ids("higher_cells", "t148-h-results-", limit=1)[0],
    ]
    rows = [{"id": "T149-MS-root", "kind": "virtual-atlas-fibre",
             "root_digest": atlas.root_digest, "counts": atlas.counts,
             "available_records": atlas.summary()["indexed_records"], "payloads_copied": 0}]
    for record_id in selected:
        rows.append({"id": f"T149-MS-handle-{len(rows):02d}", "kind": "lazy-handle",
                     "handle": pointer_dict(atlas.handle(record_id)),
                     "fibre": asdict(atlas.fibre(record_id))})
    for rule in calculus.rules.values():
        rows.append({"id": f"T149-MS-rule-{rule.name}", "kind": "interaction-rule",
                     "schema": asdict(rule)})
    for number, relation in enumerate(calculus.relations):
        rows.append({"id": f"T149-MS-relation-{number:02d}", "kind": "higher-interaction",
                     "relation": asdict(relation)})
    for number, skeleton in enumerate(corpus["skeletons"]):
        rows.append({"id": f"T149-MS-skeleton-{number:03d}", "kind": "proof-skeleton-handle",
                     "skeleton_digest": skeleton["digest"], "goal": skeleton["goal"]["sort"],
                     "guard_debt": skeleton["guard_debt"], "open_leaves": [x["sort"] for x in skeleton["open_leaves"]],
                     "authority": skeleton["authority"]})
    for name, panel in (("Fermat", "theory149-Fermat-family-panel.json"),
                        ("K2", "theory149-mixed-K2-panel.json"),
                        ("metric", "theory149-metric-algebraic-panel.json")):
        rows.append({"id": f"T149-MS-client-{name}", "kind": "native-client",
                     "panel": panel, "panel_sha256": hashlib.sha256((ROOT / panel).read_bytes()).hexdigest()})
    return rows


def write_store():
    rows = build_records()
    raw = "".join(canonical({"ordinal": i, "payload": row}) + "\n" for i, row in enumerate(rows))
    STORE.write_text(raw)
    return rows, {"path": STORE.name, "records": len(rows),
                  "file_sha256": hashlib.sha256(raw.encode()).hexdigest(),
                  "semantic_digest": digest(rows)}


def reconstruct(path=STORE):
    rows = []
    for line in Path(path).read_text().splitlines():
        wrapper = json.loads(line)
        if wrapper["ordinal"] != len(rows):
            raise ValueError("nonconsecutive multiscale ordinal")
        rows.append(wrapper["payload"])
    return rows


def sqlite_report(rows):
    database = sqlite3.connect(":memory:")
    database.execute("CREATE TABLE records(id TEXT PRIMARY KEY, ordinal INTEGER UNIQUE, kind TEXT, payload TEXT)")
    for ordinal, row in enumerate(rows):
        database.execute("INSERT INTO records VALUES (?,?,?,?)",
                         (row["id"], ordinal, row["kind"], canonical(row)))
    counts = dict(database.execute("SELECT kind,COUNT(*) FROM records GROUP BY kind"))
    total = database.execute("SELECT COUNT(*) FROM records").fetchone()[0]
    database.close()
    return {"records": total, "kind_counts": counts, "semantic_digest": digest(rows)}


def compute(write=False):
    if write:
        rows, manifest = write_store()
    else:
        rows = build_records()
        raw = "".join(canonical({"ordinal": i, "payload": row}) + "\n" for i, row in enumerate(rows))
        manifest = {"path": STORE.name, "records": len(rows),
                    "file_sha256": hashlib.sha256(raw.encode()).hexdigest(), "semantic_digest": digest(rows)}
    rebuilt = reconstruct() if write else json.loads(json.dumps(serial(rows)))
    sql = sqlite_report(rebuilt)
    root = rows[0]
    return {"manifest": manifest, "kind_counts": sql["kind_counts"],
            "recursive_exact": digest(rebuilt) == manifest["semantic_digest"],
            "SQLite_exact": sql["records"] == len(rows) and sql["semantic_digest"] == manifest["semantic_digest"],
            "atlas_records_virtual": root["available_records"], "payloads_copied": root["payloads_copied"],
            "lazy_handles": sql["kind_counts"].get("lazy-handle", 0),
            "interaction_rules": sql["kind_counts"].get("interaction-rule", 0),
            "higher_interactions": sql["kind_counts"].get("higher-interaction", 0),
            "proof_skeletons": sql["kind_counts"].get("proof-skeleton-handle", 0),
            "authority": "persistent adapter metadata; semantic authority remains in referenced evidence"}


if __name__ == "__main__":
    print(json.dumps(compute(write=True), sort_keys=True, indent=2))
