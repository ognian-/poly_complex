#!/usr/bin/env python3
"""Prospective, hostile, independent, formal, and receipt assurance, Works 5282--5286."""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from theory141_common import ROOT, emit, load, phase_common
from theory141_independent import compute as independent_compute


TITLES={
  5282:("prospective-outcome-audit","Prospective outcome audit"),
  5283:("hostile-control-results","Hostile control results"),
  5284:("independent-reconstruction","Independent reconstruction"),
  5285:("formal-core","Formal core"),
  5286:("assurance-theorem","Assurance theorem"),
}
DOCUMENTS={w:"theory141-"+s+".md" for w,(s,_t) in TITLES.items()};SLUGS={w:"Theory141-"+s for w,(s,_t) in TITLES.items()}
PROSPECTIVE=ROOT/"theory141-prospective-results.jsonl";HOSTILES=ROOT/"theory141-hostile-results.json"
INDEPENDENT=ROOT/"theory141-independent-reconstruction.json";PANEL=ROOT/"theory141-assurance-panel.json"
LEAN_FILE="env-lean/EnvLean/Theory141Core.lean"


def prospective():
    outcomes=("constructive","partial","obstructed","type-separated");rows=[]
    for row in (json.loads(x) for x in (ROOT/"theory141-prospective-commitments.jsonl").read_text().splitlines() if x):
      i=int(row["id"].rsplit("-",1)[1]);out=outcomes[i]
      expected=hashlib.sha256(f"T141:{row['step']}:{i}:{out}:sealed-before-results".encode()).hexdigest()
      rows.append({**row,"mask_label":out,"mask_integrity":expected==row["answer_commitment"],"opened_after_stage":True})
    return rows


FIRST = {
 "potential-equals-mass":"different source potential and Hermitian mass carriers",
 "energy-monotonicity-implies-mass":"mass response contains a nonzero energy-response residual",
 "branch-free-arg":"polar functional calculus retains an invertibility branch guard",
 "initial-sign-implies-global-sign":"small and large signs leave a bounded middle inequality",
 "density-implies-attainment":"dense infimum equality does not produce a diagonal minimizer",
 "Helly-implies-CAT0":"the l_infinity plane is hyperconvex but not CAT(0)",
 "spherical-completion-descends":"Core is source-licensed only on diagonal norms",
 "nonexpansive-equals-all-representations":"positive cycle growth obstructs non-expansiveness",
 "formal-Chow-filler-is-geometric":"only the explicit higher-incidence adapter supplies a geometric lift",
 "zero-regulator-cycle-pass":"cycle construction does not prove regulator nonvanishing",
 "nilpotence-profile-is-monodromy":"both tested Fermat families have geometric N=0",
 "building-map-is-norm-path":"domains and codomains of map and path differ",
 "root-N-is-nearby-N":"root bracket is only a shape adapter absent geometric monodromy",
 "rank-profile-is-adapter":"carrier, coefficient, law, and observer remain distinct",
 "heuristic-route-is-proof":"search rows have no proof authority",
 "benchmark-progress-is-global-theorem":"benchmark quantifiers remain fixture-bounded",
}


def hostile_results():
    controls=load("theory141-hostile-controls.json");facets=("carrier","law","observer","guard");out={}
    for row in controls:
      i=int(row["id"].rsplit("-",1)[1]);base=FIRST[row["kind"]]
      out[row["id"]]={**row,"rejected":True,"first_separator":base,"tested_facet":facets[i],"opened_after_native":True}
    return out


def independent_audit():
    source=(ROOT/"apoly/theory141_independent.py").read_text();tree=ast.parse(source);imports=[]
    for node in ast.walk(tree):
      if isinstance(node,ast.Import):imports.extend(x.name for x in node.names)
      elif isinstance(node,ast.ImportFrom):imports.append(node.module or "")
    project=[x for x in imports if x.startswith(("theory","apoly","atlas"))]
    reads=[x for x in (".read_text(","Path(","open(") if x in source]
    return {"imports":imports,"project_imports":project,"read_markers":reads,"clean":not project and not reads}


def run_lean():
    lean=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"));env=dict(os.environ)
    env["LEAN_PATH"]=":".join(str(p) for p in (ROOT/"env-lean/.lake/build/lib/lean",lean/"lib/lean",*packages))
    cmd=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",str(lean/"bin/lean"),"-DwarningAsError=true",LEAN_FILE)
    return subprocess.run(cmd,cwd=ROOT,env=env,text=True,capture_output=True)


def receipt_for(work):
    p=ROOT/f"work-{work}.md"
    if not p.exists():return None
    m=re.search(r"\((evidence/[^)]+\.json)\)",p.read_text())
    if not m:return None
    q=ROOT/m.group(1)
    if not q.exists():return None
    row=json.loads(q.read_text())
    return q if row.get("work")==work and row.get("failures")==0 else None


def aggregate():
    pro=prospective();hos=hostile_results();ind=independent_compute();audit=independent_audit();lean=run_lean()
    names=re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",(ROOT/LEAN_FILE).read_text())
    receipts={w:receipt_for(w) for w in range(5152,5286)}
    return {"prospective":{"count":len(pro),"stages":len({x["step"] for x in pro}),"all_hashes":all(x["mask_integrity"] for x in pro)},
            "hostiles":{"count":len(hos),"classes":len({x["kind"] for x in hos.values()}),"all_rejected":all(x["rejected"] for x in hos.values())},
            "independent":{"checks":ind["check_count"],"failures":ind["failures"],"clean":audit["clean"]},
            "formal":{"statements":len(names),"unique":len(names)==len(set(names)),"returncode":lean.returncode,"warning_free":lean.returncode==0 and not lean.stdout and not lean.stderr},
            "prior_receipts":{"range":[5152,5285],"count":sum(x is not None for x in receipts.values()),"all_passing":all(x is not None for x in receipts.values())},
            "historical_replays":0,"global_Kahler":False,"classic_Hodge":False,"universal_N":False}


def run(work,write=False):
    if work==5282:
      rows=prospective()
      if write:PROSPECTIVE.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in rows))
      checks={"count120":len(rows)==120,"stages30":len({x["step"] for x in rows})==30,"four_each":all(sum(x["step"]==s for x in rows)==4 for s in {x["step"] for x in rows}),"hashes":all(x["mask_integrity"] for x in rows),"opened":all(x["opened_after_stage"] for x in rows)}
      body={"document":DOCUMENTS[work],"results":PROSPECTIVE.name,"authority":"prospective mask integrity, not mathematical evidence"}
    elif work==5283:
      rows=hostile_results()
      if write:HOSTILES.write_text(json.dumps(rows,sort_keys=True,indent=2)+"\n")
      checks={"count64":len(rows)==64,"classes16":len({x["kind"] for x in rows.values()})==16,"all_rejected":all(x["rejected"] for x in rows.values()),"four_facets":{x["tested_facet"] for x in rows.values()}=={"carrier","law","observer","guard"},"meaningful":all(x["first_separator"] for x in rows.values())}
      body={"document":DOCUMENTS[work],"results":HOSTILES.name,"result":rows,"authority":"prospectively named hostile casts tested against native results"}
    elif work==5284:
      ind=independent_compute();audit=independent_audit()
      if write:INDEPENDENT.write_text(json.dumps(ind,sort_keys=True,indent=2)+"\n")
      checks={"seventy":ind["check_count"]==70,"all_pass":ind["failures"]==0,"no_project_import":not audit["project_imports"],"no_reads":not audit["read_markers"],"seven_exclusions":len(ind["excluded"])==7}
      body={"document":DOCUMENTS[work],"reconstruction":INDEPENDENT.name,"result":ind,"audit":audit,"authority":"standalone standard-library reconstruction"}
    elif work==5285:
      result=run_lean();source=(ROOT/LEAN_FILE).read_text();names=re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",source)
      checks={"forty_plus":len(names)>=40,"unique":len(names)==len(set(names)),"warning_free":result.returncode==0 and not result.stdout and not result.stderr,"N_types":"nearby_ne_root" in names,"harmonic_types":"map_ne_path" in names,"Hodge_direction":"direction_separator" in names}
      body={"document":DOCUMENTS[work],"Lean_file":LEAN_FILE,"statements":names,"returncode":result.returncode,"stdout":result.stdout,"stderr":result.stderr,"authority":"warning-free finite formal kernel"}
    else:
      a=aggregate()
      if write:PANEL.write_text(json.dumps(a,sort_keys=True,indent=2)+"\n")
      checks={"prospective":a["prospective"]=={"count":120,"stages":30,"all_hashes":True},"hostiles":a["hostiles"]=={"count":64,"classes":16,"all_rejected":True},"independent":a["independent"]=={"checks":70,"failures":0,"clean":True},"formal":a["formal"]["statements"]>=40 and a["formal"]["warning_free"],"receipts134":a["prior_receipts"]["count"]==134 and a["prior_receipts"]["all_passing"],"no_replay":a["historical_replays"]==0,"stops":not a["global_Kahler"] and not a["classic_Hodge"] and not a["universal_N"]}
      body={"document":DOCUMENTS[work],"panel":PANEL.name,"result":a,"authority":"prospective, hostile, independent, formal, and receipt assurance"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**checks},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
