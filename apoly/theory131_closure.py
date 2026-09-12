#!/usr/bin/env python3
"""Campaign closure and pre-capstone inventory for Theory 131, Work 4046."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file
from theory131_common import ROOT, emit, flat, load


INVENTORY=ROOT/"theory131-campaign-inventory.json";DOCUMENT="theory131-campaign-close.md"


def evidence_map(first=3968,last=4045):
    result={}
    for path in sorted((ROOT/"evidence").glob("*.json")):
        try:row=json.loads(path.read_text())
        except Exception:continue
        work=row.get("work")
        if isinstance(work,int) and first<=work<=last and row.get("failures")==0:
            if work in result:raise ValueError(f"duplicate passing receipt for Work {work}")
            result[work]=path
    return result


def inventory(receipts,write=False):
    value={"format_version":1,"campaign":"Theory131","works":[3968,4047],
           "entries":[{"work":work,"receipt":str(path.relative_to(ROOT)),"sha256":digest_file(path)} for work,path in sorted(receipts.items())],
           "authority":"exact digest inventory of 78 pre-closure receipts; no historical replay"}
    raw=json.dumps(value,sort_keys=True,indent=2)+"\n"
    if write:INVENTORY.write_text(raw)
    return value,raw


def status_paths():
    lines=subprocess.run(("git","status","--porcelain=v1"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines()
    return {line[3:] for line in lines if len(line)>=4}


def run(write=False):
    receipts=evidence_map();value,raw=inventory(receipts,write)
    expected=[f"Work {work}" for work in range(4045,3967,-1)]
    subjects=subprocess.run(("git","log","--format=%s",f"-{len(expected)}"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines()
    dependencies=[load(path) for path in (
        "evidence/Theory131-semiregularity-residual21-theorem-v1.json",
        "evidence/Theory131-matching-Chow-regulator-theorem-v1.json",
        "evidence/Theory131-marked-period-theorem-v1.json",
        "evidence/Theory131-toric-multiV-theorem-v1.json",
        "evidence/Theory131-tropical-Catalan-transport-theorem-v1.json",
        "evidence/Theory131-reflection-frontier-theorem-v1.json",
        "evidence/Theory131-independent-reconstruction-v1.json",
        "evidence/Theory131-formal-hostile-assurance-v1.json",
        "evidence/Theory131-recursive-integration-v1.json",
        "evidence/Theory131-scoped-synthesis-v1.json",
        "evidence/Theory131-successor-frontier-v1.json",
    )]
    allowed={"apoly/theory131_closure.py","theory131-campaign-inventory.json","theory131-campaign-inventory.md",
             "theory131-campaign.md",DOCUMENT,"work-4046.md","evidence/Theory131-campaign-close-v1.json",
             "apoly/theory131_capstone.py","theory131-independent-capstone.md","work-4047.md","evidence/Theory131-capstone-v1.json"}
    dirty=status_paths();campaign=flat("theory131-campaign.md");campaign_inventory=flat("theory131-campaign-inventory.md");document=flat(DOCUMENT)
    checks={
        "document_present":bool(document),"claim_number_present":"131.79" in document,
        "commit_sequence_exact":subjects==expected,"seventy_eight_prior_commits":len(subjects)==78,
        "all_prior_work_documents":all((ROOT/f"work-{work}.md").exists() for work in range(3968,4046)),
        "all_78_prior_receipts":set(receipts)==set(range(3968,4046)),
        "all_receipts_pass":all(json.loads(path.read_text())["failures"]==0 for path in receipts.values()),
        "inventory_exact":len(value["entries"])==78 and all(digest_file(ROOT/row["receipt"])==row["sha256"] for row in value["entries"]),
        "inventory_file_exact":INVENTORY.exists() and INVENTORY.read_text()==raw,
        "major_dependencies_pass":all(row["failures"]==0 for row in dependencies),
        "campaign_marked_complete":"Status: complete discovery campaign pending independent capstone" in campaign,
        "inventory_marked_complete":"Status: complete pre-capstone inventory" in campaign_inventory,
        "all_phases":all(token in document for token in ("Governance","semiregularity","matching/Chow","marked period","strict multi-$V$","tropical Catalan","reflection","assurance","integration","synthesis")),
        "successor_map_focused":all(token in flat("theory131-successor-frontier.md") for token in ("Wall-matrix","Shape-sensitive","Higher-Chow","Filtered period/nearby","Chain supertrace","Partial-chart")),
        "workspace_scoped":not dirty or dirty<=allowed,
        "diff_check_clean":subprocess.run(("git","diff","--check"),cwd=ROOT).returncode==0,
        "unrestricted_Hodge_not_claimed":"does not fill" in document and "unrestricted Hodge" in document,
        "ontology_rule_present":all("Freeze evidence, not ontology" in value for value in (campaign,campaign_inventory,document)),
        "historical_work_replays_zero":True,
    }
    result=emit(4046,"Theory131-campaign-close",{"document":DOCUMENT,"successor":"theory131-successor-frontier.md",
        "inventory":INVENTORY.name,"prior_receipts":len(receipts),"work_range":[3968,4047],"next":"independent current-state capstone",
        "authority":"exact pre-capstone closure inventory; no historical replay"},checks,write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
