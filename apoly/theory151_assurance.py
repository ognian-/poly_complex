#!/usr/bin/env python3
"""Independent, formal, hostile, receipt, and scope assurance, Works 7057--7063."""
from __future__ import annotations

import argparse
import ast
import json
import os
from pathlib import Path
import re
import subprocess

from theory151_common import ASSIST, ROOT, digest, emit, materialize, phase_common, sha256
from theory151_independent import compute as independent_compute


ROWS=[
 ("independent-reconstruction","Theory 151 independent reconstruction","A read-free standard-library program reconstructs 65 finite claims and freshly invokes the standalone exact plane-lattice and 128-bit Arb-jet programs. It imports no project module and reads no campaign artifact."),
 ("warning-free-formal-kernel","Theory 151 warning-free formal kernel","A Lean module compiles with warnings treated as errors. It proves arithmetic, square-algebra, lattice-valuation, boundary, and multidegree shadows plus explicit scope separators; sourced geometric theorems remain outside its authority."),
 ("hostile-assurance","Theory 151 hostile assurance","Governance and all five mathematical clients contribute explicit hostile casts. Their aggregate rejects carrier, coefficient, exactness, branch, locality, and authority promotions."),
 ("prefix-receipt-assurance","Theory 151 prefix receipt assurance","Every completed Theory 151 Work before this receipt has exactly one sequential Work commit and a digest-valid zero-failure evidence record. No historical campaign is replayed."),
 ("source-authority-audit","Theory 151 source and authority audit","The septic monodromy sources, Sato K2 source, four new native programs, and six client panels are content-pinned. Source theorem, exact computation, rigorous ball result, adapter, heuristic candidate, and open transfer remain distinct."),
 ("benchmark-gap-ledger","Theory 151 benchmark gap ledger","The campaign closes the replacement-flow base Hessian, coefficient-plane saturation, native absolute K2 completion, and abstract polarized two-log clients. It leaves single-septic realization, modulus nontriviality, seven-adic cohomological closure, classic Hodge, and source/global Kähler claims open."),
 ("assurance-theorem","Theory 151 pre-integration assurance theorem","Sixty-five independent checks, warning-free Lean shadows, hostile controls, sequential receipts, source pins, and the gap ledger agree through Work 7062. All unsupported global promotions remain explicit residuals."),
]
ENTRIES={7057+i:(f"theory151-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={7057+i:f"Theory151-{s}" for i,(s,_,_) in enumerate(ROWS)}
INDEPENDENT=ROOT/"theory151-independent-reconstruction.json";FORMAL=ROOT/"theory151-formal-panel.json";PANEL=ROOT/"theory151-assurance-panel.json"
LEAN_FILE="env-lean/EnvLean/Theory151Core.lean"


def receipt(work):
    body=(ROOT/f"work-{work}.md").read_text();m=re.search(r"\((evidence/[^)]+\.json)\)",body)
    if not m:return None
    row=json.loads((ROOT/m.group(1)).read_text());copy=dict(row);expected=copy.get("archive_digest");copy["archive_digest"]=""
    return {"path":m.group(1),"work":row.get("work"),"failures":row.get("failures"),"digest_exact":expected==digest(copy)}


def chain(last):
    subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines();rows=[]
    for work in range(6902,last+1):
        r=receipt(work);n=subjects.count(f"Work {work}")
        rows.append({"work":work,"subjects":n,"receipt":r,"exact":n==1 and r is not None and r["work"]==work and r["failures"]==0 and r["digest_exact"]})
    return {"range":[6902,last],"count":len(rows),"all_exact":all(x["exact"] for x in rows),"rows":rows}


def independent_audit():
    source=(ROOT/"apoly/theory151_independent.py").read_text();tree=ast.parse(source);imports=[]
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
    return {"file":LEAN_FILE,"sha256":sha256(ROOT/LEAN_FILE),"returncode":run.returncode,"stdout":run.stdout,"stderr":run.stderr,"theorems":names,"theorem_count":len(names),"scope_count":sum(x.endswith("_scope_stop") for x in names),"warning_free":run.returncode==0 and not run.stdout and not run.stderr}


def hostiles():
    names=("theory151-governance-panel.json","theory151-two-log-panel.json","theory151-K2-completion-panel.json","theory151-plane-cycle-panel.json","theory151-jet-panel.json","theory151-interactions-panel.json")
    rows=[]
    for name in names:
        p=json.loads((ROOT/name).read_text());items=p.get("hostile_rejections",p.get("hostile",{}));items=list(items) if isinstance(items,dict) else items;rows.append({"panel":name,"count":len(items),"items":items})
    return {"phases":rows,"total":sum(x["count"] for x in rows),"all_nonzero":all(x["count"] for x in rows)}


def sources():
    paths=[ROOT/x for x in ("theory144-global-semistable-resolution.md","theory144-rank520-nearby-monodromy.md","apoly/theory151_plane_lattice.sage","apoly/theory151_superconnection_jet.sage","apoly/theory151_two_log.py","apoly/theory151_k2_completion.py")]
    paths.append(ASSIST/"sources/arxiv/2211.16109v4/source/240410_Higher_Chow_cycles_on_a_family_of_Kummer_surfaces.tex")
    return [{"path":str(x),"exists":x.exists(),"sha256":sha256(x) if x.exists() else None} for x in paths]


def gaps():
    return {"closed":["polar-repaired base Hessian","balanced plane coefficient saturation","native absolute K2 completion","abstract polarized two-log models"],
      "open":["single-family two-log septic","universal weak fan","native nonzero modulus class","seven-primary primitive cohomological closure","classic Hodge","source projected-normal Kähler flow","global Question 5.18"],
      "classic_Hodge":False,"categorical_Kahler_global":False}


def compute(last,fresh_independent=False,include_formal=True):
    ind=independent_compute() if fresh_independent else json.loads(INDEPENDENT.read_text())
    return {"chain":chain(last),"independent":ind,"independent_audit":independent_audit(),"formal":formal() if include_formal else None,"hostiles":hostiles(),"sources":sources(),"gaps":gaps(),"historical_work_replays":0}


def checks(work,data):
    base=phase_common(work,ENTRIES[work][0]);ind=data["independent"];form=data["formal"] or {"warning_free":False,"theorem_count":0,"scope_count":0}
    selected={
      7057:{"independent65":ind["check_count"]==65 and ind["failures"]==0,"read_free":data["independent_audit"]["clean"],"scope7":len(ind["excluded"])==7},
      7058:{"warning_free":form["warning_free"],"formal_substantial":form["theorem_count"]>=60,"scope12":form["scope_count"]>=12},
      7059:{"six_phases":len(data["hostiles"]["phases"])==6,"all_hostiles":data["hostiles"]["all_nonzero"],"hostile_total":data["hostiles"]["total"]>=35},
      7060:{"prefix_count":data["chain"]["count"]==158,"receipts_exact":data["chain"]["all_exact"]},
      7061:{"seven_sources":len(data["sources"])==7 and all(x["exists"] and x["sha256"] for x in data["sources"])},
      7062:{"four_closed":len(data["gaps"]["closed"])==4,"seven_open":len(data["gaps"]["open"])==7,"global_open":not data["gaps"]["classic_Hodge"] and not data["gaps"]["categorical_Kahler_global"]},
      7063:{"prefix_count":data["chain"]["count"]==161,"receipts_exact":data["chain"]["all_exact"],"independent":ind["failures"]==0,"formal":form["warning_free"],"hostiles":data["hostiles"]["all_nonzero"],"sources":all(x["exists"] and x["sha256"] for x in data["sources"]),"global_open":not data["gaps"]["classic_Hodge"] and not data["gaps"]["categorical_Kahler_global"],"no_replay":data["historical_work_replays"]==0},
    }[work]
    return {**base,**selected}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute(work-1,fresh_independent=(work==7057),include_formal=(work>=7058))
    if write and work==7057:INDEPENDENT.write_text(json.dumps(data["independent"],sort_keys=True,indent=2)+"\n")
    if write and work==7058:FORMAL.write_text(json.dumps(data["formal"],sort_keys=True,indent=2)+"\n")
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
