#!/usr/bin/env python3
"""Current-root zero-copy multiscale adapter for Theory 151."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
import sqlite3

from federated_atlas import FederatedAtlas, pointer_dict
from theory151_common import ROOT, digest


STORE=ROOT/"theory151-multiscale-federation.jsonl"
LATEST="atlas-deltas/theory151/atlas/manifest.json"


def canonical(x):return json.dumps(x,sort_keys=True,separators=(",",":"))


def build():
    atlas=FederatedAtlas(ROOT,latest=LATEST)
    selected=("t151-result-03","t151-result-07","t151-result-10","t151-result-12","t151-result-16","t151-result-22","t151-result-25","t151-result-28","t151-result-29","T151-OPEN-03","T151-OPEN-04","T151-OPEN-06")
    rows=[{"id":"T151-MS-root","kind":"virtual-atlas-fibre","root":LATEST,"root_digest":atlas.root_digest,"counts":atlas.counts,"available_records":atlas.summary()["indexed_records"],"payloads_copied":0}]
    for rid in selected:rows.append({"id":f"T151-MS-handle-{len(rows):02d}","kind":"lazy-handle","handle":pointer_dict(atlas.handle(rid)),"fibre":asdict(atlas.fibre(rid))})
    rows.extend((
      {"id":"T151-MS-lens-square","kind":"lossless-adapter","dialect":"square-representation/v1","fields":["faithful-image","face-kernel","roundtrip-remainder"]},
      {"id":"T151-MS-lens-coefficient","kind":"lossless-adapter","dialect":"coefficient-localization/v1","fields":["Q","Z[1/7]","Z","cokernel"]},
      {"id":"T151-MS-lens-K2","kind":"lossless-adapter","dialect":"Cech-Gersten/v1","fields":["bidegree","totalizer","exactness"]},
      {"id":"T151-MS-lens-jet","kind":"lossless-adapter","dialect":"response-jet/v1","fields":["multidegree","branch-germ","ball"]},
      {"id":"T151-MS-composition","kind":"interaction-algebra","mode":"receiver-aware-relative-attachment","outcomes":["faithful","quotient","exact","cokernel"]},
    ))
    reflection=json.loads((ROOT/"theory151-interactions-panel.json").read_text())
    for i,r in enumerate(reflection["strict"]+reflection["relaxed"]):rows.append({"id":f"T151-MS-route-{i:02d}","kind":"proof-route-handle","route_digest":r["digest"],"status":r["status"],"guard_debt":r["guard_debt"]})
    for i,r in enumerate(reflection["negative_successors"]):rows.append({"id":f"T151-MS-negative-{i:02d}","kind":"negative-route-handle","name":r["name"],"witness":r["witness"],"successor":r["successor"]})
    for name,panel in (("two-log","theory151-two-log-panel.json"),("K2","theory151-K2-completion-panel.json"),("plane","theory151-plane-cycle-panel.json"),("jet","theory151-jet-panel.json"),("interaction","theory151-interactions-panel.json"),("assurance","theory151-assurance-panel.json")):
        rows.append({"id":f"T151-MS-client-{name}","kind":"native-client","panel":panel,"panel_sha256":hashlib.sha256((ROOT/panel).read_bytes()).hexdigest()})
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
    counts=dict(db.execute("SELECT kind,COUNT(*) FROM records GROUP BY kind"));total=db.execute("SELECT COUNT(*) FROM records").fetchone()[0];db.close();return {"records":total,"kind_counts":counts,"semantic_digest":digest(rows)}


def compute(write=False):
    if write:rows,manifest=write_store();rebuilt=reconstruct()
    else:
        rows=build();rebuilt=json.loads(json.dumps(rows));raw="".join(canonical({"ordinal":i,"payload":r})+"\n" for i,r in enumerate(rows));manifest={"path":STORE.name,"records":len(rows),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"semantic_digest":digest(rows)}
    sql=sqlite_report(rebuilt);root=rows[0]
    return {"manifest":manifest,"kind_counts":sql["kind_counts"],"recursive_exact":digest(rebuilt)==manifest["semantic_digest"],"SQLite_exact":sql["records"]==len(rows) and sql["semantic_digest"]==manifest["semantic_digest"],"atlas_records_virtual":root["available_records"],"payloads_copied":root["payloads_copied"],"lazy_handles":sql["kind_counts"].get("lazy-handle",0),"routes":sql["kind_counts"].get("proof-route-handle",0),"negative_routes":sql["kind_counts"].get("negative-route-handle",0),"clients":sql["kind_counts"].get("native-client",0),"lossless_adapters":sql["kind_counts"].get("lossless-adapter",0),"authority":"persistent pointer and adapter metadata; semantic authority remains in addressed evidence"}


if __name__=="__main__":print(json.dumps(compute(True),sort_keys=True,indent=2))
