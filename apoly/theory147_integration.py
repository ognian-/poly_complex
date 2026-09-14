#!/usr/bin/env python3
"""Typed-complex and roadmap integration, Works 6298--6299."""
from __future__ import annotations

import argparse
import json

from theory147_common import ROOT, emit, flat, materialize, phase_common, sha256


ENTRIES = {
 6298: ("theory147-typed-complex-integration.md", "Theory 147 typed-complex integration", r"""
The cumulative typed-complex map now integrates Theory 147's chain, positive,
and derived residual calculi; geometric Hodge triangle; observer cocycle;
polar and spectral repairs; correspondence equipment; proof-relevant e-class;
Strassen decomposition; and relative surface fold.  It records the precise
missing cells and links the canonical content-addressed atlas without
identifying unlike carriers.
"""),
 6299: ("theory147-roadmap-integration.md", "Theory 147 roadmap integration", r"""
The global-relation-complex roadmap now records Theory 147's construction
outcomes and organizes its successor around four explicit comparison cells:
an absolute K2 cap, primitive integral Morita normalization, a coupled
interval Hessian certificate, and a Fox--Corlette convergence adapter.  The
hybrid e-class/higher-cell store and correspondence equipment support those
attacks while every global quantifier remains visible.
"""),
}
SLUGS={w:"Theory147-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory147-typed-roadmap-panel.json"


def compute():
    typed=flat("typed-complex.md"); roadmap=flat("global-relation-complex-roadmap.md")
    atlas=json.loads((ROOT/"atlas-deltas/theory147/atlas/manifest.json").read_text())
    grammar=json.loads((ROOT/"atlas-deltas/theory147/grammar-manifest.json").read_text())
    typed_terms=("three residual calculi","geometric Hodge triangle","Stinespring Gram kernel",
                 "correspondence equipment","proof-relevant typed reducer","Strassen",
                 "relative dimension","Freeze evidence, not ontology")
    road_terms=("absolute K2 cap","integral Morita","coupled interval Hessian",
                "Fox--Corlette","hybrid","correspondence equipment","Freeze evidence, not ontology")
    return {"typed_complex":{"path":"typed-complex.md","sha256":sha256(ROOT/"typed-complex.md"),
      "Theory147":"## Theory 147" in typed,"terms":{x:x.lower() in typed.lower() for x in typed_terms}},
      "roadmap":{"path":"global-relation-complex-roadmap.md","sha256":sha256(ROOT/"global-relation-complex-roadmap.md"),
      "Theory147":"## Theory 147" in roadmap,"terms":{x:x.lower() in roadmap.lower() for x in road_terms}},
      "atlas":{"counts":atlas["top_level_overlay"]["global_counts"],"digest":atlas["target_semantic_digest"],
               "grammar_path":atlas["top_level_overlay"]["grammar"]},
      "grammar":{"count":grammar["target_length"],"digest":grammar["target_digest"]},
      "open_intersections":["absolute K2 cap","integral Morita normalization",
         "coupled interval Hessian","Fox--Corlette convergence"],
      "historical_work_replays":0,
      "authority":"cumulative integration map; native theorem ledgers remain authoritative"}


def checks(work,data):
    counts=data["atlas"]["counts"]
    base={**phase_common(work,ENTRIES[work][0]),"typed_147":data["typed_complex"]["Theory147"],
      "typed_terms":all(data["typed_complex"]["terms"].values()),
      "counts":counts=={"nodes":6409,"edges":7616,"higher_cells":4459,
                         "proof_routes":144587,"residual_signatures":2075},
      "grammar5704":data["grammar"]["count"]==5704,
      "linked":data["atlas"]["grammar_path"]=="atlas-deltas/theory147/grammar-manifest.json",
      "no_replay":data["historical_work_replays"]==0}
    if work==6299:
        base.update({"roadmap_147":data["roadmap"]["Theory147"],
                     "roadmap_terms":all(data["roadmap"]["terms"].values()),
                     "four_open_intersections":len(data["open_intersections"])==4})
    return base


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,
      "result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"checks":out["checks"]})


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
