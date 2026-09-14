#!/usr/bin/env python3
"""Cumulative documents and current-root adapter, Works 6897--6899."""
from __future__ import annotations

import argparse
import json

from theory150_common import ROOT,emit,materialize,phase_common
from theory150_multiscale import compute as multiscale_compute


ENTRIES={
 6897:("theory150-typed-complex-integration.md","Theory 150 typed-complex integration","The cumulative typed-complex map now records the genuine septic bi-variation, mixed Jacobian face, two-dimensional log comparison, positive/negative K2 split, exact Smith saturation, partial interaction composition, and rigorous ball-stencil boundary without collapsing their carriers."),
 6898:("theory150-roadmap-integration.md","Theory 150 roadmap integration","The roadmap now prioritizes a polarized two-log septic degeneration, explicit K2 Čech/modulus corrections, the integral plane cycle-class map, derivative Taylor remainders, and coefficient-sensitive interaction search. Classic Hodge remains a benchmark, not a claimed consequence."),
 6899:("theory150-current-root-federation.md","Theory 150 current-root multiscale federation","A compact current-root store retains eight lazy typed handles, two lossless adapters, one partial composition schema, seven search-route handles, and six native client addresses. All 171,728 semantic records remain external and JSONL/SQLite reconstructions agree."),
}
SLUGS={w:"Theory150-"+d[10:-3] for w,(d,_,_) in ENTRIES.items()};PANEL=ROOT/"theory150-document-integration-panel.json";MSPANEL=ROOT/"theory150-multiscale-panel.json"


def documents():
    typed=" ".join((ROOT/"typed-complex.md").read_text().split());road=" ".join((ROOT/"global-relation-complex-roadmap.md").read_text().split())
    return {"typed":{"status":"through Theory 150" in typed,"bivariation":"pure squares vanish" in typed and "mixed product has rank four" in typed,
      "log":"iterated residue" in typed and "Fubini--Study" in typed,"K2":"rank at least eighteen" in typed and "modulus-one" in typed,
      "Smith":"7^{360}" in typed and "cross-block index $7^{180}$" in typed,"interval":"160-bit" in typed and "fourth-coupling" in typed,
      "counts":all(x in typed for x in ("171,728","7,133","8,360","4,528","149,600","2,107","6,491")),"Hodge_open":"does not prove the classic Hodge conjecture" in typed},
      "roadmap":{"status":"through Theory 150" in road,"five":"five successor constructions" in road,"polarized":"polarized nilpotent orbit" in road,
      "K2":"explicit $K_2$ Čech representative" in road,"cycle_map":"integral plane cycle-class map" in road,"Taylor":"Taylor/Fréchet" in road,
      "search":"prime-adic depth" in road,"Hodge_open":"not a proof for arbitrary Hodge classes" in road}}


def checks(work,data):
    base=phase_common(work,ENTRIES[work][0])
    if work==6897:return {**base,**data["documents"]["typed"],"all_typed":all(data["documents"]["typed"].values())}
    if work==6898:return {**base,**data["documents"]["roadmap"],"all_roadmap":all(data["documents"]["roadmap"].values())}
    m=data["multiscale"]
    return {**base,"recursive":m["recursive_exact"],"SQLite":m["SQLite_exact"],"virtual171728":m["atlas_records_virtual"]==171728,
            "zero_copy":m["payloads_copied"]==0,"handles8":m["lazy_handles"]==8,"routes7":m["routes"]==7,
            "clients6":m["clients"]==6,"lenses2":m["lossless_adapters"]==2}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data={"documents":documents(),"historical_work_replays":0}
    if work==6899:
        data["multiscale"]=multiscale_compute(write)
        if write:MSPANEL.write_text(json.dumps(data["multiscale"],sort_keys=True,indent=2)+"\n")
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks(work,data),write=write)
    if result["failures"]:raise SystemExit({"work":work,"checks":result["checks"]})
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(6897,6898,6899),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
