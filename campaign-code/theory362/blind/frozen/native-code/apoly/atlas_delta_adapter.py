#!/usr/bin/env python3
"""Content-addressed atlas delta and derived SQLite adapter."""
from __future__ import annotations

import hashlib
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes",
               "residual_signatures")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True)


def digest_value(value):
    return hashlib.sha256(canonical(value).encode("ascii")).hexdigest()


def digest_file(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load(path: str | Path):
    path = Path(path)
    if not path.is_absolute():
        path = ROOT / path
    return json.loads(path.read_text())


def write_bundle(parent_path: str, target_path: str, directory: str):
    parent, target = load(parent_path), load(target_path)
    target_dir = ROOT / directory
    target_dir.mkdir(parents=True, exist_ok=True)
    collection_meta, deltas = {}, {}
    for name in COLLECTIONS:
        prefix = len(parent[name])
        if target[name][:prefix] != parent[name]:
            raise ValueError(f"{name}: parent is not an exact prefix")
        rows = target[name][prefix:]
        path = target_dir / f"{name}.jsonl"
        raw = b"".join(
            (canonical({"collection": name, "ordinal": prefix + offset,
                        "payload": row}) + "\n").encode("ascii")
            for offset, row in enumerate(rows)
        )
        path.write_bytes(raw)
        relative = str(path.relative_to(ROOT))
        collection_meta[name] = {
            "parent_length": prefix, "delta_length": len(rows),
            "target_length": len(target[name]),
            "target_collection_digest": digest_value(target[name]),
        }
        deltas[name] = {"path": relative, "file_sha256": digest_file(path),
                        "record_count": len(rows)}
    overlay = {key: value for key, value in target.items()
               if key not in COLLECTIONS}
    manifest = {
        "format_version": 1,
        "parent": parent_path,
        "parent_file_sha256": digest_file(ROOT / parent_path),
        "target": target_path,
        "target_file_sha256": digest_file(ROOT / target_path),
        "target_semantic_digest": digest_value(target),
        "collections": collection_meta,
        "deltas": deltas,
        "top_level_overlay": overlay,
    }
    manifest_path = target_dir / "manifest.json"
    manifest_path.write_text(json.dumps(manifest, sort_keys=True, indent=2,
                                        ensure_ascii=True) + "\n")
    return manifest


def reconstruct(manifest_path: str | Path):
    manifest = load(manifest_path)
    if "parent_manifest" in manifest:
        parent_manifest = ROOT / manifest["parent_manifest"]
        if digest_file(parent_manifest) != manifest["parent_manifest_sha256"]:
            raise ValueError("parent manifest digest mismatch")
        parent = reconstruct(parent_manifest)
        if digest_value(parent) != manifest["parent_semantic_digest"]:
            raise ValueError("parent semantic digest mismatch")
    else:
        parent = load(manifest["parent"])
        if digest_file(ROOT / manifest["parent"]) != manifest["parent_file_sha256"]:
            raise ValueError("parent file digest mismatch")
    result = dict(manifest["top_level_overlay"])
    for name in COLLECTIONS:
        meta = manifest["collections"][name]
        rows = list(parent[name])
        if len(rows) != meta["parent_length"]:
            raise ValueError(f"{name}: parent length mismatch")
        delta_path = ROOT / manifest["deltas"][name]["path"]
        if digest_file(delta_path) != manifest["deltas"][name]["file_sha256"]:
            raise ValueError(f"{name}: delta digest mismatch")
        for line in delta_path.read_text().splitlines():
            record = json.loads(line)
            if record["collection"] != name or record["ordinal"] != len(rows):
                raise ValueError(f"{name}: nonconsecutive delta ordinal")
            rows.append(record["payload"])
        if len(rows) != meta["target_length"]:
            raise ValueError(f"{name}: target length mismatch")
        if digest_value(rows) != meta["target_collection_digest"]:
            raise ValueError(f"{name}: semantic digest mismatch")
        result[name] = rows
    if digest_value(result) != manifest["target_semantic_digest"]:
        raise ValueError("target semantic digest mismatch")
    return result


def populate_sqlite(connection: sqlite3.Connection, atlas: dict, schema: str):
    connection.executescript(schema)
    connection.execute("INSERT INTO atlas_meta VALUES (?, ?)",
                       ("semantic_digest", digest_value(atlas)))
    edge_ids = {row["id"] for row in atlas["edges"]}

    def payload(row):
        return canonical(row)

    def scalar(value):
        return value if value is None or isinstance(value, (str, int, float)) else canonical(value)

    for ordinal, row in enumerate(atlas["nodes"]):
        connection.execute(
            "INSERT INTO nodes VALUES (?,?,?,?,?,?,?)",
            (row["id"], ordinal, row.get("rank"), scalar(row.get("lineage")),
             scalar(row.get("status")), scalar(row.get("carrier")), payload(row)))
    for ordinal, row in enumerate(atlas["edges"]):
        connection.execute(
            "INSERT INTO edges VALUES (?,?,?,?,?,?,?,?,?,?)",
            (row["id"], ordinal, scalar(row.get("source")), scalar(row.get("target")),
             scalar(row.get("kind")), scalar(row.get("strength")),
             int(row["lossy"]) if "lossy" in row else None,
             int(row["open_frontier"]) if "open_frontier" in row else None,
             int(row["reflects"]) if "reflects" in row else None,
             payload(row)))
    for ordinal, row in enumerate(atlas["higher_cells"]):
        connection.execute(
            "INSERT INTO higher_cells VALUES (?,?,?,?,?,?)",
            (row["id"], ordinal, scalar(row.get("name")), row.get("rank"),
             scalar(row.get("status")), payload(row)))
        for position, target in enumerate(row.get("incidence", [])):
            connection.execute(
                "INSERT INTO incidence VALUES (?,?,?,?)",
                (row["id"], position, target, int(target in edge_ids)))
    for ordinal, row in enumerate(atlas["proof_routes"]):
        evidence = row.get("evidence")
        connection.execute(
            "INSERT INTO routes VALUES (?,?,?,?,?,?)",
            (row["id"], ordinal, scalar(row.get("role")), scalar(row.get("status")),
             evidence if isinstance(evidence, str) else None, payload(row)))
        for position, operation in enumerate(row.get("route", [])):
            connection.execute("INSERT INTO route_steps VALUES (?,?,?)",
                               (row["id"], position, scalar(operation)))
    for ordinal, row in enumerate(atlas["residual_signatures"]):
        connection.execute(
            "INSERT INTO residual_signatures VALUES (?,?,?,?,?,?,?)",
            (row["id"], ordinal, scalar(row.get("carrier")), scalar(row.get("observer")),
             scalar(row.get("kernel")), scalar(row.get("zero_means")), payload(row)))
    for collection in COLLECTIONS:
        for row in atlas[collection]:
            for position, guard in enumerate(row.get("guards", [])):
                connection.execute(
                    "INSERT INTO record_guards VALUES (?,?,?,?)",
                    (collection, row["id"], position, guard))
            evidence = row.get("evidence")
            values = evidence if isinstance(evidence, list) else (
                [evidence] if isinstance(evidence, str) else [])
            for position, path in enumerate(values):
                connection.execute(
                    "INSERT INTO record_evidence VALUES (?,?,?,?)",
                    (collection, row["id"], position, path))
    for ordinal, frontier in enumerate(atlas.get("global_frontiers", [])):
        connection.execute("INSERT INTO global_frontiers VALUES (?,?)",
                           (ordinal, frontier))
    connection.commit()


__all__ = ["COLLECTIONS", "canonical", "digest_file", "digest_value", "load",
           "populate_sqlite", "reconstruct", "write_bundle"]
