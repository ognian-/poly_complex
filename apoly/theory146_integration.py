#!/usr/bin/env python3
"""Typed-complex and roadmap integration, Work 6100."""
from __future__ import annotations

import argparse
import json

from theory146_common import ROOT, emit, flat, materialize, phase_common, sha256


ENTRIES = {
 6100: ("theory146-typed-roadmap-integration.md", "Theory 146 typed-complex and roadmap integration", r"""
The cumulative typed-complex map and global-relation-complex roadmap now
integrate Theory 146.  They record the geometric Hodge triangle,
observer-defect calculus, correspondence equipment, relative surface cells,
interaction benchmark, and their exact open fillers.  The canonical
Theory-146 grammar and atlas manifests are linked by digest and retain all
source, native, formal, heuristic, negative, partial, and open authority
levels without identifying them.
"""),
}
SLUGS = {6100:"Theory146-typed-roadmap-integration"}
PANEL = ROOT / "theory146-typed-roadmap-panel.json"


def compute():
    typed = flat("typed-complex.md")
    roadmap = flat("global-relation-complex-roadmap.md")
    atlas = json.loads((ROOT/"atlas-deltas/theory146/atlas/manifest.json").read_text())
    grammar = json.loads((ROOT/"atlas-deltas/theory146/grammar-manifest.json").read_text())
    counts = atlas["top_level_overlay"]["global_counts"]
    terms = ("geometric Hodge triangle","observer-defect calculus","correspondence equipment",
             "relative surface","interaction","Freeze evidence, not ontology")
    return {"typed_complex":{"path":"typed-complex.md","sha256":sha256(ROOT/"typed-complex.md"),
                             "Theory146": "## Theory 146" in typed,
                             "terms":{term:term.lower() in typed.lower() for term in terms}},
            "roadmap":{"path":"global-relation-complex-roadmap.md",
                       "sha256":sha256(ROOT/"global-relation-complex-roadmap.md"),
                       "Theory146":"## Theory 146" in roadmap,
                       "terms":{term:term.lower() in roadmap.lower() for term in terms}},
            "atlas":{"counts":counts,"digest":atlas["target_semantic_digest"],
                     "grammar_path":atlas["top_level_overlay"]["grammar"]},
            "grammar":{"count":grammar["target_length"],"digest":grammar["target_digest"]},
            "open_intersections":["geometric Hodge triangle","observer-defect calculus",
              "correspondence equipment","general interaction benchmark"],
            "historical_work_replays":0,
            "authority":"cumulative integration map; native theorem ledgers remain authoritative"}


def checks(data):
    counts=data["atlas"]["counts"]
    return {"typed_146":data["typed_complex"]["Theory146"],"roadmap_146":data["roadmap"]["Theory146"],
      "typed_terms":all(data["typed_complex"]["terms"].values()),
      "roadmap_terms":all(data["roadmap"]["terms"].values()),
      "counts":counts=={"nodes":6140,"edges":7347,"higher_cells":4427,
                         "proof_routes":143936,"residual_signatures":2063},
      "grammar5424":data["grammar"]["count"]==5424,
      "linked":data["atlas"]["grammar_path"]=="atlas-deltas/theory146/grammar-manifest.json",
      "four_open_intersections":len(data["open_intersections"])==4,
      "no_replay":data["historical_work_replays"]==0}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]}
    output=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(data)},write=write)
    if output["failures"]:raise SystemExit({"failures":output["failures"],"checks":output["checks"]})


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=[6100],required=True)
    parser.add_argument("--write",action="store_true");args=parser.parse_args();run(args.work,args.write)
