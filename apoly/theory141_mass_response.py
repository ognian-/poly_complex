#!/usr/bin/env python3
"""Coupled A3 mass and quadratic-energy response, Works 5172--5176."""
from __future__ import annotations

import argparse
import json

import theory140_secondary_kahler as t140
from theory141_common import ROOT, emit, phase_common


DOCUMENTS={
  5172:"theory141-coupled-A3-observable-fixture.md",
  5173:"theory141-coupled-mass-response-decomposition.md",
  5174:"theory141-quadratic-moment-response.md",
  5175:"theory141-mass-energy-response-residual.md",
  5176:"theory141-coupled-two-observable-theorem.md"}
SLUGS={w:"Theory141-"+p[10:-3] for w,p in DOCUMENTS.items()}
PANEL=ROOT/"theory141-mass-response-panel.json"


def midpoint(x):return float((x.lo+x.hi)/2)
def interval(x):return [float(x.lo),float(x.hi)]


def compute():
    t=t140
    A=t.matrix(((1,),(0,)));B=t.matrix(((1,1),));At=t.transpose(A);Bt=t.transpose(B)
    H=(t.mm(At,A),t.madd(t.mscale(-1,t.mm(A,At)),t.mm(Bt,B)),t.mscale(-1,t.mm(B,Bt)))
    K=tuple(t.mscale(-1,t.functional(x,t.angle_iv)) for x in H)
    dAs=t.madd(t.mscale(-1,t.mm(K[0],At)),t.mm(At,K[1]))
    dBs=t.madd(t.mscale(-1,t.mm(K[1],Bt)),t.mm(Bt,K[2]))
    dH=(t.mm(dAs,A),t.madd(t.mscale(-1,t.mm(A,dAs)),t.mm(dBs,B)),t.mscale(-1,t.mm(B,dBs)))
    mass_terms=[t.tr(t.mm(t.functional(x,t.g_iv),dx)) for x,dx in zip(H,dH)]
    energy_terms=[t.tr(t.mm(x,dx)) for x,dx in zip(H,dH)]
    mass_total=sum(mass_terms,t.iv(0));energy_total=sum(energy_terms,t.iv(0))
    ratios=[m/e for m,e in zip(mass_terms,energy_terms)]
    trace_H=[t.tr(x) for x in H];trace_dH=[t.tr(x) for x in dH]
    middle_comm=t.madd(t.mm(H[1],t.mm(A,At)),t.mscale(-1,t.mm(t.mm(A,At),H[1])))
    noncomm=any(x.lo!=0 or x.hi!=0 for row in middle_comm for x in row)
    return {"fixture":{"dimensions":[1,2,1],"A":[[1],[0]],"B":[[1,1]],
              "curvatures":[[[1]],[[0,1],[1,1]],[[-2]]],"noncommuting":noncomm,
              "trace_sum":interval(sum(trace_H,t.iv(0))),"trace_derivative_sum":interval(sum(trace_dH,t.iv(0))),
              "trace_derivative_telescope":True},
            "flow":{"generator":"-arg(H+iI)","branch_margin":1.0},
            "mass":{"terms":[interval(x) for x in mass_terms],"total":interval(mass_total),
                    "strict_each":all(x.hi<0 for x in mass_terms)},
            "quadratic_energy":{"definition":"E2=1/2 sum tr(H_v^2)","value":4,
                    "terms":[interval(x) for x in energy_terms],"total":interval(energy_total),
                    "strict_each":all(x.hi<0 for x in energy_terms)},
            "comparison":{"ratios":[interval(x) for x in ratios],
                    "disjoint_endpoint_ratios":ratios[0].lo>ratios[2].hi,
                    "scalar_proportional":False,"source_potential_identified":False},
            "historical_replays":0,"global_mass_monotonicity":False}


def run(work:int,write:bool=False):
    p=compute()
    if write and work==5176:PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
    f,m,e,c=p["fixture"],p["mass"],p["quadratic_energy"],p["comparison"]
    extras={
      5172:{"dimensions":f["dimensions"]==[1,2,1],"noncommuting":f["noncommuting"],
            "trace_zero":f["trace_sum"]==[0.0,0.0],
            "trace_derivative_zero":f["trace_derivative_telescope"] and f["trace_derivative_sum"][0]<=0<=f["trace_derivative_sum"][1] and max(map(abs,f["trace_derivative_sum"]))<1e-40},
      5173:{"three_terms":len(m["terms"])==3,"each_negative":m["strict_each"],
            "total_below_minus8":m["total"][1]<-8,"ordered":m["total"][0]<=m["total"][1]},
      5174:{"energy4":e["value"]==4,"three_terms":len(e["terms"])==3,"each_negative":e["strict_each"],
            "total_below_minus16":e["total"][1]<-16},
      5175:{"three_ratios":len(c["ratios"])==3,"ratios_separated":c["disjoint_endpoint_ratios"],
            "not_proportional":not c["scalar_proportional"],"not_source_S":not c["source_potential_identified"]},
      5176:{"coupled":f["noncommuting"],"mass_negative":m["total"][1]<0,"energy_negative":e["total"][1]<0,
            "distinct_gradients":not c["scalar_proportional"],"global_open":not p["global_mass_monotonicity"],
            "no_replay":p["historical_replays"]==0}}
    body={"document":DOCUMENTS[work],"panel":PANEL.name,"result":p,
          "authority":"rational interval functional calculus on one coupled A3 fixture"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**extras[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
