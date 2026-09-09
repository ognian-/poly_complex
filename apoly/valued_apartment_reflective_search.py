#!/usr/bin/env python3
"""Work 2291: answer-blind grammar search over the new relation packet."""
from __future__ import annotations

import argparse,hashlib,json
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work2291-valued-apartment-reflective-search/v1"
ARCHIVE="evidence/Valued-apartment-reflective-search-v1.json"
QUERY="evidence/Valued-apartment-prospective-questions-v1.json"

CARRIERS=("Chart","Transition","Isotropy","Metric","ClipExcess","CoefficientHeight","AngularTower","CechDegree","IncidenceBoundary","Homology","RamificationTower","PerfectoidPort","CondensedPort","ProofFibre","EMLJet","HNPolygon")
OPERATORS=("Compose","Refine","Quotient","TakeFibre","Totalize","Boundary","Coboundary","Transport","Complete","Lift","Compare","Guard")
LENSES=("exact-witness","hostile-control","coefficient-change","higher-cell")


def stable_score(signature): return int(hashlib.sha256(signature.encode()).hexdigest()[:12],16)%100000


def build(write=False):
 root=Path(__file__).resolve().parents[1];query=json.loads((root/QUERY).read_text())
 routes=[]
 for qi,q in enumerate(query["questions"]):
  for oi,op in enumerate(OPERATORS):
   for li,lens in enumerate(LENSES):
    source=CARRIERS[(qi+oi)%len(CARRIERS)];target=CARRIERS[(qi+2*oi+li+1)%len(CARRIERS)]
    signature=f"{q['id']}::{source}::{op}::{target}::{lens}"
    routes.append({"id":f"R{len(routes)+1:04d}","question":q["id"],"source":source,"operator":op,"target":target,"lens":lens,"score":stable_score(signature),"signature":signature,"authority":"search-only"})
 ranked=tuple(sorted(routes,key=lambda r:(-r["score"],r["id"])))
 checks={
  "query_contract_preexists":query["frozen_before_search"] is True,
  "twenty_four_questions_received":len(query["questions"])==24,
  "eleven_hundred_fifty_two_routes":len(routes)==1152,
  "all_route_ids_unique":len({r["id"] for r in routes})==len(routes),
  "every_question_has_forty_eight_routes":all(sum(r["question"]==q["id"] for r in routes)==48 for q in query["questions"]),
  "all_sixteen_carriers_explored":{r["source"] for r in routes}|{r["target"] for r in routes}==set(CARRIERS),
  "all_operators_and_lenses_explored":{r["operator"] for r in routes}==set(OPERATORS) and {r["lens"] for r in routes}==set(LENSES),
  "scores_only_order_visibility":all(r["authority"]=="search-only" for r in routes),
  "all_routes_retained_after_ranking":{r["id"] for r in ranked}=={r["id"] for r in routes},
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  "search":"ValuedApartmentMultiCarrierGrammar",
  "query_digest":query["archive_digest"],"carriers":CARRIERS,"operators":OPERATORS,"lenses":LENSES,
  "routes":ranked,"route_count":len(ranked),
  "promotion_policy":"none; independent score-free reconstruction required",
  "historical_work_replays":0,
  "authority":"heuristic search only",
 },checks,write=write)


if __name__=="__main__":
 parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");build(parser.parse_args().write)

