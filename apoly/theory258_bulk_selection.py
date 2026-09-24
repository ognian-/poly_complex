"""Freeze a disjoint, source-pinned second historical probability tranche.

Selection and hydration only: no source predicate, adjudication, promotion or
mathematical checker runs until the complete sample and manifest exist.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import gzip
import json
from pathlib import Path
import sqlite3
import time

from theory257_adjudication import (
    ROOT, COLLECTIONS, ERAS, EXPECTED, SourceReader, canonical, digest, era,
    file_sha, install, json_data,
)

BASELINE = "dc82908204e6f6958f482cb10d36b84745a2721a"
SEED = "Theory258-disjoint-stratified-source-adjudication-2026-09-24-v1"
PRIOR_MANIFEST = "adjudication/theory257/selection-manifest-v1.json"
MANIFEST = "adjudication/theory258/selection-manifest-v1.json"
RECORDS = "adjudication/theory258/selection-records-v1.jsonl.gz"


def prior_selection():
    prior = json.loads((ROOT / PRIOR_MANIFEST).read_text())
    path = ROOT / prior["selected_records"]
    if file_sha(path) != prior["selected_records_sha256"]:
        raise ValueError("Theory257 sample pin mismatch")
    rows = [json.loads(line) for line in gzip.decompress(path.read_bytes()).splitlines()]
    keys = {(r["collection"], r["record_id"]) for r in rows}
    if len(keys) != len(rows) or len({r["record_id"] for r in rows}) != len(rows):
        raise ValueError("Theory257 global IDs are not unique")
    return prior, keys


def choose(rows, quotas, excluded):
    """Complete-record hash randomization conditional on the excluded tranche."""
    buckets = defaultdict(list)
    seen, ids = set(), set()
    for row in rows:
        key = row["collection"], row["record_id"]
        if key in seen or row["record_id"] in ids:
            raise ValueError("sampling frame has duplicate global ID")
        seen.add(key)
        ids.add(row["record_id"])
        if key not in excluded:
            copy = dict(row)
            copy["selection_key"] = digest([SEED, *key])
            buckets[row["collection"], row["stratum"]].append(copy)
    if not excluded <= seen:
        raise ValueError("excluded sample is not contained in the census")
    selected, receipt = [], []
    for quota in quotas:
        key = quota["collection"], quota["era"]
        eligible = sorted(buckets[key], key=lambda r: (r["selection_key"], r["record_id"]))
        target = quota["selected"]
        if len(eligible) < target:
            raise ValueError("insufficient disjoint stratum capacity")
        chosen = eligible[:target]
        selected.extend(chosen)
        receipt.append({"collection": key[0], "era": key[1],
                        "historical_population": quota["population"],
                        "previously_selected": quota["population"] - len(eligible),
                        "eligible_population": len(eligible), "selected": target,
                        "conditional_inclusion_fraction": [target, len(eligible)],
                        "selection_keys_digest": digest([r["selection_key"] for r in chosen])})
    return selected, receipt


def frame(database):
    prior, excluded = prior_selection()
    if file_sha(database) != prior["assistant_input"]["sha256"]:
        raise ValueError("historical B006 census changed")
    connection = sqlite3.connect(Path(database).resolve().as_uri() + "?mode=ro", uri=True)
    try:
        rows = [{"record_id": rid, "collection": collection,
                 "source_address": json.loads(source),
                 "stratum": era(json.loads(source)), "assistant_family_hint": family}
                for rid, collection, source, family in connection.execute(
                    "select doc_id,collection,source_json,family from docs")]
    finally:
        connection.close()
    counts = Counter(r["collection"] for r in rows)
    if dict(counts) != EXPECTED:
        raise ValueError("historical census denominator changed")
    actual_strata = Counter((r["collection"], r["stratum"]) for r in rows)
    if actual_strata != Counter({(q["collection"], q["era"]): q["population"]
                                for q in prior["strata"]}):
        raise ValueError("historical era strata changed")
    chosen, receipt = choose(rows, prior["strata"], excluded)
    return chosen, receipt, prior, excluded


def prepare(database):
    started = time.monotonic()
    rows, strata, prior, excluded = frame(database)
    reader = SourceReader()
    sample = []
    for row in sorted(rows, key=lambda r: (r["source_address"]["path"],
                                           r["source_address"]["ordinal"], r["collection"])):
        payload, locator = reader.hydrate(row)
        sample.append({**row, "source_locator": locator, "payload": payload,
                       "payload_sha256": digest(payload),
                       "preparation_status": "source-occurrence-verified-not-adjudicated"})
    for path, expected in reader.pins.items():
        if file_sha(ROOT / path) != expected:
            raise ValueError("native source changed during hydration")
    keys = {(r["collection"], r["record_id"]) for r in sample}
    if len(sample) != 27987 or len(keys) != len(sample) or keys & excluded:
        raise ValueError("sample disjointness/count failure")
    calibration = []
    for collection in COLLECTIONS:
        for epoch in ERAS:
            bucket = [r for r in sample if (r["collection"], r["stratum"]) == (collection, epoch)]
            bucket.sort(key=lambda r: digest([SEED, "calibration", r["record_id"]]))
            calibration.extend(r["record_id"] for r in bucket[:8])
    raw = "".join(canonical(row) + "\n" for row in sample).encode()
    install(RECORDS, gzip.compress(raw, mtime=0))
    source_code = ["apoly/theory258_bulk_selection.py", "apoly/theory257_adjudication.py"]
    manifest = {
        "schema": "Theory258-disjoint-stratified-frame-v1", "baseline_commit": BASELINE,
        "historical_census_records": sum(EXPECTED.values()), "population_by_collection": EXPECTED,
        "eligible_records": sum(EXPECTED.values()) - len(excluded),
        "selection_seed": SEED,
        "selection_algorithm": "SHA256-key order conditional on Theory257 exclusion; exact inherited collection/era quotas",
        "sampling_interpretation": "deterministic conditional hash randomization, not independent mathematical source families",
        "strata": strata, "selected_count": len(sample), "selected_records": RECORDS,
        "selected_records_sha256": file_sha(ROOT / RECORDS),
        "sample_payloads_digest": digest([[r["collection"], r["record_id"], r["payload_sha256"]] for r in sample]),
        "selection_code_pins": {p: file_sha(ROOT / p) for p in source_code},
        "excluded_selection": {"manifest": PRIOR_MANIFEST, "manifest_sha256": file_sha(ROOT / PRIOR_MANIFEST),
                               "records": prior["selected_records"], "sha256": prior["selected_records_sha256"],
                               "count": len(excluded), "key_kind": "collection + record_id; global ID uniqueness checked"},
        "global_frame_record_ids_unique": True, "disjoint_from_theory257": True,
        "calibration_ids": calibration, "calibration_status": "selected but unread at freeze",
        "source_pins": reader.pins,
        "assistant_input": {"path": str(Path(database).resolve()), "sha256": file_sha(database),
                            "role": "read-only selection frame; payloads hydrated from native occurrences"},
        "mathematically_adjudicated_at_preparation": 0, "automatic_promotions": 0,
        "authority": "frozen selection and byte provenance only",
    }
    install(MANIFEST, json_data(manifest))
    print(json.dumps({"selected": len(sample), "strata": len(strata), "calibration": len(calibration),
                      "source_files": len(reader.pins), "sample_sha256": manifest["selected_records_sha256"],
                      "elapsed_seconds": time.monotonic() - started, "mathematically_adjudicated": 0}, indent=2))


def selected():
    manifest = json.loads((ROOT / MANIFEST).read_text())
    path = ROOT / manifest["selected_records"]
    if file_sha(path) != manifest["selected_records_sha256"]:
        raise ValueError("Theory258 selected sample changed")
    return [json.loads(line) for line in gzip.decompress(path.read_bytes()).splitlines()]


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--database", default=str(ROOT.parent / "wiring-assist/batch-006-search.sqlite"))
    args = parser.parse_args()
    prepare(args.database)
