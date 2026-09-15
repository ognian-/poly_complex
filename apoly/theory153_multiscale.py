#!/usr/bin/env python3
"""Current-root multiscale federation and default-driver smoke test."""
from __future__ import annotations
from dataclasses import asdict
import hashlib,json,sqlite3

from atlas_search_driver import AtlasSearchQuery,CommonAtlasSearchDriver
from federated_atlas import pointer_dict
from theory153_common import ROOT,digest

STORE=ROOT/"theory153-multiscale-federation.jsonl";LATEST="atlas-deltas/theory153/atlas/manifest.json"
SELECTED=tuple([f"t153-result-{i:02d}" for i in (0,1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,26,31)])

def canonical(x):return json.dumps(x,sort_keys=True,separators=(",",":"))

def build():
 driver=CommonAtlasSearchDriver(ROOT,LATEST,())
 try:
  atlas=driver.atlas
  smoke=driver.run(AtlasSearchQuery("current-root-triple",(("t153-result-03",),("t153-result-12",),("t153-result-20","t153-result-31")),("braid","extension","collision"),("Iwahori","wall","fusion"),max_inputs=3,external_checker="theory153_checker.triple"))
  rows=[{"id":"T153-MS-root","kind":"virtual-atlas-fibre","root":LATEST,"root_digest":atlas.root_digest,"counts":atlas.counts,"available_records":atlas.summary()["indexed_records"],"payloads_copied":0}]
  for rid in SELECTED:rows.append({"id":f"T153-MS-handle-{len(rows):02d}","kind":"lazy-handle","handle":pointer_dict(atlas.handle(rid)),"fibre":asdict(atlas.fibre(rid))})
  rows.extend((
   {"id":"T153-MS-lens-braid","kind":"lossless-adapter","dialect":"A2-braid/v1","fields":["word","permutation","pure-braid","orientation"]},
   {"id":"T153-MS-lens-Hecke","kind":"lossless-adapter","dialect":"Iwahori-Hecke/v1","fields":["level","q","basis","normalization","trace"]},
   {"id":"T153-MS-lens-extension","kind":"lossless-adapter","dialect":"extension-receiver/v1","fields":["Ext","splitting","kernel","cokernel","End","K0"]},
   {"id":"T153-MS-lens-collision","kind":"lossless-adapter","dialect":"collision-fusion/v1","fields":["partition","diagonal","normal","nearby","fusion"]},
   {"id":"T153-MS-lens-metric","kind":"lossless-adapter","dialect":"wall-metric/v1","fields":["lambda","condition","stable-open","completion"]},
   {"id":"T153-MS-lens-search","kind":"lossless-adapter","dialect":"AtlasSearchQuery/v1","fields":["channels","tokens","axes","debt","arity","checker"]},
   {"id":"T153-MS-lens-authority","kind":"lossless-adapter","dialect":"promotion-boundary/v1","fields":["authority","guard-debt","external-checker","residual"]},
   {"id":"T153-MS-default-driver","kind":"default-proposal-driver","modes":["strict","one-axis","two-axis","multi-input","higher-cell"],"promotion":"external-checker-only","smoke_digest":smoke["digest"],"smoke_complete":any(not x["missing"] for x in smoke["multi_input"]),"payloads_copied":smoke["payloads_copied"]},
  ))
  inter=json.loads((ROOT/"theory153-interactions-panel.json").read_text())
  for i,r in enumerate(inter["strict"]+inter["relaxed"]):rows.append({"id":f"T153-MS-route-{i:02d}","kind":"proof-route-handle","route_digest":r["digest"],"status":r["status"],"guard_debt":r["guard_debt"]})
  for i,r in enumerate(inter["negatives"]):rows.append({"id":f"T153-MS-negative-{i:02d}","kind":"negative-route-handle","name":r["name"],"witness":r["witness"],"successor":r["successor"]})
  search=json.loads((ROOT/"theory153-common-search-results.json").read_text())
  for i,q in enumerate(search["queries"]):rows.append({"id":f"T153-MS-query-{i:02d}","kind":"search-query-handle","name":q["query"]["name"],"digest":q["digest"],"checker":q["external_checker"]})
  for name,panel in (("governance","theory153-governance-panel.json"),("braid","theory153-braid-panel.json"),("extension","theory153-extension-panel.json"),("collision","theory153-collision-panel.json"),("search","theory153-search-panel.json"),("interactions","theory153-interactions-panel.json"),("assurance","theory153-assurance-panel.json")):
   rows.append({"id":f"T153-MS-client-{name}","kind":"native-client","panel":panel,"panel_sha256":hashlib.sha256((ROOT/panel).read_bytes()).hexdigest()})
  return rows,smoke
 finally:driver.atlas.connection.close()

def write_store():
 rows,smoke=build();raw="".join(canonical({"ordinal":i,"payload":r})+"\n" for i,r in enumerate(rows));STORE.write_text(raw)
 return rows,smoke,{"path":STORE.name,"records":len(rows),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"semantic_digest":digest(rows)}
def reconstruct():
 rows=[]
 for line in STORE.read_text().splitlines():
  item=json.loads(line)
  if item["ordinal"]!=len(rows):raise ValueError("ordinal")
  rows.append(item["payload"])
 return rows
def sqlite_report(rows):
 db=sqlite3.connect(":memory:");db.execute("CREATE TABLE records(id TEXT PRIMARY KEY,ordinal INTEGER UNIQUE,kind TEXT,payload TEXT)")
 for i,r in enumerate(rows):db.execute("INSERT INTO records VALUES (?,?,?,?)",(r["id"],i,r["kind"],canonical(r)))
 counts=dict(db.execute("SELECT kind,COUNT(*) FROM records GROUP BY kind"));total=db.execute("SELECT COUNT(*) FROM records").fetchone()[0];db.close();return {"records":total,"kind_counts":counts,"semantic_digest":digest(rows)}
def compute(write=False):
 if write:rows,smoke,manifest=write_store();rebuilt=reconstruct()
 else:
  rows,smoke=build();rebuilt=json.loads(json.dumps(rows));raw="".join(canonical({"ordinal":i,"payload":r})+"\n" for i,r in enumerate(rows));manifest={"path":STORE.name,"records":len(rows),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"semantic_digest":digest(rows)}
 sql=sqlite_report(rebuilt);root=rows[0]
 return {"manifest":manifest,"kind_counts":sql["kind_counts"],"recursive_exact":digest(rebuilt)==manifest["semantic_digest"],"SQLite_exact":sql["records"]==len(rows) and sql["semantic_digest"]==manifest["semantic_digest"],"atlas_records_virtual":root["available_records"],"payloads_copied":root["payloads_copied"],"lazy_handles":sql["kind_counts"].get("lazy-handle",0),"routes":sql["kind_counts"].get("proof-route-handle",0),"negative_routes":sql["kind_counts"].get("negative-route-handle",0),"queries":sql["kind_counts"].get("search-query-handle",0),"clients":sql["kind_counts"].get("native-client",0),"lossless_adapters":sql["kind_counts"].get("lossless-adapter",0),"default_driver":sql["kind_counts"].get("default-proposal-driver",0)==1 and any(not x["missing"] for x in smoke["multi_input"]),"smoke":smoke,"authority":"persistent pointers and proposal metadata; addressed evidence promotes"}
if __name__=="__main__":print(json.dumps(compute(True),sort_keys=True,indent=2))
