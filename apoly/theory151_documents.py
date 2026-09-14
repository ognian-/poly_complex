#!/usr/bin/env python3
"""Cumulative documents and current-root adapter, Works 7066--7068."""
from __future__ import annotations

import argparse
import json

from theory151_common import ROOT, emit, materialize, phase_common
from theory151_multiscale import compute as multiscale_compute


ENTRIES={
 7066:("theory151-typed-complex-integration.md","Theory 151 typed-complex integration","The cumulative typed-complex map now records faithful and quotient square representations, exact and nonexact K2 total complexes, the actual Fermat plane intersection lattice, a direct response jet, and the receiver-aware relative-attachment theorem without collapsing their carriers."),
 7067:("theory151-roadmap-integration.md","Theory 151 roadmap integration","The roadmap now prioritizes a single-carrier septic two-log model, a genuinely nonzero modulus class, the seven-adic primitive closure, guarded globalization of the response jet, and receiver-sensitive reflective search. Classic Hodge and global categorical Kähler remain benchmarks."),
 7068:("theory151-current-root-federation.md","Theory 151 current-root multiscale federation","A compact current-root store retains twelve lazy typed handles, four lossless adapters, one receiver-aware composition schema, twelve positive or debt-bearing and catalytic negative route handles, and six client addresses. All 172,552 semantic records remain external while the metadata SQLite view and JSONL store agree."),
}
SLUGS={w:"Theory151-"+d[10:-3] for w,(d,_,_) in ENTRIES.items()};PANEL=ROOT/"theory151-document-integration-panel.json";MSPANEL=ROOT/"theory151-multiscale-panel.json"


def documents():
    typed=" ".join((ROOT/"typed-complex.md").read_text().split());road=" ".join((ROOT/"global-relation-complex-roadmap.md").read_text().split())
    return {"typed":{"status":"through Theory 151" in typed,"square":"A/(gh)" in typed and "faithfully" in typed,"two_log":"44,435,556" in typed and "270,400" in typed,"K2":"Čech-degree-zero/Gersten-degree-one" in typed and "zero overlap" in typed,"plane":"A_6\\otimes A_6\\otimes A_6" in typed and "7^{540}" in typed,"jet":"192 inverse" in typed and "-46.35710824353116" in typed,"relative":"receiver decides survival, exactness, or residual" in typed,"counts":all(x in typed for x in ("172,552","7,328","8,570","4,540","150,000","2,114","6,704")),"Hodge_open":"not the classic Hodge conjecture" in typed},
      "roadmap":{"status":"through Theory 151" in road,"five":"five" in road and "receiver-aware attachment" in road,"single":"Single-carrier two-log geometry" in road,"K2":"nonzero modulus class" in road,"seven":"Seven-adic primitive closure" in road,"jet":"Globalize the response jet" in road,"search":"Make receiver behavior searchable" in road,"Hodge_open":"not reverse cycle construction" in road,"Kahler_open":"source-flow" in road}}


def checks(work,data):
    base=phase_common(work,ENTRIES[work][0])
    if work==7066:return {**base,**data["documents"]["typed"],"all_typed":all(data["documents"]["typed"].values())}
    if work==7067:return {**base,**data["documents"]["roadmap"],"all_roadmap":all(data["documents"]["roadmap"].values())}
    m=data["multiscale"]
    return {**base,"recursive":m["recursive_exact"],"SQLite":m["SQLite_exact"],"virtual172552":m["atlas_records_virtual"]==172552,"zero_copy":m["payloads_copied"]==0,"handles12":m["lazy_handles"]==12,"routes8":m["routes"]==8,"negatives4":m["negative_routes"]==4,"clients6":m["clients"]==6,"lenses4":m["lossless_adapters"]==4}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data={"documents":documents(),"historical_work_replays":0}
    if work==7068:
        data["multiscale"]=multiscale_compute(write)
        if write:MSPANEL.write_text(json.dumps(data["multiscale"],sort_keys=True,indent=2)+"\n")
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(7066,7067,7068),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
