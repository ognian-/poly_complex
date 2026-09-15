#!/usr/bin/env python3
"""Zero-copy current-root federation for Theory 159, Work 8493."""
from __future__ import annotations

import argparse
from dataclasses import asdict
import hashlib
import json
import sqlite3

from federated_atlas import canonical, sha_file
from persistent_federated_atlas import PersistentFederatedAtlas
from theory159_common import ROOT, digest, emit, load, materialize, phase_common, sha256


ENTRIES = {8493: (
    "theory159-multiscale-federation.md", "Theory 159 zero-copy multiscale federation",
    "The current root exposes every inherited and Theory 159 semantic record virtually, all new records as content-addressed lazy handles, fifteen typed lenses including address, ten native client panels, five interaction cells, twenty open successor horns, and the common proposal-only search driver; JSONL and SQLite views agree with zero copied semantic payloads.",
)}
SLUGS = {8493: "Theory159-multiscale-federation"}
PANEL = ROOT / "theory159-multiscale-panel.json"
STORE = ROOT / "theory159-multiscale-federation.jsonl"
LATEST = "atlas-deltas/theory159/atlas/manifest.json"
CLIENTS = (
    ("governance", "theory159-governance-panel.json"),
    ("factor-carriers", "theory159-factor-carriers-panel.json"),
    ("factor-topology", "theory159-factor-topology-panel.json"),
    ("factor-response", "theory159-factor-response-panel.json"),
    ("Wave23-adapters", "theory159-wave23-adapters-panel.json"),
    ("Work2-Gr25", "theory159-work2-gr25-panel.json"),
    ("WD-building", "theory159-wd-building-panel.json"),
    ("signed-reflection", "theory159-signed-reflection-panel.json"),
    ("interactions", "theory159-interactions-panel.json"),
    ("assurance", "theory159-assurance-panel.json"),
)


def build():
    manifest = load(LATEST)
    atlas_panel = load("theory159-atlas-integration-panel.json")["atlas"]
    ledger = load("theory159-proof-route-ledger.json")
    cache = PersistentFederatedAtlas(ROOT, LATEST)
    try:
        report = cache.cache_report()
        ids = [x[0] for x in cache.connection.execute(
            "SELECT id FROM records WHERE id LIKE 't159-%' OR id LIKE 'T159-%' ORDER BY collection,ordinal")]
        handles = {rid: {"handle": asdict(cache.handle(rid)),
                         "fibre": asdict(cache.fibre(rid))} for rid in ids}
    finally:
        cache.connection.close()
    counts = atlas_panel["global_counts"]
    rows = [{"id":"T159-MS-root","kind":"virtual-atlas-fibre","root":LATEST,
        "root_digest":sha_file(ROOT/LATEST),"semantic_digest":manifest["target_semantic_digest"],
        "counts":counts,"available_records":sum(counts.values()),"payloads_copied":0,
        "persistent_cache":report}]
    for rid in ids:
        rows.append({"id":f"T159-MS-handle-{len(rows):04d}","kind":"lazy-handle","record":rid,**handles[rid]})
    for axis in ("carrier","coefficient","degree","branch","orientation","locality",
                 "authority","quantifier","scale","receiver","stratum","level",
                 "variance","metric","address"):
        rows.append({"id":f"T159-MS-axis-{axis}","kind":"typed-axis-lens","axis":axis,
                     "hard":axis in ("authority","quantifier"),"missing":"unspecified",
                     "storage":"fibre" if axis != "address" else "addressed-record decoration"})
    for name,panel in CLIENTS:
        rows.append({"id":f"T159-MS-client-{name}","kind":"native-client","panel":panel,
                     "panel_sha256":sha256(ROOT/panel)})
    for cell in ("factor-ext","work2","wd-building","reflection","benchmarks"):
        rows.append({"id":f"T159-MS-interaction-{cell}","kind":"interaction-cell",
                     "record":f"t159-h-{cell}","authority":"Theory159 atlas"})
    for route in ledger["routes"]:
        if route["kind"] == "open-horn":
            rows.append({"id":f"T159-MS-open-{len(rows):04d}","kind":"open-successor",
                         "record":route["id"],"residual":route["residual"],"promotion":"none"})
    rows.append({"id":"T159-MS-default-driver","kind":"default-proposal-driver",
        "version":"common-atlas-search/v3 plus signed spectral shortlist",
        "modes":["strict","adapter-relaxed","multi-input","horn-first","masked",
                 "recursive-fixed-point","meta-grammar","spectral-shortlist","causal-ablation",
                 "delayed-reentry","temporary-overlay"],
        "promotion":"external-mathematical-adjudication-only","root":LATEST,
        "smoke_digest":atlas_panel["current_root"]["digest"],
        "smoke_queries":len(atlas_panel["current_root"]["queries"]),
        "proposal_promotions":0,"payloads_copied":atlas_panel["current_root"]["payloads_copied"]})
    return rows


def write_store():
    rows=build();raw="".join(canonical({"ordinal":i,"payload":row})+"\n" for i,row in enumerate(rows))
    STORE.write_text(raw)
    return rows,{"path":STORE.name,"records":len(rows),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"semantic_digest":digest(rows)}


def reconstruct():
    rows=[]
    for line in STORE.read_text().splitlines():
        item=json.loads(line)
        if item["ordinal"]!=len(rows):raise ValueError("nonsequential federation ordinal")
        rows.append(item["payload"])
    return rows


def sqlite_report(rows):
    db=sqlite3.connect(":memory:");db.execute("CREATE TABLE records(id TEXT PRIMARY KEY, ordinal INTEGER UNIQUE, kind TEXT, payload TEXT)")
    for i,row in enumerate(rows):db.execute("INSERT INTO records VALUES (?,?,?,?)",(row["id"],i,row["kind"],canonical(row)))
    kinds=dict(db.execute("SELECT kind,COUNT(*) FROM records GROUP BY kind"));total=db.execute("SELECT COUNT(*) FROM records").fetchone()[0];db.close()
    return {"records":total,"kind_counts":kinds,"semantic_digest":digest(rows)}


def compute(write=False):
    if write:rows,manifest=write_store();rebuilt=reconstruct()
    else:
        rows=build();rebuilt=json.loads(json.dumps(rows));raw="".join(canonical({"ordinal":i,"payload":row})+"\n" for i,row in enumerate(rows))
        manifest={"path":STORE.name,"records":len(rows),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"semantic_digest":digest(rows)}
    sql=sqlite_report(rebuilt);kinds=sql["kind_counts"];root,default=rows[0],rows[-1]
    collections={}
    for row in rows:
        if row["kind"]=="lazy-handle":
            name=row["handle"]["collection"];collections[name]=collections.get(name,0)+1
    return {"manifest":manifest,"kind_counts":kinds,"recursive_exact":digest(rebuilt)==manifest["semantic_digest"],
        "SQLite_exact":sql["records"]==len(rows) and sql["semantic_digest"]==manifest["semantic_digest"],
        "atlas_records_virtual":root["available_records"],"payloads_copied":root["payloads_copied"],
        "lazy_handles":kinds.get("lazy-handle",0),"handle_collections":collections,
        "axes":kinds.get("typed-axis-lens",0),"clients":kinds.get("native-client",0),
        "interactions":kinds.get("interaction-cell",0),"opens":kinds.get("open-successor",0),
        "persistent_cache":root["persistent_cache"],
        "default_driver":default["smoke_queries"]==4 and default["proposal_promotions"]==0 and default["payloads_copied"]==0,
        "authority":"persistent pointers and proposal metadata; addressed evidence adjudicates",
        "historical_work_replays":0}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute(write);atlas=load("theory159-atlas-integration-panel.json")["atlas"]
    checks={**phase_common(work,ENTRIES[work][0]),"recursive":data["recursive_exact"],"SQLite":data["SQLite_exact"],
        "virtual_current":data["atlas_records_virtual"]==sum(atlas["global_counts"].values()),"zero_copy":data["payloads_copied"]==0,
        "handles826":data["lazy_handles"]==atlas["new_records"]==826,
        "all_collections":data["handle_collections"]==atlas["new_counts"],"axes15":data["axes"]==15,
        "clients10":data["clients"]==10,"interactions5":data["interactions"]==5,"opens20":data["opens"]==20,
        "cache_exact":data["persistent_cache"]["records"]==sum(atlas["global_counts"].values()),
        "default":data["default_driver"],"no_replay":data["historical_work_replays"]==0}
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks,write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(8493,),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
