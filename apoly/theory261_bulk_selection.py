"""Fifth census tranche: freeze before review; read-only historical frame."""
from __future__ import annotations
import argparse
from collections import Counter, defaultdict
from datetime import datetime, timezone
import gzip
import json
from pathlib import Path
import sqlite3
import time
from theory257_adjudication import (ROOT, COLLECTIONS, ERAS, EXPECTED,
    SourceReader, canonical, digest, era, file_sha, install, json_data)

BASELINE = "0892c7c5d55f4c2e04677e3a7822fe7ebecee14d"
SEED = "Theory261-fifth-disjoint-stratified-source-adjudication-2026-09-25-v1"
MANIFEST = "adjudication/theory261/selection-manifest-v1.json"
RECORDS = "adjudication/theory261/selection-records-v1.jsonl.gz"
PRIOR = "adjudication/theory260/coverage-v1.json"


def choose(rows, quotas, excluded):
    buckets, seen, ids = defaultdict(list), set(), set()
    for row in rows:
        key = row["collection"], row["record_id"]
        if key in seen or row["record_id"] in ids:
            raise ValueError("sampling frame has duplicate global ID")
        seen.add(key); ids.add(row["record_id"])
        if key not in excluded:
            buckets[row["collection"], row["stratum"]].append(
                {**row, "selection_key": digest([SEED, *key])})
    if not excluded <= seen:
        raise ValueError("excluded operational IDs not contained in census")
    selected, strata = [], []
    for quota in quotas:
        key = quota["collection"], quota["era"]
        eligible = sorted(buckets[key], key=lambda r: (r["selection_key"], r["record_id"]))
        target = quota["selected"]
        if len(eligible) < target:
            raise ValueError("insufficient disjoint stratum capacity; allocation needs explicit review")
        chosen = eligible[:target]; selected.extend(chosen)
        strata.append({"collection": key[0], "era": key[1],
            "historical_population": quota["population"],
            "previously_selected": quota["population"] - len(eligible),
            "eligible_population": len(eligible), "selected": target,
            "conditional_inclusion_fraction": [target, len(eligible)],
            "selection_keys_digest": digest([r["selection_key"] for r in chosen])})
    return selected, strata


def exclusion():
    coverage = json.loads((ROOT / PRIOR).read_text())
    spec = coverage["combined_registry"]
    if file_sha(ROOT / spec["path"]) != spec["sha256"]:
        raise ValueError("prior operational registry pin differs")
    old = [json.loads(line) for line in gzip.open(ROOT / spec["path"], "rt")]
    excluded = {(r["collection"], r["id"]) for r in old}
    if len(excluded) != 111948 or len({r["id"] for r in old}) != len(old):
        raise ValueError("prior operational denominator/uniqueness differs")
    # Explicitly establish equivalence to ALL FOUR frozen selections, not merely
    # trust the registry's count or campaign labels.
    union = set(); pins = {PRIOR: file_sha(ROOT / PRIOR), spec["path"]: spec["sha256"]}
    for campaign, filename in ((257, "selected-records-v1.jsonl.gz"), (258, "selection-records-v1.jsonl.gz"), (259, "selection-records-v1.jsonl.gz"), (260, "selection-records-v1.jsonl.gz")):
        mp = f"adjudication/theory{campaign}/selection-manifest-v1.json"
        m = json.loads((ROOT / mp).read_text()); path = f"adjudication/theory{campaign}/{filename}"
        if file_sha(ROOT / path) != m["selected_records_sha256"]:
            raise ValueError("prior selection changed")
        pairs = {(r["collection"], r["record_id"]) for r in map(json.loads, gzip.open(ROOT / path, "rt"))}
        if len(pairs) != 27987 or pairs & union:
            raise ValueError("prior selections duplicate/overlap")
        union |= pairs; pins[mp] = file_sha(ROOT / mp); pins[path] = file_sha(ROOT / path)
    if union != excluded:
        raise ValueError("operational registry and prior selections disagree")
    return excluded, pins


def prepare(database):
    start = time.monotonic(); started = datetime.now(timezone.utc).isoformat()
    prior = json.loads((ROOT / "adjudication/theory257/selection-manifest-v1.json").read_text())
    excluded, exclusion_pins = exclusion()
    if file_sha(database) != prior["assistant_input"]["sha256"]:
        raise ValueError("historical census changed")
    con = sqlite3.connect(Path(database).resolve().as_uri() + "?mode=ro", uri=True)
    try:
        rows = [{"record_id": rid, "collection": c, "source_address": json.loads(s),
                 "stratum": era(json.loads(s)), "assistant_family_hint": f}
                for rid, c, s, f in con.execute("select doc_id,collection,source_json,family from docs")]
    finally: con.close()
    if Counter(r["collection"] for r in rows) != Counter(EXPECTED):
        raise ValueError("historical census collection denominator changed")
    if Counter((r["collection"],r["stratum"]) for r in rows) != Counter(
            {(q["collection"],q["era"]):q["population"] for q in prior["strata"]}):
        raise ValueError("historical strata changed")
    chosen, strata = choose(rows, prior["strata"], excluded)
    reader, sample = SourceReader(), []
    for row in sorted(chosen, key=lambda r:(r["source_address"]["path"],r["source_address"]["ordinal"],r["collection"])):
        payload, locator = reader.hydrate(row)
        sample.append({**row,"source_locator":locator,"payload":payload,"payload_sha256":digest(payload),
                       "preparation_status":"source-occurrence-verified-not-adjudicated"})
    if len(sample) != 27987 or any((r["collection"],r["record_id"]) in excluded for r in sample):
        raise ValueError("new sample count/disjointness failed")
    if any(file_sha(ROOT / p) != h for p,h in reader.pins.items()):
        raise ValueError("source changed during hydration")
    calibration = []
    for c in COLLECTIONS:
        for e in ERAS:
            bucket = sorted((r for r in sample if (r["collection"],r["stratum"])==(c,e)),
                            key=lambda r:digest([SEED,"calibration",r["record_id"]]))
            calibration.extend(r["record_id"] for r in bucket[:8])
    install(RECORDS,gzip.compress("".join(canonical(r)+"\n" for r in sample).encode(),mtime=0))
    manifest = {"schema":"Theory261-fifth-disjoint-stratified-frame-v1","baseline_commit":BASELINE,
        "historical_census_records":sum(EXPECTED.values()),"population_by_collection":EXPECTED,
        "eligible_records":len(rows)-len(excluded),"excluded_count":len(excluded),"exclusion_pins":exclusion_pins,
        "exclusion_equals_theory257_theory258_theory259_theory260_selections":True,"disjoint_from_all_theory260_operational_ids":True,
        "selection_seed":SEED,"selection_algorithm":"fresh SHA256-key order, conditional on all four prior tranches excluded; same 26 quotas",
        "sampling_interpretation":"conditional deterministic hash randomization; source families are not independent theorem samples",
        "strata":strata,"selected_count":len(sample),"selected_records":RECORDS,
        "selected_records_sha256":file_sha(ROOT/RECORDS),
        "sample_payloads_digest":digest([[r["collection"],r["record_id"],r["payload_sha256"]] for r in sample]),
        "calibration_ids":calibration,"calibration_status":"selected but not role-reviewed at freeze",
        "source_pins":reader.pins,"selection_code_pins":{p:file_sha(ROOT/p) for p in (
            "apoly/theory261_bulk_selection.py","apoly/theory257_adjudication.py")},
        "assistant_input":{"path":str(Path(database).resolve()),"sha256":file_sha(database),"role":"read-only historical selection frame"},
        "preparation_started_utc":started,"preparation_finished_utc":datetime.now(timezone.utc).isoformat(),
        "preparation_script_seconds":time.monotonic()-start,"global_frame_record_ids_unique":True,
        "mathematically_adjudicated_at_preparation":0,"automatic_promotions":0,
        "authority":"selection, exact source occurrence and bytes only"}
    install(MANIFEST,json_data(manifest))
    print(json.dumps({k:manifest[k] for k in ("selected_count","excluded_count","selected_records_sha256","preparation_script_seconds")},indent=2))


def selected():
    manifest=json.loads((ROOT/MANIFEST).read_text())
    if file_sha(ROOT/RECORDS)!=manifest["selected_records_sha256"]:raise ValueError("sample changed")
    return [json.loads(line) for line in gzip.open(ROOT/RECORDS,"rt")]


if __name__ == "__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--database",default=str(ROOT.parent/"wiring-assist/batch-006-search.sqlite"))
    prepare(parser.parse_args().database)


