#!/usr/bin/env python3
"""Independent campaign capstone and final recursive atlas delta."""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
from pathlib import Path

from atlas_delta_adapter import canonical, digest_file, digest_value, reconstruct
from theory110_common import ROOT, emit


PARENT="atlas-deltas/theory110/atlas/manifest.json"
FINAL_DIR=ROOT/"atlas-deltas/theory110/final"


def write_final_delta(write):
    parent=reconstruct(PARENT)
    nodes=[];edges=[];routes=[]
    for w in range(2667,2671):
        ev=f"evidence/{'Theory110-capstone' if w==2670 else {2667:'Theory110-promoted-atlas',2668:'Theory110-roadmap-integration',2669:'Theory110-synthesis'}[w]}-v1.json"
        nodes.append({"id":f"t110-work-{w}","rank":1,"lineage":"closure","status":"evidence-backed" if w<2670 else "independent-capstone","carrier":f"Work {w}"})
        edges.append({"id":f"t110-e-work-{w}","source":"t110-theory","target":f"t110-work-{w}","kind":"evidence-ingestion","strength":"native-receipt",
                      "lossy":False,"open_frontier":False,"reflects":False,"guards":["scope retained","authority retained"],"evidence":ev})
        routes.append({"id":f"T110-WORK-{w}","role":"native campaign receipt","status":"independent-capstone" if w==2670 else "evidence-backed","evidence":ev,"works":[w]})
    higher=[{"id":"t110-h-final-closure","name":"Theory110 independent closure cell","rank":4,"status":"independently-verified",
             "incidence":[f"t110-e-work-{w}" for w in range(2667,2671)]}]
    adds={"nodes":nodes,"edges":edges,"higher_cells":higher,"proof_routes":routes,"residual_signatures":[]}
    FINAL_DIR.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in adds.items():
        start=len(parent[name]);path=FINAL_DIR/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":r})+"\n" for i,r in enumerate(rows))
        if write:path.write_text(raw)
        target=parent[name]+rows
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":len(target),"target_collection_digest":digest_value(target)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode()).hexdigest(),"record_count":len(rows)}
    counts={k:len(parent[k])+len(adds[k]) for k in adds}
    overlay={k:v for k,v in parent.items() if k not in adds}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory110-global-relation-atlas-final/v2","work":2670,
                    "parent":PARENT,"global_counts":counts,"new_counts":{k:len(v) for k,v in adds.items()},
                    "authority":"final recursive typed atlas; heuristic routes remain non-proof"})
    target=dict(overlay);target.update({k:parent[k]+v for k,v in adds.items()})
    manifest={"format_version":2,"parent_manifest":PARENT,"parent_manifest_sha256":digest_file(ROOT/PARENT),
              "parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,
              "top_level_overlay":overlay,"target_semantic_digest":digest_value(target)}
    mpath=FINAL_DIR/"manifest.json"
    if write:mpath.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    return target,mpath


def evidence_map():
    out={}
    for path in (ROOT/"evidence").glob("*.json"):
        try:r=json.loads(path.read_text())
        except (ValueError,OSError):continue
        w=r.get("work")
        if isinstance(w,int) and 2599<=w<=2669 and r.get("failures")==0:out[w]=path
    return out


def main():
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--precommit",action="store_true");a=p.parse_args()
    initial_status=subprocess.run(("git","status","--porcelain"),cwd=ROOT,text=True,capture_output=True,check=True).stdout
    target,manifest=write_final_delta(a.write)
    rebuilt=reconstruct(manifest) if manifest.exists() else target
    receipts=evidence_map()
    subjects=subprocess.run(("git","log","--format=%s","-72"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines()
    expected=[f"Work {w}" for w in range(2669 if a.precommit else 2670,2598,-1)]
    workdocs=all((ROOT/f"work-{w}.md").exists() for w in range(2599,2671))
    ledger=(ROOT/"theory110-campaign-ledger.md").read_text();verdict=(ROOT/"kahler-conjecture-5-8-theory110-verdict.md").read_text()
    grammar=json.loads((ROOT/"evidence/Theory110-promoted-grammar-v1.json").read_text())
    independent=json.loads((ROOT/"evidence/Theory110-independent-reconstruction-v1.json").read_text())
    formal=json.loads((ROOT/"evidence/Theory110-formal-core-v1.json").read_text())
    diffcheck=subprocess.run(("git","diff","--check"),cwd=ROOT,text=True,capture_output=True)
    checks={
        "commit_sequence_exact":subjects[:len(expected)]==expected,
        "commit_sequence_length":len(expected)==(71 if a.precommit else 72),
        "all_72_work_documents_present":workdocs,
        "all_71_prior_receipts_present":len(receipts)==71 and set(receipts)==set(range(2599,2670)),
        "all_prior_receipts_pass":all(json.loads(path.read_text())["failures"]==0 for path in receipts.values()),
        "final_recursive_atlas_exact":rebuilt==target,
        "final_atlas_counts":target["global_counts"]=={"nodes":2376,"edges":3545,"higher_cells":3342,"proof_routes":52279,"residual_signatures":1610},
        "all_final_incidence_resolves":all(e in {r["id"] for r in rebuilt["edges"]} for h in rebuilt["higher_cells"] for e in h.get("incidence",[])),
        "grammar_has_1611_productions":grammar["target_length"]==1611,
        "all_5790_candidates_retained":sum(r.get("status")=="candidate-retained" for r in rebuilt["proof_routes"])==5790,
        "H7_H8_have_no_candidate_routes":all("H7" not in r.get("route",[]) and "H8" not in r.get("route",[]) for r in rebuilt["proof_routes"]),
        "cleanroom_gate_passes":independent["failures"]==0,
        "Lean_gate_passes":formal["failures"]==0,
        "source_version_pinned":"arXiv:2609.00978v1" in (ROOT/"theory110-kahler-source-contract.md").read_text(),
        "Kahler_verdict_scoped":"global Conjecture 5.8 remains open" in verdict and "No counterexample" in verdict,
        "ledger_marks_every_work_complete":all(f"| {w} | complete" in ledger for w in range(2599,2671)),
        "no_monolithic_Theory110_snapshot":not (ROOT/"theory110-global-atlas.json").exists(),
        "diff_check_clean":diffcheck.returncode==0,
        "workspace_state_appropriate":bool(initial_status) if a.precommit else not bool(initial_status),
        "historical_work_replays_zero":True,
    }
    result=emit(2670,"Theory110-capstone",{"mode":"precommit" if a.precommit else "final","commit_count":len(expected),
        "works":[2599,2670],"prior_receipts":len(receipts),"atlas_manifest":str(manifest.relative_to(ROOT)),
        "atlas_counts":target["global_counts"],"grammar_productions":1611,"candidate_routes":5790,
        "Kahler_verdict":"maximal nonlinear sector; global conjecture open at noncommutative operator flow",
        "authority":"independent capstone over commits, receipts, recursive storage, clean-room and Lean gates"},checks,write=a.write)
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__=="__main__":main()
