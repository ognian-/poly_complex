#!/usr/bin/env python3
"""Digest-keyed disposable SQLite projection for the federated atlas.

The cache contains only metadata, typed coordinates, adjacency, tokens, and
content-addressed source pointers.  Canonical semantic payloads remain in the
append-only base/JSONL sources and are validated when loaded.
"""
from __future__ import annotations

import json
from pathlib import Path
import sqlite3
import tempfile
import time

from federated_atlas import FederatedAtlas, manifest_chain, sha_file


CACHE_SCHEMA = "persistent-federated-atlas/v1"


class PersistentFederatedAtlas(FederatedAtlas):
    def __init__(self, root: Path, latest: str, cache_dir: Path | None = None):
        started = time.perf_counter()
        self.root = Path(root)
        self.latest = latest
        self.chain, self.base_path = manifest_chain(self.root, latest)
        self.root_digest = sha_file(self.root / latest)
        directory = Path(cache_dir) if cache_dir else Path(tempfile.gettempdir()) / "poly-complex-atlas-cache"
        directory.mkdir(parents=True, exist_ok=True)
        self.cache_path = directory / f"atlas-{self.root_digest}-{CACHE_SCHEMA.rsplit('/', 1)[-1]}.sqlite"
        self.sources = self._source_map()
        latest_counts = self.chain[-1]["data"]["top_level_overlay"]["global_counts"]
        self.counts = {str(k): int(v) for k, v in latest_counts.items()}
        self.segment_rows = []
        self.cache_reused = False
        self.build_seconds = 0.0
        if self.cache_path.exists() and self._cache_valid():
            self.connection = sqlite3.connect(self.cache_path)
            self.cache_reused = True
            self.build_seconds = float(self._meta()["build_seconds"])
        else:
            self._build_cache()
            self.connection = sqlite3.connect(self.cache_path)
        self.open_seconds = time.perf_counter() - started

    def _source_map(self):
        out = {str(self.base_path.relative_to(self.root)): sha_file(self.base_path)}
        for manifest in self.chain:
            for item in manifest["data"]["deltas"].values():
                out[item["path"]] = item["file_sha256"]
        return out

    def _meta_from(self, connection):
        try:
            return dict(connection.execute("SELECT key,value FROM persistent_meta"))
        except sqlite3.DatabaseError:
            return {}

    def _meta(self):
        return self._meta_from(self.connection)

    def _cache_valid(self):
        connection = sqlite3.connect(self.cache_path)
        try:
            meta = self._meta_from(connection)
            count = connection.execute("SELECT COUNT(*) FROM records").fetchone()[0]
            roots = connection.execute("SELECT COUNT(DISTINCT root_digest),MIN(root_digest) FROM records").fetchone()
            return (
                meta.get("schema") == CACHE_SCHEMA
                and meta.get("root_digest") == self.root_digest
                and json.loads(meta.get("counts", "{}")) == self.counts
                and count == sum(self.counts.values())
                and roots == (1, self.root_digest)
            )
        except (sqlite3.DatabaseError, json.JSONDecodeError):
            return False
        finally:
            connection.close()

    def _build_cache(self):
        started = time.perf_counter()
        transient = FederatedAtlas(self.root, latest=self.latest)
        temporary = self.cache_path.with_suffix(".building.sqlite")
        if temporary.exists():
            temporary.unlink()
        transient.export_sqlite(temporary)
        transient.connection.close()
        elapsed = time.perf_counter() - started
        connection = sqlite3.connect(temporary)
        try:
            connection.execute("CREATE TABLE persistent_meta(key TEXT PRIMARY KEY,value TEXT NOT NULL)")
            rows = {
                "schema": CACHE_SCHEMA,
                "root_digest": self.root_digest,
                "latest": self.latest,
                "counts": json.dumps(self.counts, sort_keys=True, separators=(",", ":")),
                "sources": json.dumps(self.sources, sort_keys=True, separators=(",", ":")),
                "build_seconds": f"{elapsed:.9f}",
                "authority": "disposable-derived-index; canonical payloads remain JSONL/base",
            }
            connection.executemany("INSERT INTO persistent_meta VALUES (?,?)", rows.items())
            connection.commit()
        finally:
            connection.close()
        temporary.replace(self.cache_path)
        self.build_seconds = elapsed

    def cache_report(self):
        rows = self.connection.execute("SELECT COUNT(*),COUNT(DISTINCT id) FROM records").fetchone()
        return {
            "schema": CACHE_SCHEMA, "path": str(self.cache_path),
            "root_digest": self.root_digest, "reused": self.cache_reused,
            "build_seconds": self.build_seconds, "open_seconds": self.open_seconds,
            "records": rows[0], "unique_ids": rows[1], "counts": self.counts,
            "payloads_copied": 0, "authority": "JSONL/base content-addressed sources",
        }


__all__ = ["CACHE_SCHEMA", "PersistentFederatedAtlas"]
