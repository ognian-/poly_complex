"""Source-pinned, stratified adjudication frame for Theory257.

This module prepares a sample and verifies literal source occurrences. It does
not adjudicate mathematics, infer authority, or promote any record. Subsequent
review decisions must name their source-supported audit unit and applicability
check. All generated data live in poly_complex; assistant inputs are read-only.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from functools import lru_cache
import gzip
import hashlib
import json
import math
from pathlib import Path
import re
import sqlite3
import time

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "adjudication/theory257"
BASELINE = "2da70debef9814d6030cba9f100513092717a87b"
SEED = "Theory257-stratified-source-adjudication-2026-09-24-v1"
COLLECTIONS = ("edges", "higher_cells", "nodes", "proof_routes",
               "residual_signatures", "grammar", "coordinates")
EXPECTED = dict(zip(COLLECTIONS, (28537, 5699, 26808, 169017, 4996, 44321, 467)))
ERAS = ("canonical-base", "110-149", "150-199", "200-253")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=True)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def file_sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def install(relative, data):
    """Freeze generated artifacts. Different contents require a new filename."""
    path = ROOT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() != data:
        raise ValueError(f"append-only artifact collision: {relative}")
    if not path.exists():
        path.write_bytes(data)
    return path


def json_data(value):
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode()


def era(address):
    match = re.search(r"theory(\d+)", address["path"])
    if not match:
        return ERAS[0]
    number = int(match[1])
    return ERAS[1] if number < 150 else ERAS[2] if number < 200 else ERAS[3]


def apportion(counts, target):
    total = sum(counts.values())
    answer = {key: target * count // total for key, count in counts.items()}
    remainder = target - sum(answer.values())
    ranked = sorted(counts, key=lambda k: (-(target * counts[k] % total), k))
    for key in ranked[:remainder]:
        answer[key] += 1
    return answer


class SourceReader:
    def __init__(self, root=ROOT):
        self.root = Path(root)
        self.pins = {}

    @lru_cache(maxsize=64)
    def read(self, relative):
        path = (self.root / relative).resolve()
        if not path.is_relative_to(self.root.resolve()):
            raise ValueError("source escapes root")
        data = path.read_bytes()
        self.pins[relative] = hashlib.sha256(data).hexdigest()
        if relative.endswith(".jsonl"):
            return [json.loads(line) for line in data.splitlines() if line.strip()]
        return json.loads(data)

    @lru_cache(maxsize=16)
    def base_ids(self, relative, collection):
        data = self.read(relative)
        key = "productions" if collection == "grammar" else collection
        if key in data:
            rows = data[key]
        else:
            raise ValueError(f"missing collection {key} in {relative}")
        ids = {row["id"]: (index, row) for index, row in enumerate(rows)}
        if len(ids) != len(rows):
            raise ValueError("duplicate base source ID")
        return ids

    def hydrate(self, record):
        address = record["source_address"]
        relative = address["path"]
        data = self.read(relative)
        if self.pins[relative] != address["sha256"]:
            raise ValueError(f"source changed: {relative}")
        occurrence = address.get("occurrence", {})
        if "segment_line" in occurrence:
            line = occurrence["segment_line"]
            obj = data[line - 1]
            payload = obj.get("payload", obj)
            if "ordinal" in obj and obj["ordinal"] != address["ordinal"]:
                raise ValueError("source ordinal mismatch")
            locator = {"line": line, "json_pointer": "/payload" if "payload" in obj else ""}
        else:
            index, payload = self.base_ids(relative, record["collection"])[record["record_id"]]
            key = "productions" if record["collection"] == "grammar" else record["collection"]
            if index != address["ordinal"]:
                raise ValueError("base ordinal mismatch")
            locator = {"json_pointer": f"/{key}/{index}"}
        if payload.get("id") != record["record_id"]:
            raise ValueError("source ID mismatch")
        return payload, locator


def frame(database):
    connection = sqlite3.connect(Path(database).resolve().as_uri() + "?mode=ro", uri=True)
    strata = defaultdict(list)
    for identifier, collection, source, family in connection.execute(
            "select doc_id,collection,source_json,family from docs"):
        address = json.loads(source)
        row = {"record_id": identifier, "collection": collection,
               "source_address": address, "stratum": era(address),
               "assistant_family_hint": family}
        row["selection_key"] = digest([SEED, collection, identifier])
        strata[collection, row["stratum"]].append(row)
    connection.close()
    counts = Counter()
    for (collection, _), rows in strata.items():
        counts[collection] += len(rows)
    if dict(counts) != EXPECTED:
        raise ValueError(f"unexpected sampling frame: {dict(counts)}")
    selected, receipt = [], []
    for collection in COLLECTIONS:
        sizes = {epoch: len(strata[collection, epoch]) for epoch in ERAS
                 if strata[collection, epoch]}
        target = math.ceil(counts[collection] / 10)
        allocation = apportion(sizes, target)
        for epoch in sorted(sizes):
            rows = sorted(strata[collection, epoch], key=lambda x: x["selection_key"])
            chosen = rows[:allocation[epoch]]
            selected.extend(chosen)
            receipt.append({"collection": collection, "era": epoch,
                            "population": sizes[epoch], "selected": len(chosen),
                            "sampling_fraction": [len(chosen), sizes[epoch]],
                            "selection_keys_digest": digest([x["selection_key"] for x in chosen])})
    return selected, receipt


def prepare(database):
    started = time.time()
    rows, strata = frame(database)
    reader = SourceReader()
    sample = []
    schema_counts = Counter()
    unit_hints = Counter()
    for row in sorted(rows, key=lambda x: (x["source_address"]["path"],
                                           x["source_address"]["ordinal"])):
        payload, locator = reader.hydrate(row)
        schema = sorted(payload)
        sample.append({**row, "source_locator": locator, "payload": payload,
                       "payload_sha256": digest(payload),
                       "preparation_status": "source-occurrence-verified-not-adjudicated"})
        schema_counts[row["collection"], digest(schema)] += 1
        evidence = payload.get("evidence")
        if not isinstance(evidence, str):
            evidence = ""
        unit_hints[row["collection"], row["stratum"], evidence,
                   str(payload.get("output_sort", "")),
                   str(payload.get("status", payload.get("strength", "")))] += 1
    # This disjoint nested subset drives actual reading-cost calibration. It is
    # selected independently of source family or prospective mathematical yield.
    calibration = []
    for collection in COLLECTIONS:
        for epoch in ERAS:
            bucket = [r for r in sample if r["collection"] == collection and r["stratum"] == epoch]
            bucket.sort(key=lambda r: digest([SEED, "calibration", r["record_id"]]))
            calibration.extend(r["record_id"] for r in bucket[:8])
    raw = "".join(canonical(row) + "\n" for row in sample).encode()
    rel = "adjudication/theory257/selected-records-v1.jsonl.gz"
    install(rel, gzip.compress(raw, mtime=0))
    install("adjudication/theory257/unit-hints-v1.json", json_data([
        {"collection": k[0], "era": k[1], "evidence_hint": k[2],
         "output_sort": k[3], "source_status": k[4], "record_count": n,
         "authority": "unreviewed grouping hint"}
        for k, n in sorted(unit_hints.items(), key=lambda x: (-x[1], x[0]))]))
    manifest = {
        "schema": "Theory257-stratified-frame-v1", "baseline_commit": BASELINE,
        "historical_census_records": sum(EXPECTED.values()),
        "population_by_collection": EXPECTED,
        "selection_seed": SEED, "selection_algorithm": "SHA256-key order within collection/era; proportional largest remainders",
        "sampling_interpretation": "deterministic hash randomization, not independent theorem samples; shared-source correlation retained",
        "strata": strata, "selected_count": len(sample),
        "selected_records": rel, "selected_records_sha256": file_sha(ROOT / rel),
        "sample_payloads_digest": digest([[r["collection"], r["record_id"], r["payload_sha256"]] for r in sample]),
        "calibration_ids": calibration,
        "source_pins": reader.pins,
        "assistant_input": {"path": str(Path(database).resolve()), "sha256": file_sha(database),
                            "role": "selection frame; selected payloads independently hydrated from native sources"},
        "mathematically_adjudicated_at_preparation": 0,
        "automatic_promotions": 0,
    }
    install("adjudication/theory257/selection-manifest-v1.json", json_data(manifest))
    print(json.dumps({"selected": len(sample), "strata": len(strata),
                      "calibration": len(calibration), "source_files": len(reader.pins),
                      "unit_hints": len(unit_hints), "elapsed_seconds": time.time() - started,
                      "mathematically_adjudicated": 0}, indent=2))


def selected():
    path = OUT / "selected-records-v1.jsonl.gz"
    manifest = json.loads((OUT / "selection-manifest-v1.json").read_text())
    if file_sha(path) != manifest["selected_records_sha256"]:
        raise ValueError("selected source data changed")
    return [json.loads(line) for line in gzip.decompress(path.read_bytes()).splitlines()]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("command", choices=["prepare", "summary"])
    parser.add_argument("--database", default=str(ROOT.parent / "wiring-assist/batch-006-search.sqlite"))
    args = parser.parse_args()
    if args.command == "prepare":
        prepare(args.database)
    else:
        rows = selected()
        print(json.dumps({"selected": len(rows), "collections": dict(Counter(r["collection"] for r in rows))}, indent=2))
