#!/usr/bin/env python3
"""Cumulative documents and current-root federation, Works 7210--7212."""
from __future__ import annotations

import argparse
import json

from theory152_common import ROOT, emit, materialize, phase_common
from theory152_multiscale import compute as multiscale_compute


ENTRIES = {
    7210: ("theory152-typed-complex-integration.md", "Theory 152 typed-complex integration", "The cumulative typed complex now contains a lossless LanglandsFibre, parallel A1 root-data clients, source-bounded Satake objects, graded receiver maps, symbolic-q spherical Hecke, and factorization/constant-term folds without collapsing their levels."),
    7211: ("theory152-roadmap-integration.md", "Theory 152 roadmap integration", "The roadmap prioritizes a braid-sensitive A2/Iwahori client, explicit sheaf/K0/function comparison, collision base-change cells, ramified parameter typing, and guarded Fargues--Scholze/solid receivers while global Langlands and Hodge remain benchmarks."),
    7212: ("theory152-current-root-federation.md", "Theory 152 current-root multiscale federation", "A compact current-root store retains twenty lazy atlas handles, six lossless dialect adapters, fourteen positive or debt-bearing routes, eight negative routes, and six client panels. All global semantic records remain external and SQLite metadata agrees with JSONL reconstruction."),
}
SLUGS = {w: "Theory152-"+d[10:-3] for w,(d,_,_) in ENTRIES.items()}
PANEL = ROOT/"theory152-document-integration-panel.json"
MSPANEL = ROOT/"theory152-multiscale-panel.json"


def documents():
    typed=" ".join((ROOT/"typed-complex.md").read_text().split())
    road=" ".join((ROOT/"global-relation-complex-roadmap.md").read_text().split())
    return {
      "typed":{
        "status":"through Theory 152" in typed,
        "root_data":all(x in typed for x in ("PGL_2","SL_2","GL_2","root datum")),
        "GL2":"IC_{(2,0)}" in typed and "IC_{(1,1)}(-1)" in typed,
        "receivers":all(x in typed for x in ("graded $K_0$","ungraded $K_0$","Frobenius trace","spectrum")),
        "Hecke":"(q+1)/q" in typed and "q=1" in typed and "q=2" in typed,
        "fold":"collision/fusion" in typed and "constant-term fold" in typed,
        "LanglandsFibre":"LanglandsFibre" in typed and "22-field" in typed,
        "scope":"does not prove geometric Satake" in typed and "classic Hodge" in typed,
      },
      "roadmap":{
        "status":"through Theory 152" in road,
        "A2":"A2/Iwahori" in road,
        "receiver":"sheaf--K0--function" in road,
        "fusion":"collision base-change" in road,
        "ramified":"Weil--Deligne" in road,
        "FS":"Fargues--Scholze" in road and "solid" in road,
        "benchmarks":"global Langlands" in road and "classic Hodge" in road,
      },
    }


def checks(work,data):
    base=phase_common(work,ENTRIES[work][0])
    if work==7210: return {**base,**data["documents"]["typed"],"all_typed":all(data["documents"]["typed"].values())}
    if work==7211: return {**base,**data["documents"]["roadmap"],"all_roadmap":all(data["documents"]["roadmap"].values())}
    m=data["multiscale"]
    atlas=json.loads((ROOT/"theory152-atlas-integration-panel.json").read_text())["atlas"]
    total=sum(atlas["global_counts"].values())
    return {**base,"recursive":m["recursive_exact"],"SQLite":m["SQLite_exact"],
            "virtual_exact":m["atlas_records_virtual"]==total,"zero_copy":m["payloads_copied"]==0,
            "handles20":m["lazy_handles"]==20,"routes14":m["routes"]==14,
            "negatives8":m["negative_routes"]==8,"clients6":m["clients"]==6,
            "lenses6":m["lossless_adapters"]==6}


def run(work,write=False):
    if write: materialize(work,ENTRIES,SLUGS)
    data={"documents":documents(),"historical_work_replays":0}
    if work==7212:
        data["multiscale"]=multiscale_compute(write)
        if write: MSPANEL.write_text(json.dumps(data["multiscale"],sort_keys=True,indent=2)+"\n")
    if write: PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]: raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(7210,7211,7212),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
