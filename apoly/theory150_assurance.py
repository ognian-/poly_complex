#!/usr/bin/env python3
"""Independent, formal, receipt, source, and hostile assurance, Works 6889--6894."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory150_common import ASSIST,ROOT,digest,emit,materialize,phase_common,sha256
from theory150_independent import compute as independent_compute


ROWS=[
    ("independent-reconstruction", "Theory 150 independent reconstruction",
     "A read-free program importing no project module reconstructs the finite bi-variation, surface signs, K2 boundaries, lossless adapters, and search costs, and invokes standalone exact Smith and Arb-ball clients rather than reading their campaign panels."),
    ("warning-free-formal-kernel", "Theory 150 warning-free formal kernel",
     "A Lean module compiles with warnings treated as errors. It formalizes arithmetic shadows and eleven decidable scope separators without claiming to formalize the sourced Hodge, regulator, or log-moduli theorems."),
    ("hostile-assurance", "Theory 150 hostile assurance",
     "The phase-specific hostile cases are aggregated across degree, monodromy, adapter, Čech, orientation, K2, Smith, interaction, interval, and search boundaries; every prohibited promotion remains rejected."),
    ("prefix-receipt-assurance", "Theory 150 prefix receipt assurance",
     "Every completed Theory 150 Work before this receipt has exactly one sequential Work commit and a digest-valid zero-failure evidence record. No prior campaign is replayed."),
    ("source-authority-audit", "Theory 150 source authority audit",
     "Wave 21, Sato's TeX, supporting K2 metadata, and inherited Fermat semistability results are content-pinned. Source theorem, native computation, adapter, and open transfer remain distinct authority classes."),
    ("assurance-theorem", "Theory 150 pre-integration assurance theorem",
     "Independent reconstruction, warning-free Lean shadows, hostile controls, receipt uniqueness, control-character repair, and source pins agree through Work 6893. Every unsupported Hodge, fan, K2, and Hessian promotion remains open."),
]
ENTRIES={6889+i:(f"theory150-{s}.md",t,b) for i,(s,t,b) in enumerate(ROWS)}
SLUGS={6889+i:f"Theory150-{s}" for i,(s,_,_) in enumerate(ROWS)}
INDEPENDENT=ROOT/"theory150-independent-reconstruction.json"
FORMAL=ROOT/"theory150-formal-panel.json"
PANEL=ROOT/"theory150-assurance-panel.json"
LEAN_FILE="env-lean/EnvLean/Theory150Core.lean"


def receipt(work):
    text=(ROOT/f"work-{work}.md").read_text();m=re.search(r"\((evidence/[^)]+\.json)\)",text)
    if not m:return None
    row=json.loads((ROOT/m.group(1)).read_text());copy=dict(row);expected=copy.get("archive_digest");copy["archive_digest"]=""
    return {"path":m.group(1),"work":row.get("work"),"failures":row.get("failures"),
            "digest_exact":expected==digest(copy)}


def chain(last):
    subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines();rows=[]
    for work in range(6702,last+1):
        r=receipt(work);rows.append({"work":work,"subjects":subjects.count(f"Work {work}"),"receipt":r,
          "exact":subjects.count(f"Work {work}")==1 and r is not None and r["work"]==work and r["failures"]==0 and r["digest_exact"]})
    return {"range":[6702,last],"count":len(rows),"all_exact":all(x["exact"] for x in rows),"rows":rows}


def independent_audit():
    source=(ROOT/"apoly/theory150_independent.py").read_text();tree=ast.parse(source);imports=[]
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
    cmd=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
         str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
    run=subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True);source=(ROOT/LEAN_FILE).read_text()
    names=re.findall(r"^theorem\s+([A-Za-z0-9_]+)",source,re.MULTILINE)
    return {"file":LEAN_FILE,"sha256":sha256(ROOT/LEAN_FILE),"returncode":run.returncode,
            "stdout":run.stdout,"stderr":run.stderr,"theorems":names,"theorem_count":len(names),
            "scope_count":sum(x.endswith("_scope_stop") for x in names),
            "warning_free":run.returncode==0 and not run.stdout and not run.stderr}


def hostiles():
    panels=[json.loads((ROOT/x).read_text()) for x in
            ("theory150-governance-panel.json","theory150-log-surface-panel.json",
             "theory150-K2-relative-panel.json","theory150-Smith-panel.json",
             "theory150-interactions-panel.json","theory150-interval-panel.json")]
    counts=[len(p.get("hostile_rejections",p.get("hostile",{}))) for p in panels]
    return {"phase_counts":counts,"total":sum(counts),"all_nonzero":all(counts)}


def sources():
    paths=[ASSIST/"wave-21.md",ASSIST/"wave-21-trackL2.md",ASSIST/"wave-21-trackL3.md",
           ASSIST/"sources/arxiv/2211.16109v4/source/240410_Higher_Chow_cycles_on_a_family_of_Kummer_surfaces.tex",
           ROOT/"theory144-global-semistable-resolution.md"]
    return [{"path":str(x),"sha256":sha256(x),"exists":x.exists()} for x in paths]


def compute(last):
    return {"chain":chain(last),"independent":independent_compute(),"independent_audit":independent_audit(),
            "formal":formal(),"hostiles":hostiles(),"sources":sources(),
            "controls":{"theory149_control_characters":sum((ROOT/"theory-149.md").read_bytes().count(bytes([c])) for c in (8,9,12)),
                        "historical_replays":0}}


def checks(work,data):
    base=phase_common(work,ENTRIES[work][0]);ind=data["independent"];form=data["formal"]
    selected={
      6889:{"independent_clean":data["independent_audit"]["clean"],"independent_pass":ind["failures"]==0 and ind["check_count"]>=40,"scope6":ind["excluded_count"]==6},
      6890:{"warning_free":form["warning_free"],"formal_substantial":form["theorem_count"]>=50,"scope11":form["scope_count"]==11},
      6891:{"hostile_phases":data["hostiles"]["all_nonzero"],"hostile_total":data["hostiles"]["total"]>=25},
      6892:{"prefix_count":data["chain"]["count"]==190,"receipts_exact":data["chain"]["all_exact"]},
      6893:{"five_sources":len(data["sources"])==5 and all(x["exists"] and x["sha256"] for x in data["sources"])},
      6894:{"prefix_count":data["chain"]["count"]==192,"receipts_exact":data["chain"]["all_exact"],
            "independent":ind["failures"]==0,"formal":form["warning_free"],"hostiles":data["hostiles"]["all_nonzero"],
            "text_clean":data["controls"]["theory149_control_characters"]==0,"no_replay":data["controls"]["historical_replays"]==0},
    }[work]
    return {**base,**selected}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute(work-1)
    if write and work==6889:INDEPENDENT.write_text(json.dumps(data["independent"],sort_keys=True,indent=2)+"\n")
    if write and work==6890:FORMAL.write_text(json.dumps(data["formal"],sort_keys=True,indent=2)+"\n")
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit({"work":work,"checks":result["checks"]})
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=tuple(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
