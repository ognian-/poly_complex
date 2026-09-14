#!/usr/bin/env python3
"""Current-root zero-copy multiscale adapter for Theory 150."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
import sqlite3

from federated_atlas import FederatedAtlas,pointer_dict
from theory150_common import ROOT,digest


STORE=ROOT/"theory150-multiscale-federation.jsonl"
LATEST="atlas-deltas/theory150/atlas/manifest.json"


def canonical(x):return json.dumps(x,sort_keys=True,separators=(",",":"))


def build():
    atlas=FederatedAtlas(ROOT,latest=LATEST)
    selected=("t150-result-03","t150-result-07","t150-result-10","t150-result-12",
              "t150-result-18","T150-OPEN-01","T150-OPEN-06","T150-OPEN-07")
    rows=[{"id":"T150-MS-root","kind":"virtual-atlas-fibre","root":LATEST,"root_digest":atlas.root_digest,
           "counts":atlas.counts,"available_records":atlas.summary()["indexed_records"],"payloads_copied":0}]
    for rid in selected:rows.append({"id":f"T150-MS-handle-{len(rows):02d}","kind":"lazy-handle",
       "handle":pointer_dict(atlas.handle(rid)),"fibre":asdict(atlas.fibre(rid))})
    rows.extend((
      {"id":"T150-MS-lens-fibre","kind":"lossless-adapter","dialect":"fibre/v2","fields":["view","tagged-remainder","roundtrip"]},
      {"id":"T150-MS-lens-residual","kind":"lossless-adapter","dialect":"residual/v3","fields":["observer","provenance","tagged-remainder"]},
      {"id":"T150-MS-composition","kind":"interaction-algebra","mode":"guarded-partial-linear","structural_boundary":["Copy","Erase"]},
    ))
    reflection=json.loads((ROOT/"theory150-reflection-panel.json").read_text())
    for i,r in enumerate(reflection["strict"]+reflection["relaxed"]):rows.append({"id":f"T150-MS-route-{i:02d}","kind":"proof-route-handle","route_digest":r["digest"],"status":r["status"],"guard_debt":r["guard_debt"]})
    for name,panel in (("bivariation","theory150-bivariation-panel.json"),("log","theory150-log-surface-panel.json"),
                       ("K2","theory150-K2-relative-panel.json"),("Smith","theory150-Smith-panel.json"),
                       ("interaction","theory150-interactions-panel.json"),("interval","theory150-interval-panel.json")):
        rows.append({"id":f"T150-MS-client-{name}","kind":"native-client","panel":panel,
                     "panel_sha256":hashlib.sha256((ROOT/panel).read_bytes()).hexdigest()})
    return rows


def write_store():
    rows=build();raw="".join(canonical({"ordinal":i,"payload":r})+"\n" for i,r in enumerate(rows));STORE.write_text(raw)
    return rows,{"path":STORE.name,"records":len(rows),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"semantic_digest":digest(rows)}


def reconstruct():
    rows=[]
    for line in STORE.read_text().splitlines():
        x=json.loads(line)
        if x["ordinal"]!=len(rows):raise ValueError("ordinal")
        rows.append(x["payload"])
    return rows


def sqlite_report(rows):
    db=sqlite3.connect(":memory:");db.execute("CREATE TABLE records(id TEXT PRIMARY KEY, ordinal INTEGER UNIQUE, kind TEXT, payload TEXT)")
    for i,r in enumerate(rows):db.execute("INSERT INTO records VALUES (?,?,?,?)",(r["id"],i,r["kind"],canonical(r)))
    counts=dict(db.execute("SELECT kind,COUNT(*) FROM records GROUP BY kind"));total=db.execute("SELECT COUNT(*) FROM records").fetchone()[0];db.close()
    return {"records":total,"kind_counts":counts,"semantic_digest":digest(rows)}


def compute(write=False):
    if write:rows,manifest=write_store();rebuilt=reconstruct()
    else:
        rows=build();rebuilt=json.loads(json.dumps(rows));raw="".join(canonical({"ordinal":i,"payload":r})+"\n" for i,r in enumerate(rows));manifest={"path":STORE.name,"records":len(rows),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"semantic_digest":digest(rows)}
    sql=sqlite_report(rebuilt);root=rows[0]
    return {"manifest":manifest,"kind_counts":sql["kind_counts"],"recursive_exact":digest(rebuilt)==manifest["semantic_digest"],
            "SQLite_exact":sql["records"]==len(rows) and sql["semantic_digest"]==manifest["semantic_digest"],
            "atlas_records_virtual":root["available_records"],"payloads_copied":root["payloads_copied"],
            "lazy_handles":sql["kind_counts"].get("lazy-handle",0),"routes":sql["kind_counts"].get("proof-route-handle",0),
            "clients":sql["kind_counts"].get("native-client",0),"lossless_adapters":sql["kind_counts"].get("lossless-adapter",0),
            "authority":"persistent pointer/adapter metadata; semantic authority remains in addressed evidence"}


if __name__=="__main__":print(json.dumps(compute(True),sort_keys=True,indent=2))
