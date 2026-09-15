#!/usr/bin/env python3
"""Zero-copy current-root adapter for the Theory 152 Langlands continent."""
from __future__ import annotations

from dataclasses import asdict
import hashlib
import json
import sqlite3

from federated_atlas import FederatedAtlas, pointer_dict
from theory152_common import ROOT, digest


STORE = ROOT / "theory152-multiscale-federation.jsonl"
LATEST = "atlas-deltas/theory152/atlas/manifest.json"


def canonical(x): return json.dumps(x,sort_keys=True,separators=(",",":"))


def build():
    atlas=FederatedAtlas(ROOT,latest=LATEST)
    selected=("t152-result-00","t152-result-01","t152-result-02","t152-result-03",
              "t152-result-06","t152-result-08","t152-result-09","t152-result-14",
              "t152-result-16","t152-result-18","t152-result-19","t152-result-20",
              "t152-result-21","t152-result-22","t152-result-23","t152-result-24",
              "T152-OPEN-01","T152-OPEN-02","T152-OPEN-03","T152-OPEN-05")
    rows=[{"id":"T152-MS-root","kind":"virtual-atlas-fibre","root":LATEST,
           "root_digest":atlas.root_digest,"counts":atlas.counts,
           "available_records":atlas.summary()["indexed_records"],"payloads_copied":0}]
    for rid in selected:
        rows.append({"id":f"T152-MS-handle-{len(rows):02d}","kind":"lazy-handle",
                     "handle":pointer_dict(atlas.handle(rid)),"fibre":asdict(atlas.fibre(rid))})
    rows.extend((
      {"id":"T152-MS-lens-root","kind":"lossless-adapter","dialect":"root-datum/v1",
       "fields":["lattices","roots","coroots","isogeny","components","dual"]},
      {"id":"T152-MS-lens-Satake","kind":"lossless-adapter","dialect":"Satake-receiver/v1",
       "fields":["support","shift","twist","K0","representation","trace"]},
      {"id":"T152-MS-lens-Hecke","kind":"lossless-adapter","dialect":"symbolic-q-Hecke/v1",
       "fields":["q","Haar","T","Psi","C","Phi","vacuum"]},
      {"id":"T152-MS-lens-factorization","kind":"lossless-adapter","dialect":"BD-factorization/v1",
       "fields":["Ran-locus","collision","fusion","renormalization"]},
      {"id":"T152-MS-lens-fold","kind":"lossless-adapter","dialect":"graded-fibre-fold/v1",
       "fields":["indexed-fibres","total","boundary-residual","base-change-cells"]},
      {"id":"T152-MS-lens-authority","kind":"lossless-adapter","dialect":"Langlands-authority/v1",
       "fields":["scope","parameter-type","Frobenius","authority","guard-debt"]},
      {"id":"T152-MS-composition","kind":"interaction-algebra",
       "mode":"root-data-and-receiver-aware-factorization-fold",
       "outcomes":["lossless","graded-shadow","quotient","trace","spectrum","open"]},
    ))
    reflection=json.loads((ROOT/"theory152-interactions-panel.json").read_text())
    for i,row in enumerate(reflection["strict"]+reflection["relaxed"]):
        rows.append({"id":f"T152-MS-route-{i:02d}","kind":"proof-route-handle",
                     "route_digest":row["digest"],"status":row["status"],
                     "guard_debt":row["guard_debt"]})
    for i,row in enumerate(reflection["negative_successors"]):
        rows.append({"id":f"T152-MS-negative-{i:02d}","kind":"negative-route-handle",
                     "name":row["name"],"witness":row["witness"],"successor":row["successor"]})
    for name,panel in (("governance","theory152-governance-panel.json"),
                       ("root-data","theory152-root-data-panel.json"),
                       ("Satake","theory152-satake-panel.json"),
                       ("Hecke","theory152-hecke-panel.json"),
                       ("interactions","theory152-interactions-panel.json"),
                       ("assurance","theory152-assurance-panel.json")):
        rows.append({"id":f"T152-MS-client-{name}","kind":"native-client","panel":panel,
                     "panel_sha256":hashlib.sha256((ROOT/panel).read_bytes()).hexdigest()})
    return rows


def write_store():
    rows=build();raw="".join(canonical({"ordinal":i,"payload":row})+"\n" for i,row in enumerate(rows))
    STORE.write_text(raw)
    return rows,{"path":STORE.name,"records":len(rows),
                 "file_sha256":hashlib.sha256(raw.encode()).hexdigest(),
                 "semantic_digest":digest(rows)}


def reconstruct():
    rows=[]
    for line in STORE.read_text().splitlines():
        item=json.loads(line)
        if item["ordinal"]!=len(rows): raise ValueError("ordinal")
        rows.append(item["payload"])
    return rows


def sqlite_report(rows):
    db=sqlite3.connect(":memory:")
    db.execute("CREATE TABLE records(id TEXT PRIMARY KEY, ordinal INTEGER UNIQUE, kind TEXT, payload TEXT)")
    for i,row in enumerate(rows):
        db.execute("INSERT INTO records VALUES (?,?,?,?)",(row["id"],i,row["kind"],canonical(row)))
    counts=dict(db.execute("SELECT kind,COUNT(*) FROM records GROUP BY kind"))
    total=db.execute("SELECT COUNT(*) FROM records").fetchone()[0];db.close()
    return {"records":total,"kind_counts":counts,"semantic_digest":digest(rows)}


def compute(write=False):
    if write: rows,manifest=write_store(); rebuilt=reconstruct()
    else:
        rows=build();rebuilt=json.loads(json.dumps(rows));
        raw="".join(canonical({"ordinal":i,"payload":row})+"\n" for i,row in enumerate(rows))
        manifest={"path":STORE.name,"records":len(rows),
                  "file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"semantic_digest":digest(rows)}
    sql=sqlite_report(rebuilt);root=rows[0]
    return {"manifest":manifest,"kind_counts":sql["kind_counts"],
            "recursive_exact":digest(rebuilt)==manifest["semantic_digest"],
            "SQLite_exact":sql["records"]==len(rows) and sql["semantic_digest"]==manifest["semantic_digest"],
            "atlas_records_virtual":root["available_records"],"payloads_copied":root["payloads_copied"],
            "lazy_handles":sql["kind_counts"].get("lazy-handle",0),
            "routes":sql["kind_counts"].get("proof-route-handle",0),
            "negative_routes":sql["kind_counts"].get("negative-route-handle",0),
            "clients":sql["kind_counts"].get("native-client",0),
            "lossless_adapters":sql["kind_counts"].get("lossless-adapter",0),
            "authority":"persistent pointer and typed adapter metadata; semantic authority remains addressed"}


if __name__=="__main__": print(json.dumps(compute(True),sort_keys=True,indent=2))
