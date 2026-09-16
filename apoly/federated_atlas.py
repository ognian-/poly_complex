#!/usr/bin/env python3
"""Lazy, digest-checked federation over the append-only relation atlas.

Only identifiers, type summaries, adjacency, and source pointers are indexed.
Semantic payloads remain in the canonical base/JSONL segments and are loaded
on demand through a content-addressed handle.
"""
from __future__ import annotations

from dataclasses import dataclass, asdict
import hashlib
import json
import mmap
from pathlib import Path
import sqlite3
from typing import Iterator


COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def sha_bytes(raw):
    return hashlib.sha256(raw).hexdigest()


def sha_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as stream:
        for block in iter(lambda: stream.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


@dataclass(frozen=True)
class SourcePointer:
    collection: str
    ordinal: int
    record_id: str
    source: str
    offset: int
    length: int
    wrapper: str
    payload_digest: str
    source_digest: str
    root_digest: str


@dataclass(frozen=True)
class TypedFibre:
    carrier: str
    coefficient: str
    degree: str
    branch: str
    orientation: str
    locality: str
    scale: str
    receiver: str
    stratum: str
    level: str
    variance: str
    metric: str
    authority: str
    quantifier: str
    guards: tuple[str, ...]


def manifest_chain(root: Path, latest: str):
    latest_path = root / latest
    reverse = []
    seen = set()
    path = latest_path
    while True:
        relative = str(path.relative_to(root))
        if relative in seen:
            raise ValueError("manifest cycle")
        seen.add(relative)
        raw = path.read_bytes()
        data = json.loads(raw)
        reverse.append({"path": relative, "sha256": sha_bytes(raw), "data": data})
        if "parent_manifest" not in data:
            break
        parent = root / data["parent_manifest"]
        if sha_file(parent) != data["parent_manifest_sha256"]:
            raise ValueError(f"parent manifest digest mismatch at {relative}")
        path = parent
    chain = list(reversed(reverse))
    base_manifest = chain[0]["data"]
    base_path = root / base_manifest["parent"]
    if sha_file(base_path) != base_manifest["parent_file_sha256"]:
        raise ValueError("base atlas digest mismatch")
    return chain, base_path


def base_objects(path: Path, collection: str) -> Iterator[tuple[int, int, dict]]:
    """Yield byte offsets of objects in one top-level JSON array."""
    with open(path, "rb") as stream, mmap.mmap(stream.fileno(), 0, access=mmap.ACCESS_READ) as mm:
        marker = (json.dumps(collection) + ": [").encode()
        start = mm.find(marker)
        if start < 0:
            marker = (json.dumps(collection) + ":[").encode()
            start = mm.find(marker)
        if start < 0:
            raise ValueError(f"missing base collection {collection}")
        i = start + len(marker)
        size = len(mm)
        while i < size:
            while i < size and mm[i] in b" \t\r\n,":
                i += 1
            if i >= size or mm[i] == ord("]"):
                return
            if mm[i] != ord("{"):
                raise ValueError(f"expected object in {collection} at {i}")
            begin = i
            depth, quoted, escaped = 0, False, False
            while i < size:
                c = mm[i]
                if quoted:
                    if escaped:
                        escaped = False
                    elif c == ord("\\"):
                        escaped = True
                    elif c == ord('"'):
                        quoted = False
                else:
                    if c == ord('"'):
                        quoted = True
                    elif c in (ord("{"), ord("[")):
                        depth += 1
                    elif c in (ord("}"), ord("]")):
                        depth -= 1
                        if depth == 0:
                            i += 1
                            raw = mm[begin:i]
                            yield begin, len(raw), json.loads(raw)
                            break
                i += 1
            else:
                raise ValueError(f"unterminated object in {collection}")


def delta_objects(path: Path, collection: str) -> Iterator[tuple[int, int, int, dict]]:
    with open(path, "rb") as stream:
        while True:
            offset = stream.tell()
            line = stream.readline()
            if not line:
                return
            row = json.loads(line)
            if row["collection"] != collection:
                raise ValueError(f"collection mismatch in {path}")
            yield offset, len(line), row["ordinal"], row["payload"]


def type_fibre(payload):
    features = payload.get("features", [])
    guards = tuple(str(x) for x in payload.get("guards", []))
    fibre = payload.get("fiber", {}) if isinstance(payload.get("fiber"), dict) else {}
    joined = " ".join(map(str, features)).lower()
    return TypedFibre(
        carrier=str(fibre.get("carrier", payload.get("carrier", payload.get("lineage", "unspecified")))),
        coefficient=str(fibre.get("coefficient", "Q" if "rational" in joined else "unspecified")),
        degree=str(fibre.get("degree", payload.get("degree", payload.get("rank", "unspecified")))),
        branch=str(fibre.get("branch", "marked" if "branch" in joined else "none-recorded")),
        orientation=str(fibre.get("orientation", "retained" if "orientation" in joined else "unspecified")),
        locality=str(fibre.get("locality", payload.get("locality", "local" if any("local" in x.lower() for x in guards) else "unspecified"))),
        scale=str(fibre.get("scale", canonical(payload.get("scale", {})))),
        receiver=str(fibre.get("receiver", payload.get("receiver", "unspecified"))),
        stratum=str(fibre.get("stratum", payload.get("stratum", "unspecified"))),
        level=str(fibre.get("level", payload.get("level", "unspecified"))),
        variance=str(fibre.get("variance", payload.get("variance", "unspecified"))),
        metric=str(fibre.get("metric", payload.get("metric", "unspecified"))),
        authority=str(fibre.get("authority", payload.get("authority", payload.get("status", "unspecified")))),
        quantifier=str(fibre.get("quantifier", payload.get("quantifier", "scoped-record"))),
        guards=guards,
    )


SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE records(
 id TEXT PRIMARY KEY, collection TEXT NOT NULL, ordinal INTEGER NOT NULL,
 source TEXT NOT NULL, byte_offset INTEGER NOT NULL, byte_length INTEGER NOT NULL,
 wrapper TEXT NOT NULL, payload_digest TEXT NOT NULL, source_digest TEXT NOT NULL,
 root_digest TEXT NOT NULL, name TEXT, status TEXT, lineage TEXT, rank_value INTEGER,
 carrier TEXT, coefficient TEXT, degree_value TEXT, branch TEXT, orientation TEXT,
 locality TEXT, scale TEXT, receiver TEXT, stratum TEXT, level TEXT,
 variance TEXT, metric TEXT, authority TEXT, quantifier TEXT, guards_json TEXT,
 UNIQUE(collection,ordinal));
CREATE INDEX records_collection_ordinal ON records(collection,ordinal);
CREATE INDEX records_name ON records(name);
CREATE INDEX records_status ON records(status);
CREATE INDEX records_lineage ON records(lineage);
CREATE TABLE features(record_id TEXT, position INTEGER, token TEXT,
 PRIMARY KEY(record_id,position));
CREATE INDEX features_token ON features(token);
CREATE TABLE guards(record_id TEXT, position INTEGER, token TEXT,
 PRIMARY KEY(record_id,position));
CREATE INDEX guards_token ON guards(token);
CREATE TABLE endpoints(record_id TEXT PRIMARY KEY, source_id TEXT, target_id TEXT);
CREATE INDEX endpoints_source ON endpoints(source_id);
CREATE INDEX endpoints_target ON endpoints(target_id);
CREATE TABLE incidence(record_id TEXT, position INTEGER, target_id TEXT,
 PRIMARY KEY(record_id,position));
CREATE INDEX incidence_target ON incidence(target_id);
CREATE TABLE route_steps(record_id TEXT, position INTEGER, token TEXT,
 PRIMARY KEY(record_id,position));
CREATE INDEX route_token ON route_steps(token);
CREATE TABLE residuals(record_id TEXT PRIMARY KEY, observer TEXT, kernel TEXT, zero_means TEXT);
CREATE INDEX residual_observer ON residuals(observer);
"""


class FederatedAtlas:
    def __init__(self, root: Path, latest="atlas-deltas/theory148/atlas/manifest.json"):
        self.root = Path(root)
        self.latest = latest
        self.chain, self.base_path = manifest_chain(self.root, latest)
        self.root_digest = sha_file(self.root / latest)
        self.connection = sqlite3.connect(":memory:")
        self.connection.executescript(SCHEMA)
        self.sources = {}
        self.segment_rows = []
        self._build()

    def _insert(self, collection, ordinal, payload, source, offset, length, wrapper, source_digest):
        record_id = payload["id"]
        pdigest = sha_bytes(canonical(payload).encode("ascii"))
        fibre = type_fibre(payload)
        rank_value = payload.get("rank") if isinstance(payload.get("rank"), int) else None
        self.connection.execute(
            "INSERT INTO records VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
            (record_id, collection, ordinal, source, offset, length, wrapper, pdigest, source_digest,
             self.root_digest, payload.get("name"), payload.get("status"), str(payload.get("lineage", "")),
             rank_value, fibre.carrier, fibre.coefficient, fibre.degree, fibre.branch,
             fibre.orientation, fibre.locality, fibre.scale, fibre.receiver, fibre.stratum,
             fibre.level, fibre.variance, fibre.metric, fibre.authority, fibre.quantifier,
             canonical(fibre.guards)))
        for i, token in enumerate(payload.get("features", [])):
            self.connection.execute("INSERT INTO features VALUES (?,?,?)", (record_id, i, str(token)))
        for i, token in enumerate(payload.get("guards", [])):
            self.connection.execute("INSERT INTO guards VALUES (?,?,?)", (record_id, i, str(token)))
        if collection == "edges":
            self.connection.execute("INSERT INTO endpoints VALUES (?,?,?)",
                                    (record_id, str(payload.get("source", "")), str(payload.get("target", ""))))
        if collection == "higher_cells":
            for i, target in enumerate(payload.get("incidence", [])):
                self.connection.execute("INSERT INTO incidence VALUES (?,?,?)", (record_id, i, str(target)))
        if collection == "proof_routes":
            for i, token in enumerate(payload.get("route", [])):
                self.connection.execute("INSERT INTO route_steps VALUES (?,?,?)", (record_id, i, str(token)))
        if collection == "residual_signatures":
            self.connection.execute("INSERT INTO residuals VALUES (?,?,?,?)",
                (record_id, str(payload.get("observer", "")), str(payload.get("kernel", "")),
                 str(payload.get("zero_means", ""))))

    def _build(self):
        expected = {name: 0 for name in COLLECTIONS}
        base_digest = sha_file(self.base_path)
        base_relative = str(self.base_path.relative_to(self.root))
        self.sources[base_relative] = base_digest
        for collection in COLLECTIONS:
            count = 0
            for offset, length, payload in base_objects(self.base_path, collection):
                self._insert(collection, count, payload, base_relative, offset, length, "base", base_digest)
                count += 1
            expected[collection] = count
            self.segment_rows.append({"kind": "base", "collection": collection, "source": base_relative,
                                      "start": 0, "count": count, "sha256": base_digest})
        for manifest in self.chain:
            data = manifest["data"]
            for collection in COLLECTIONS:
                item = data["deltas"][collection]
                path = self.root / item["path"]
                source_digest = sha_file(path)
                if source_digest != item["file_sha256"]:
                    raise ValueError(f"delta digest mismatch {path}")
                self.sources[item["path"]] = source_digest
                start = expected[collection]
                count = 0
                for offset, length, ordinal, payload in delta_objects(path, collection):
                    if ordinal != expected[collection]:
                        raise ValueError(f"nonconsecutive ordinal {collection}:{ordinal}")
                    self._insert(collection, ordinal, payload, item["path"], offset, length,
                                 "jsonl", source_digest)
                    expected[collection] += 1
                    count += 1
                if count != item["record_count"] or count != data["collections"][collection]["delta_length"]:
                    raise ValueError(f"segment count mismatch {item['path']}")
                self.segment_rows.append({"kind": "delta", "collection": collection, "source": item["path"],
                                          "start": start, "count": count, "sha256": source_digest})
        latest_counts = self.chain[-1]["data"]["top_level_overlay"]["global_counts"]
        if expected != latest_counts:
            raise ValueError((expected, latest_counts))
        self.connection.commit()
        self.counts = expected

    def handle(self, record_id):
        row = self.connection.execute(
            "SELECT collection,ordinal,id,source,byte_offset,byte_length,wrapper,payload_digest,source_digest,root_digest "
            "FROM records WHERE id=?", (record_id,)).fetchone()
        if row is None:
            raise KeyError(record_id)
        return SourcePointer(*row)

    def load(self, pointer: SourcePointer):
        if pointer.root_digest != sha_file(self.root / self.latest):
            raise ValueError("stale root manifest")
        path = self.root / pointer.source
        if (self.sources.get(pointer.source) != pointer.source_digest
                or sha_file(path) != pointer.source_digest):
            raise ValueError("unvalidated source")
        with open(path, "rb") as stream:
            stream.seek(pointer.offset)
            raw = stream.read(pointer.length)
        payload = json.loads(raw)["payload"] if pointer.wrapper == "jsonl" else json.loads(raw)
        if payload["id"] != pointer.record_id or sha_bytes(canonical(payload).encode("ascii")) != pointer.payload_digest:
            raise ValueError("payload address mismatch")
        return payload

    def fibre(self, record_id):
        row = self.connection.execute(
            "SELECT carrier,coefficient,degree_value,branch,orientation,locality,scale,receiver,stratum,level,variance,metric,authority,quantifier,guards_json "
            "FROM records WHERE id=?", (record_id,)).fetchone()
        if row is None:
            raise KeyError(record_id)
        return TypedFibre(*row[:-1], tuple(json.loads(row[-1])))

    def ids(self, collection=None, prefix=None, status=None, limit=None):
        clauses, args = [], []
        if collection:
            clauses.append("collection=?"); args.append(collection)
        if prefix:
            clauses.append("id LIKE ?"); args.append(prefix + "%")
        if status:
            clauses.append("status=?"); args.append(status)
        sql = "SELECT id FROM records" + (" WHERE " + " AND ".join(clauses) if clauses else "") + " ORDER BY ordinal"
        if limit is not None:
            sql += " LIMIT ?"; args.append(limit)
        return [x[0] for x in self.connection.execute(sql, args)]

    def by_name(self, name):
        return [x[0] for x in self.connection.execute("SELECT id FROM records WHERE name=?", (name,))]

    def by_feature(self, token):
        return [x[0] for x in self.connection.execute(
            "SELECT record_id FROM features WHERE token=? ORDER BY record_id", (token,))]

    def routes_with(self, token):
        return [x[0] for x in self.connection.execute(
            "SELECT record_id FROM route_steps WHERE token=? ORDER BY record_id", (token,))]

    def adjacent(self, record_id):
        return sorted({x[0] for x in self.connection.execute(
            "SELECT record_id FROM endpoints WHERE source_id=? OR target_id=?", (record_id, record_id))})

    def incident_cells(self, edge_id):
        return [x[0] for x in self.connection.execute(
            "SELECT record_id FROM incidence WHERE target_id=? ORDER BY record_id", (edge_id,))]

    def residual_query(self, text):
        pattern = "%" + text + "%"
        return [x[0] for x in self.connection.execute(
            "SELECT record_id FROM residuals WHERE observer LIKE ? OR kernel LIKE ? OR zero_means LIKE ? ORDER BY record_id",
            (pattern, pattern, pattern))]

    def local_chart(self, seeds, hops=1):
        records, frontier = set(seeds), set(seeds)
        for _ in range(hops):
            edges = set()
            next_nodes = set()
            for seed in frontier:
                for edge in self.adjacent(seed):
                    edges.add(edge)
                    source, target = self.connection.execute(
                        "SELECT source_id,target_id FROM endpoints WHERE record_id=?", (edge,)).fetchone()
                    next_nodes.update((source, target))
            records.update(edges)
            next_nodes = {x for x in next_nodes if self.connection.execute(
                "SELECT 1 FROM records WHERE id=?", (x,)).fetchone()}
            records.update(next_nodes)
            frontier = next_nodes
        cells = set()
        for item in list(records):
            cells.update(self.incident_cells(item))
        records.update(cells)
        return sorted(records)

    def record_meta(self, record_id):
        row = self.connection.execute(
            "SELECT collection,ordinal,name,status,lineage,carrier,coefficient,degree_value,branch,"
            "orientation,locality,scale,receiver,stratum,level,variance,metric,authority,quantifier FROM records WHERE id=?", (record_id,)).fetchone()
        if row is None:
            raise KeyError(record_id)
        keys = ("collection", "ordinal", "name", "status", "lineage", "carrier", "coefficient",
                "degree", "branch", "orientation", "locality", "scale", "receiver", "stratum",
                "level", "variance", "metric", "authority", "quantifier")
        out = dict(zip(keys, row))
        # Residual payloads live in their own normalized table.  Earlier search
        # clients looked for these fields in ``records`` metadata and therefore
        # silently replaced exact residual semantics with a generic fallback.
        # Expose the normalized row without changing the persistent schema or
        # copying the canonical payload.
        residual = self.connection.execute(
            "SELECT observer,kernel,zero_means FROM residuals WHERE record_id=?",
            (record_id,),
        ).fetchone()
        if residual is not None:
            out.update(zip(("observer", "kernel", "zero_means"), residual))
            out["residual"] = residual[2]
        return out

    def export_sqlite(self, path: Path):
        """Write a disposable metadata projection; payload bytes remain external."""
        path = Path(path)
        if path.exists():
            path.unlink()
        target = sqlite3.connect(path)
        try:
            self.connection.backup(target)
        finally:
            target.close()
        return path

    def summary(self):
        rows = self.connection.execute("SELECT COUNT(*),COUNT(DISTINCT id) FROM records").fetchone()
        return {"root": self.latest, "root_digest": self.root_digest, "manifest_count": len(self.chain),
                "segment_count": len(self.segment_rows), "source_count": len(self.sources),
                "counts": self.counts, "indexed_records": rows[0], "unique_ids": rows[1],
                "semantic_payloads_copied": 0, "index_role": "pointers, types, adjacency, and tokens only"}


def pointer_dict(pointer):
    return asdict(pointer)


__all__ = ["COLLECTIONS", "SourcePointer", "TypedFibre", "FederatedAtlas", "manifest_chain",
           "base_objects", "delta_objects", "type_fibre", "pointer_dict", "canonical", "sha_file"]
