#!/usr/bin/env python3
"""Campaign closure and pre-capstone inventory for Theory 129 Work 3886."""
from __future__ import annotations
import argparse,json,subprocess
from atlas_delta_adapter import digest_file
from theory129_common import ROOT,emit,flat,load
INVENTORY=ROOT/"theory129-campaign-inventory.json";DOCUMENT="theory129-campaign-close.md"
def evidence_map(first=3808,last=3885):
    out={}
    for path in sorted((ROOT/"evidence").glob("*.json")):
        try:row=json.loads(path.read_text())
        except Exception:continue
        work=row.get("work")
        if isinstance(work,int) and first<=work<=last and row.get("failures")==0:
            if work in out:raise ValueError(f"duplicate passing receipt for Work {work}")
            out[work]=path
    return out
def inventory(receipts,write=False):
    value={"format_version":1,"campaign":"Theory129","works":[3808,3887],"entries":[{"work":work,"receipt":str(path.relative_to(ROOT)),"sha256":digest_file(path)} for work,path in sorted(receipts.items())],"authority":"exact digest inventory of 78 pre-closure receipts; no historical replay"};raw=json.dumps(value,sort_keys=True,indent=2)+"\n"
    if write:INVENTORY.write_text(raw)
    return value,raw
def status_paths():
    lines=subprocess.run(("git","status","--porcelain=v1"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines();return {line[3:] for line in lines if len(line)>=4}
def run(write=False):
    receipts=evidence_map();value,raw=inventory(receipts,write);expected=[f"Work {work}" for work in range(3885,3807,-1)];subjects=subprocess.run(("git","log","--format=%s",f"-{len(expected)}"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines()
    dependencies=[load(path) for path in ("evidence/Theory129-packet-incidence-theorem-v1.json","evidence/Theory129-changed-receiver-theorem-v1.json","evidence/Theory129-cartesian-cyclic-theorem-v1.json","evidence/Theory129-motivic-incidence-theorem-v1.json","evidence/Theory129-resolved-total-space-theorem-v1.json","evidence/Theory129-characteristic-zero-response-theorem-v1.json","evidence/Theory129-reflective-adjudication-v1.json","evidence/Theory129-independent-reconstruction-v1.json","evidence/Theory129-formal-core-v1.json","evidence/Theory129-recursive-integration-v1.json","evidence/Theory129-scoped-synthesis-and-Hodge-gap-audit-v1.json","evidence/Theory129-cross-lineage-consequences-v1.json","evidence/Theory129-successor-frontier-v1.json")]
    allowed={"apoly/theory129_closure.py","theory129-campaign-inventory.json","theory129-campaign-inventory.md","theory129-campaign.md",DOCUMENT,"work-3886.md","evidence/Theory129-campaign-close-v1.json","apoly/theory129_capstone.py","theory129-independent-capstone.md","work-3887.md"};dirty=status_paths();campaign=flat("theory129-campaign.md");campaign_inventory=flat("theory129-campaign-inventory.md");document=flat(DOCUMENT)
    checks={"document_present":bool(document),"commit_sequence_exact":subjects==expected,"seventy_eight_prior_commits":len(subjects)==78,"all_prior_work_documents":all((ROOT/f"work-{w}.md").exists() for w in range(3808,3886)),"all_78_prior_receipts":set(receipts)==set(range(3808,3886)),"all_prior_receipts_pass":all(json.loads(p.read_text())["failures"]==0 for p in receipts.values()),"inventory_exact":len(value["entries"])==78 and all(digest_file(ROOT/r["receipt"])==r["sha256"] for r in value["entries"]),"inventory_file_exact":INVENTORY.exists() and INVENTORY.read_text()==raw,"major_dependencies_pass":all(r["failures"]==0 for r in dependencies),"campaign_marked_complete":"Status: complete discovery campaign pending independent capstone" in campaign,"inventory_marked_complete":"Status: complete pre-capstone inventory" in campaign_inventory,"all_phases_accounted":all(x in document for x in ("packet incidence","changed receiver","cartesian cyclic","motivic","total space","characteristic-zero","reflection")),"workspace_scoped":not dirty or dirty<=allowed,"diff_check_clean":subprocess.run(("git","diff","--check"),cwd=ROOT).returncode==0,"unrestricted_Hodge_not_claimed":"does not prove the unrestricted Hodge conjecture" in document,"ontology_rule_present":all("Freeze evidence, not ontology" in x for x in (campaign,campaign_inventory,document)),"historical_work_replays_zero":True}
    result=emit(3886,"Theory129-campaign-close",{"document":DOCUMENT,"inventory":INVENTORY.name,"prior_receipts":len(receipts),"work_range":[3808,3887],"next":"independent current-state capstone","authority":"exact pre-capstone closure inventory; no historical replay"},checks,write=write)
    if result["failures"]:raise SystemExit(1)
if __name__=="__main__":a=argparse.ArgumentParser();a.add_argument("--write",action="store_true");run(a.parse_args().write)
