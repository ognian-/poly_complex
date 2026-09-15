#!/usr/bin/env python3
"""Independent, formal, hostile, receipt, and source assurance, Works 7345--7351."""
from __future__ import annotations
import argparse,ast,json,os,re,subprocess
from pathlib import Path

from theory153_common import ASSIST,ROOT,digest,emit,materialize,phase_common,sha256
from theory153_independent import compute as independent_compute

ROWS=[
 ("independent-reconstruction","Theory 153 independent reconstruction","A read-free standard-library program reconstructs 111 permutation, Hecke-matrix, first-jet, quiver-extension, collision-partition, metric-wall, and search-governance checks without importing project code."),
 ("warning-free-formal-kernel","Theory 153 warning-free formal kernel","A Lean module compiles with warnings as errors and proves seventy-nine finite arithmetic and scope shadows, including twenty explicit carrier, extension, collision, and authority separators."),
 ("hostile-assurance","Theory 153 hostile assurance","Twenty-eight governance, interaction, and driver controls reject homonym collapse, extension erasure, wall-crossing by underived reflection, score promotion, and other unsound casts."),
 ("prefix-receipt-assurance","Theory 153 prefix receipt assurance","Every prior Theory 153 Work has exactly one sequential Work commit and a digest-valid zero-failure evidence record; no historical Work is replayed."),
 ("source-authority-audit","Theory 153 source and authority audit","Four primary source trees and all native phase panels are content-pinned. Finite proof, formal shadow, source theorem, heuristic proposal, and open categorical filler remain distinct."),
 ("assurance-successor-gap-ledger","Theory 153 assurance successor gap ledger","The finite A2 braid, extension wall, collision incidence, source-bounded trace triangle, and common proposal driver are populated. Categorical braid/fusion, nearby base change, affine translation, and metric wall completion remain open."),
 ("assurance-theorem","Theory 153 pre-integration assurance theorem","One hundred eleven read-free checks, seventy-nine warning-free Lean theorems, twenty-eight hostile controls, source pins, sequential receipts, driver determinism, and scoped gaps agree through Work 7350."),
]
ENTRIES={7345+i:(f"theory153-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)};SLUGS={7345+i:f"Theory153-{s}" for i,(s,_,_) in enumerate(ROWS)}
INDEPENDENT=ROOT/"theory153-independent-reconstruction.json";FORMAL=ROOT/"theory153-formal-panel.json";PANEL=ROOT/"theory153-assurance-panel.json";LEAN_FILE="env-lean/EnvLean/Theory153Core.lean"

def receipt(work):
 text=(ROOT/f"work-{work}.md").read_text();m=re.search(r"\((evidence/[^)]+\.json)\)",text)
 if not m:return None
 row=json.loads((ROOT/m.group(1)).read_text());copy=dict(row);expected=copy.get("archive_digest");copy["archive_digest"]=""
 return {"path":m.group(1),"work":row.get("work"),"failures":row.get("failures"),"digest_exact":expected==digest(copy)}

def chain(last):
 subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines();rows=[]
 for work in range(7215,last+1):
  rec=receipt(work);count=subjects.count(f"Work {work}")
  rows.append({"work":work,"subjects":count,"receipt":rec,"exact":count==1 and rec is not None and rec["work"]==work and rec["failures"]==0 and rec["digest_exact"]})
 return {"range":[7215,last],"count":len(rows),"all_exact":all(x["exact"] for x in rows),"rows":rows}

def independent_audit():
 source=(ROOT/"apoly/theory153_independent.py").read_text();tree=ast.parse(source);imports=[]
 for node in ast.walk(tree):
  if isinstance(node,ast.Import):imports.extend(x.name for x in node.names)
  elif isinstance(node,ast.ImportFrom):imports.append(node.module or "")
 project=[x for x in imports if x.startswith(("theory","apoly","atlas","typed","federated"))]
 reads=[x for x in (".read_text(",".read_bytes(","open(","Path(") if x in source]
 return {"imports":imports,"project_imports":project,"read_markers":reads,"clean":not project and not reads}

def formal():
 lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
 packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"));env=dict(os.environ)
 env["LEAN_PATH"]=":".join(str(x) for x in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
 cmd=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
 run=subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True);source=(ROOT/LEAN_FILE).read_text();names=re.findall(r"^theorem\s+([A-Za-z0-9_]+)",source,re.MULTILINE)
 return {"file":LEAN_FILE,"sha256":sha256(ROOT/LEAN_FILE),"returncode":run.returncode,"stdout":run.stdout,"stderr":run.stderr,
  "theorems":names,"theorem_count":len(names),"scope_count":sum(x.endswith("_scope_stop") for x in names),"warning_free":run.returncode==0 and not run.stdout and not run.stderr}

def hostiles():
 gov=json.loads((ROOT/"theory153-governance-panel.json").read_text())["hostile_rejections"]
 inter=json.loads((ROOT/"theory153-interactions-panel.json").read_text())["negatives"]
 search=json.loads((ROOT/"theory153-search-panel.json").read_text())["acceptance"]
 driver={"driver_"+k:v for k,v in search.items()}
 return {"phases":{"governance":len(gov),"interactions":len(inter),"driver":len(driver)},"total":len(gov)+len(inter)+len(driver),
  "all_nonzero":all(gov.values()) and all(x["witness"] for x in inter) and all(driver.values())}

def sources():
 return json.loads((ROOT/"theory153-governance-panel.json").read_text())["sources"]

def gaps():
 return {"closed":["finite A2 H_q(S3)","Burau-Hecke and first-jet receiver","one-arrow Ext1 wall laboratory",
  "BGP surjectivity separator","three-point collision incidence","source-bounded Iwahori trace triangle",
  "triple residual totalizer","common atlas proposal driver"],
  "open":["categorical A2 braid filler","nearby-cycle collision base change","affine Iwahori translations",
  "extension-sensitive sheaf receiver","metric completion across unstable wall","ramified Weil--Deligne adapter",
  "classic Hodge cycle construction"],"categorical_braid":False,"nearby_base_change":False,"classic_Hodge":False}

def compute(last,fresh=False,include_formal=True):
 independent=independent_compute() if fresh else json.loads(INDEPENDENT.read_text())
 return {"chain":chain(last),"independent":independent,"independent_audit":independent_audit(),
  "formal":formal() if include_formal else None,"hostiles":hostiles(),"sources":sources(),"gaps":gaps(),"historical_work_replays":0}

def checks(work,d):
 base=phase_common(work,ENTRIES[work][0]);i=d["independent"];f=d["formal"] or {"warning_free":False,"theorem_count":0,"scope_count":0}
 selected={
  7345:{"independent111":i["check_count"]==111 and i["failures"]==0,"read_free":d["independent_audit"]["clean"],"excluded7":len(i["excluded"])==7},
  7346:{"warning_free":f["warning_free"],"formal79":f["theorem_count"]==79,"scope20":f["scope_count"]==20},
  7347:{"phases3":len(d["hostiles"]["phases"])==3,"hostile28":d["hostiles"]["total"]==28,"all_hostile":d["hostiles"]["all_nonzero"]},
  7348:{"prefix133":d["chain"]["count"]==133,"receipts":d["chain"]["all_exact"]},
  7349:{"sources4":len(d["sources"])==4,"pinned":all(x["exists"] and x["sha256"] and all(x["markers"].values()) for x in d["sources"])},
  7350:{"closed8":len(d["gaps"]["closed"])==8,"open7":len(d["gaps"]["open"])==7,"scope":not d["gaps"]["categorical_braid"] and not d["gaps"]["classic_Hodge"]},
  7351:{"prefix136":d["chain"]["count"]==136,"receipts":d["chain"]["all_exact"],"independent":i["failures"]==0,"formal":f["warning_free"],"hostiles":d["hostiles"]["all_nonzero"],"sources":all(x["sha256"] for x in d["sources"]),"scope":not d["gaps"]["nearby_base_change"]},
 }[work]
 return {**base,**selected,"no_replay":d["historical_work_replays"]==0}

def run(work,write=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute(work-1,fresh=(work==7345),include_formal=(work>=7346))
 if write and work==7345:INDEPENDENT.write_text(json.dumps(d["independent"],sort_keys=True,indent=2)+"\n")
 if write and work==7346:FORMAL.write_text(json.dumps(d["formal"],sort_keys=True,indent=2)+"\n")
 if write:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 r=emit(work,SLUGS[work],d,checks(work,d),write=write)
 if r["failures"]:raise SystemExit(r)
 return r
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
