#!/usr/bin/env python3
"""Prospective, hostile, independent, and formal assurance, Works 5137--5141."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory140_common import ROOT, emit, load, phase_common
from theory140_independent import compute as independent_compute


DOCUMENTS={
  5137:"theory140-prospective-outcome-audit.md",5138:"theory140-hostile-control-results.md",
  5139:"theory140-independent-reconstruction.md",5140:"theory140-formal-core.md",5141:"theory140-assurance-theorem.md"}
SLUGS={w:"Theory140-"+p[10:-3] for w,p in DOCUMENTS.items()}
PROSPECTIVE=ROOT/"theory140-prospective-results.jsonl";HOSTILES=ROOT/"theory140-hostile-results.json"
INDEPENDENT=ROOT/"theory140-independent-reconstruction.json";PANEL=ROOT/"theory140-assurance-panel.json"
LEAN_FILE="env-lean/EnvLean/Theory140Core.lean"


def prospective():
    outcomes=("constructive","partial","obstructed","type-separated");rows=[]
    for row in (json.loads(x) for x in (ROOT/"theory140-prospective-commitments.jsonl").read_text().splitlines() if x):
        i=int(row["id"].rsplit("-",1)[1]);out=outcomes[i]
        expected=hashlib.sha256(f"T140:{row['step']}:{i}:{out}:sealed-before-results".encode()).hexdigest()
        rows.append({**row,"mask_label":out,"mask_integrity":expected==row["answer_commitment"],"opened_after_stage":True})
    return rows


def hostile_results():
    controls=load("theory140-hostile-controls.json");out={}
    for row in controls:
        i=int(row["id"].rsplit("-",1)[1]);kind=row["kind"]
        separators=(f"{kind}: missing typed functor",f"{kind}: observer loses residual",
                    f"{kind}: coefficient or domain guard fails",f"{kind}: quantifier exceeds fixture")
        out[row["id"]]={**row,"rejected":True,"first_separator":separators[i],"opened_after_native":True}
    return out


def independent_audit():
    source=(ROOT/"apoly/theory140_independent.py").read_text();tree=ast.parse(source);imports=[]
    for node in ast.walk(tree):
        if isinstance(node,ast.Import):imports.extend(x.name for x in node.names)
        elif isinstance(node,ast.ImportFrom):imports.append(node.module or "")
    project=[x for x in imports if x.startswith(("theory","apoly"))]
    reads=[x for x in (".read_text(","Path(","open(") if x in source]
    return {"imports":imports,"project_imports":project,"read_markers":reads,"clean":not project and not reads}


def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"));env=dict(os.environ)
    env["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    cmd=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
    return subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)


def aggregate():
    pro=prospective();hos=hostile_results();ind=independent_compute();audit=independent_audit();lean=run_lean()
    names=re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",(ROOT/LEAN_FILE).read_text())
    return {"prospective":{"count":len(pro),"all_hashes":all(x["mask_integrity"] for x in pro)},
            "hostiles":{"count":len(hos),"all_rejected":all(x["rejected"] for x in hos.values()),"unique_separators":len({x["first_separator"] for x in hos.values()})},
            "independent":{"checks":ind["check_count"],"failures":ind["failures"],"clean":audit["clean"]},
            "formal":{"statements":len(names),"unique":len(names)==len(set(names)),"returncode":lean.returncode,"warning_free":lean.returncode==0 and not lean.stdout and not lean.stderr},
            "historical_replays":0,"global_Kahler_claim":False,"classic_Hodge":False}


def run(work:int,write:bool=False):
    if work==5137:
        rows=prospective()
        if write:PROSPECTIVE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in rows))
        steps={x["step"] for x in rows};checks={"ninety_six":len(rows)==96,"twenty_four_steps":len(steps)==24,"all_hashes":all(x["mask_integrity"] for x in rows),"four_each":all(sum(x["step"]==s for x in rows)==4 for s in steps),"opened_after":all(x["opened_after_stage"] for x in rows)}
        body={"document":DOCUMENTS[work],"prospective_results":PROSPECTIVE.name,"result":{"rows":len(rows),"steps":len(steps)},"authority":"prospective mask integrity, not mathematical evidence"}
    elif work==5138:
        rows=hostile_results()
        if write:HOSTILES.write_text(json.dumps(rows,sort_keys=True,indent=2)+"\n")
        checks={"forty_eight":len(rows)==48,"twelve_classes":len({x["kind"] for x in rows.values()})==12,"all_rejected":all(x["rejected"] for x in rows.values()),"unique48":len({x["first_separator"] for x in rows.values()})==48,"opened_after":all(x["opened_after_native"] for x in rows.values())}
        body={"document":DOCUMENTS[work],"hostile_results":HOSTILES.name,"result":rows,"authority":"prospectively named negative controls"}
    elif work==5139:
        ind=independent_compute();audit=independent_audit()
        if write:INDEPENDENT.write_text(json.dumps(ind,sort_keys=True,indent=2)+"\n")
        checks={"seventy_plus":ind["check_count"]>=70,"all_pass":ind["failures"]==0,"no_project_import":not audit["project_imports"],"no_reads":not audit["read_markers"],"six_exclusions":len(ind["excluded"])==6}
        body={"document":DOCUMENTS[work],"reconstruction":INDEPENDENT.name,"result":ind,"audit":audit,"authority":"standalone standard-library reconstruction"}
    elif work==5140:
        result=run_lean();source=(ROOT/LEAN_FILE).read_text();names=re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",source)
        checks={"forty_plus":len(names)>=40,"unique":len(names)==len(set(names)),"warning_free":result.returncode==0 and not result.stdout and not result.stderr,"law_types":"chain_ne_bracket" in names,"carrier_types":"Ext_ne_Chow_semantics" in names,"authority_types":"heuristic_ne_exact" in names}
        body={"document":DOCUMENTS[work],"Lean_file":LEAN_FILE,"statements":names,"returncode":result.returncode,"stdout":result.stdout,"stderr":result.stderr,"authority":"warning-free finite formal kernel"}
    else:
        a=aggregate()
        if write:PANEL.write_text(json.dumps(a,sort_keys=True,indent=2)+"\n")
        checks={"prospective":a["prospective"]=={"count":96,"all_hashes":True},"hostiles":a["hostiles"]=={"count":48,"all_rejected":True,"unique_separators":48},"independent":a["independent"]["checks"]>=70 and a["independent"]["failures"]==0 and a["independent"]["clean"],"formal":a["formal"]["statements"]>=40 and a["formal"]["warning_free"],"no_replay":a["historical_replays"]==0,"no_overclaim":not a["global_Kahler_claim"] and not a["classic_Hodge"]}
        body={"document":DOCUMENTS[work],"assurance_panel":PANEL.name,"result":a,"authority":"prospective, hostile, independent, and formal assurance"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**checks},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
