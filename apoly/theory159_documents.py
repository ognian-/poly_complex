#!/usr/bin/env python3
"""Cumulative typed-complex and roadmap integration, Works 8494--8495."""
from __future__ import annotations

import argparse
import json

from theory159_common import ROOT, emit, flat, materialize, phase_common, sha256


ENTRIES = {
    8494: ("theory159-typed-integration.md", "Theory 159 typed-complex integration",
           "The cumulative type map now includes three factor carriers, cyclic Ext and Fitting residuals, cross-integer prisms, a Work2--Grassmannian comparison obstruction, ramified-parameter and radial-building clients, the signed spectral chart, and the 180,431-record current root."),
    8495: ("theory159-roadmap-integration.md", "Theory 159 roadmap integration",
           "The roadmap now prioritizes the derived fifth-order Work2 receiver, cycle and dagger comparisons, higher-rank building response, a small Weil--Deligne category, cyclic decomposition-space tests, operadic folded EML DAGs, and signed multiscale proposal lenses."),
}
SLUGS = {8494:"Theory159-typed-integration",8495:"Theory159-roadmap-integration"}
PANEL = ROOT / "theory159-document-integration-panel.json"


def compact(path):return " ".join(flat(path).split())


def typed_state():
    text=compact("typed-complex.md")
    markers=("through Theory 159","addressed block flags","ordered factor refinements","\\mathcal F(n)",
        "\\operatorname{Ext}^1_{\\mathbb Z}","sphere/contractible dichotomy","Balmer support",
        "Cross-integer maps","Dirichlet convolution","\\operatorname{Gr}(2,5)","derived conormal or fifth-order receiver",
        "Weil--Deligne fixture","depth-two","first differ in degree six by \\(3/2\\)",
        "10 nodes, 15 edges, and 6 faces","Six masked targets","9,302 productions","180,431 records",
        "Classic Hodge","Conjecture 5.8","higher-rank discrete-Lie","global Langlands/Fargues--Scholze",
        "prime asymptotics","Freeze evidence, not ontology")
    return {"document":"typed-complex.md","markers":{x:x in text for x in markers},"digest":sha256(ROOT/"typed-complex.md")}


def roadmap_state():
    text=compact("global-relation-complex-roadmap.md")
    markers=("through Theory 159","Construct the derived fifth-order Work2 receiver",
        "Turn the new receiver toward the two Hodge benchmarks","Raise the rank-one spectral corridor",
        "Enlarge ramified parameters without declaring Langlands","Test cyclic flags as a decomposition-space candidate",
        "Reopen folded EML DAGs operadically","Make signed spectral charts a regular proposal lens",
        "Grow the atlas by typed incidence","20 explicit open horns","9,302-production grammar",
        "180,431-record current root","automatic promotion at zero","Classic Hodge",
        "categorical Kähler Conjecture 5.8","higher-rank discrete-Lie rigidity",
        "global Langlands/Fargues--Scholze","prime asymptotics","Freeze evidence, not ontology")
    return {"document":"global-relation-complex-roadmap.md","markers":{x:x in text for x in markers},"digest":sha256(ROOT/"global-relation-complex-roadmap.md")}


def run(work,write=False):
    if write:materialize(work,ENTRIES,SLUGS)
    state=typed_state() if work==8494 else roadmap_state()
    data={"state":state,"historical_work_replays":0}
    checks={**phase_common(work,ENTRIES[work][0]),"all_markers":all(state["markers"].values()),
        "digest":len(state["digest"])==64,"no_replay":data["historical_work_replays"]==0}
    if write:
        panel=json.loads(PANEL.read_text()) if PANEL.exists() else {"documents":{}}
        panel["documents"]["typed" if work==8494 else "roadmap"]=state
        panel["historical_work_replays"]=0
        PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    result=emit(work,SLUGS[work],data,checks,write=write)
    if result["failures"]:raise SystemExit(result)
    return result


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(8494,8495),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();print(json.dumps(run(a.work,a.write),sort_keys=True,indent=2))
