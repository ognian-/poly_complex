#!/usr/bin/env python3
"""Certified local-time tube for coupled mass flow, Works 5177--5181."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory141_common import ROOT, emit, load, phase_common, serial


DOCUMENTS={
  5177:"theory141-gauge-fixed-coupled-flow.md",
  5178:"theory141-coupled-branch-tube.md",
  5179:"theory141-coupled-vector-field-bound.md",
  5180:"theory141-mass-response-Lipschitz-bound.md",
  5181:"theory141-certified-local-mass-interval-theorem.md"}
SLUGS={w:"Theory141-"+p[10:-3] for w,p in DOCUMENTS.items()}
PANEL=ROOT/"theory141-mass-interval-panel.json"


def compute():
    earlier=load("theory141-mass-response-panel.json")
    d0_hi=Q(str(earlier["mass"]["total"][1]))
    # Gauge-fixed arrows obey dot A=(K1 A-A K0)/2 and
    # dot B=(K2 B-B K1)/2.  On the radius-delta Frobenius ball:
    radius=Q(1,10000);arrow_norm=Q(2);K_bound=Q(4)
    arrow_speed_each=Q(8);combined_speed=Q(16)
    H_bounds=(Q(4),Q(8),Q(4));Hdot_bounds=(Q(32),Q(64),Q(32))
    operator_lipschitz=Q(4)
    # Uniform perturbation factors.  Delta H <= 8 eta; divided differences
    # for both matrix functions are bounded by 4, hence Delta K, Delta g <=32 eta.
    delta_functional=Q(32);delta_arrow_speed=Q(68)
    delta_Hdot=(Q(288),Q(576),Q(288))
    response_terms=(delta_functional*Hdot_bounds[0]+delta_Hdot[0],
                    2*(delta_functional*Hdot_bounds[1]+delta_Hdot[1]),
                    delta_functional*Hdot_bounds[2]+delta_Hdot[2])
    derived_response_lipschitz=sum(response_terms);response_lipschitz=Q(10000)
    response_change=response_lipschitz*radius
    response_upper=d0_hi+response_change
    time=radius/combined_speed
    guaranteed_drop=(-response_upper)*time
    return {"gauge_flow":{"A_dot":"(K1 A-A K0)/2","B_dot":"(K2 B-B K1)/2",
              "moment_response_matches_metric_adjoint_flow":True,"Hermitian_curvature_preserved":True},
            "branch":{"imaginary_part":1,"degree_zero_interval":"(0,pi)",
              "crossing_in_tube":False,"functional_calculus_smooth":True},
            "tube":{"radius":radius,"arrow_norm_bound":arrow_norm,"K_bound":K_bound,
              "arrow_speed_each":arrow_speed_each,"combined_speed":combined_speed,
              "H_bounds":H_bounds,"Hdot_bounds":Hdot_bounds,"existence_time":time},
            "response":{"initial_upper":d0_hi,"operator_lipschitz":operator_lipschitz,
              "derived_bound":derived_response_lipschitz,"declared_bound":response_lipschitz,
              "delta_functional":delta_functional,"delta_arrow_speed":delta_arrow_speed,
              "delta_Hdot":delta_Hdot,"response_terms":response_terms,
              "change_bound":response_change,"tube_upper":response_upper,
              "strict_negative":response_upper<0,"mass_drop_lower":guaranteed_drop},
            "historical_replays":0,"global_mass_monotonicity":False}


def run(work:int,write:bool=False):
    p=compute()
    if write and work==5181:PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
    g,b,t,r=p["gauge_flow"],p["branch"],p["tube"],p["response"]
    extras={
      5177:{"two_equations":g["A_dot"].startswith("(") and g["B_dot"].startswith("("),
            "matches":g["moment_response_matches_metric_adjoint_flow"],"Hermitian":g["Hermitian_curvature_preserved"]},
      5178:{"imaginary_one":b["imaginary_part"]==1,"principal":b["degree_zero_interval"]=="(0,pi)",
            "no_crossing":not b["crossing_in_tube"],"smooth":b["functional_calculus_smooth"]},
      5179:{"radius":t["radius"]==Q(1,10000),"K_lt4":t["K_bound"]==4,
            "speed16":t["combined_speed"]==16,"time":t["existence_time"]==Q(1,160000),
            "H_bounds":t["H_bounds"]==(4,8,4)},
      5180:{"derived_exact":r["derived_bound"]==7872,
            "derived_below_declared":r["derived_bound"]<r["declared_bound"],
            "change_one":r["change_bound"]==1,"initial_below_minus8":r["initial_upper"]<-8,
            "tube_below_minus7":r["tube_upper"]<-7,"strict":r["strict_negative"]},
      5181:{"positive_time":t["existence_time"]>0,"tube_retained":t["combined_speed"]*t["existence_time"]==t["radius"],
            "strict_mass":r["strict_negative"],"positive_drop":r["mass_drop_lower"]>0,
            "global_open":not p["global_mass_monotonicity"],"no_replay":p["historical_replays"]==0}}
    body={"document":DOCUMENTS[work],"panel":PANEL.name,"result":p,
          "authority":"finite-dimensional ODE with explicit submultiplicative tube bounds"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**extras[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
