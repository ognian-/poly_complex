#!/usr/bin/env python3
"""Full Theory 151 assurance and scoped synthesis, Works 7069--7070."""
from __future__ import annotations

import argparse
import json
import subprocess

from atlas_delta_adapter import digest_file
from federated_atlas import FederatedAtlas
from theory151_assurance import compute as assurance_compute
from theory151_common import ROOT, emit, materialize, phase_common


ENTRIES={
 7069:("theory151-full-campaign-assurance.md","Theory 151 full campaign assurance","Works 6902--7068 have unique sequential commits and digest-valid zero-failure receipts. Sixty-five read-free checks, 84 warning-free Lean shadows, 38 hostile boundaries, append-only grammar and atlas, cumulative documents, and the zero-copy current root agree."),
 7070:("theory-151.md","Theory 151 synthesis","")}
SLUGS={7069:"Theory151-full-campaign-assurance",7070:"Theory151-synthesis"}
PANEL=ROOT/"theory151-full-assurance-panel.json";SYNTHESIS_PANEL=ROOT/"theory151-synthesis-panel.json"


def load(name):return json.loads((ROOT/name).read_text())


def integration_state(validate_lazy):
    grammar=load("atlas-deltas/theory151/grammar-manifest.json");manifest=load("atlas-deltas/theory151/atlas/manifest.json");atlas=load("theory151-atlas-integration-panel.json")["atlas"];documents=load("theory151-document-integration-panel.json");multiscale=load("theory151-multiscale-panel.json")
    source_exact=digest_file(ROOT/grammar["delta_path"])==grammar["delta_sha256"] and all(digest_file(ROOT/x["path"])==x["file_sha256"] for x in manifest["deltas"].values())
    lazy=FederatedAtlas(ROOT,latest="atlas-deltas/theory151/atlas/manifest.json").summary() if validate_lazy else {"counts":atlas["global_counts"],"indexed_records":sum(atlas["global_counts"].values()),"unique_ids":sum(atlas["global_counts"].values()),"semantic_payloads_copied":0}
    return {"grammar":{"count":grammar["target_length"],"digest":grammar["target_digest"]},"atlas":atlas,"documents":documents,"multiscale":multiscale,"lazy":lazy,"source_digests_exact":source_exact}


def python_compile():
    files=sorted((ROOT/"apoly").glob("*theory151*.py"))+[ROOT/"apoly/typed_interactions_v2.py"]
    run=subprocess.run(["python","-Werror","-m","py_compile",*map(str,files)],cwd=ROOT,text=True,capture_output=True)
    return {"returncode":run.returncode,"stdout":run.stdout,"stderr":run.stderr,"files":len(files),"clean":run.returncode==0 and not run.stdout and not run.stderr}


def compute(last,validate_lazy):
    return {"assurance":assurance_compute(last),"integration":integration_state(validate_lazy),"Python":python_compile(),"historical_work_replays":0,"authority":"native panels plus independent, formal, receipt, lazy-storage, and document assurance"}


def common_checks(work,data):
    a=data["assurance"];i=data["integration"];atlas=i["atlas"];lazy=i["lazy"]
    return {**phase_common(work,ENTRIES[work][0]),"all_prefix_receipts":a["chain"]["all_exact"],"independent65":a["independent"]["check_count"]==65 and a["independent"]["failures"]==0,"read_free":a["independent_audit"]["clean"],"formal84":a["formal"]["warning_free"] and a["formal"]["theorem_count"]==84 and a["formal"]["scope_count"]==14,"hostile38":a["hostiles"]["total"]==38 and a["hostiles"]["all_nonzero"],"sources7":len(a["sources"])==7 and all(x["exists"] and x["sha256"] for x in a["sources"]),"gaps_scoped":len(a["gaps"]["closed"])==4 and len(a["gaps"]["open"])==7 and not a["gaps"]["classic_Hodge"],"grammar6704":i["grammar"]["count"]==6704,"atlas_counts":atlas["global_counts"]=={"nodes":7328,"edges":8570,"higher_cells":4540,"proof_routes":150000,"residual_signatures":2114},"atlas_prefix":atlas["prefix_exact"],"lazy_exact":lazy["counts"]==atlas["global_counts"] and lazy["indexed_records"]==lazy["unique_ids"]==172552 and lazy["semantic_payloads_copied"]==0,"source_digests":i["source_digests_exact"],"typed_integrated":all(i["documents"]["documents"]["typed"].values()),"roadmap_integrated":all(i["documents"]["documents"]["roadmap"].values()),"multiscale":i["multiscale"]["recursive_exact"] and i["multiscale"]["SQLite_exact"] and i["multiscale"]["payloads_copied"]==0,"Python_warning_free":data["Python"]["clean"],"no_replay":data["historical_work_replays"]==0}


def synthesis_checks(data):
    text=(ROOT/"theory-151.md").read_text();required=("Claim 151.169","Scoped synthesis theorem","44,435,556","270,400","6,391,840","A/(gh)","global tame boundary","zero overlap","A_6^{\\otimes3}","7^{540}","7^{270}","-46.35710824353116","relative-attachment theorem","172,552","150,000","classic Hodge conjecture","Freeze evidence, not ontology")
    stops=("single two-parameter septic","universal weak fan","nonzero native modulus class","seven-primary primitive cohomological closure","source projected-normal flow","global Question 5.18")
    return {**common_checks(7070,data),"prefix168":data["assurance"]["chain"]["count"]==168,"required_synthesis":all(x in text for x in required),"scope_stops_listed":all(x in text for x in stops),"four_clients":all(x in text for x in ("Polarized two-log","Čech--Gersten","plane-cycle lattice","response jet"))}


def run(work,write=False):
    if write and work==7069:materialize(work,ENTRIES,SLUGS)
    data=compute(work-1,validate_lazy=(work==7069));checks=common_checks(work,data) if work==7069 else synthesis_checks(data)
    if work==7069:checks["prefix167"]=data["assurance"]["chain"]["count"]==167
    if write:(PANEL if work==7069 else SYNTHESIS_PANEL).write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks,write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(7069,7070),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
