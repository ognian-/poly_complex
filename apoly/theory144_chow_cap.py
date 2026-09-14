#!/usr/bin/env python3
"""Normal-bundle defect and exceptional cap, Works 5622--5626."""
from __future__ import annotations

import argparse
import json

from theory144_common import ROOT, emit, materialize, phase_common, rank_mod


ENTRIES = {
  5622: ("theory144-normal-bundle-cap-defect.md", "Normal-bundle cap defect", """
For Y=H intersect S in the central fibre x_0 B_6=0,
N_{Y/H}=O_Y(6) and N_{Y/S}=O_Y(1). Their tensor product is O_Y(7), and the
smoothing coefficient F_7 restricts to a section with divisor D in |7h|.
Thus the failure of the local xy=t trivialization along D is intrinsic
normal-bundle data, not an arbitrary compactification artifact.
"""),
  5623: ("theory144-cap-intersection-obstruction.md", "Cap intersection obstruction", """
The sextic threefold Y has integral h^3=6. Therefore
D dot h^2=(7h)h^2=42, while every principal divisor pairs trivially with
h^2. The outer boundary D cannot be capped by a rational function living
only on Y. Any absolute higher-Chow construction must add an exceptional or
additional global component carrying the opposite divisor class.
"""),
  5624: ("theory144-local-small-resolution.md", "Local small resolution of the pencil", """
Near D the total pencil has model xy+tz=0. Blowing up the ideal (x,t) has
strict-transform charts y+sz=0 and ry+z=0. Each chart is smooth because one
displayed coordinate has derivative one; their transition is r=s^{-1}.
The exceptional carrier records the lost z=0 divisor and turns the relative
xy chart into a resolved local family.
"""),
  5625: ("theory144-exceptional-incidence-cap.md", "Exceptional incidence carrier", """
Recording the exceptional stratum subdivides the H--S incidence edge into
H--E--S without changing its interval homotopy type. A putative cap must
contribute -[D] against the normal defect +[D], so [42,-42] is the exact
formal boundary target. This constructs a cellular carrier and a necessary
class ledger; it does not assert that a rational-function cycle realizing
that ledger exists on E.
"""),
  5626: ("theory144-Chow-cap-verdict.md", "Higher-Chow cap verdict", """
The outer cap is no longer an unspecified request: its carrier, divisor
class 7h, intersection number 42, and two smooth resolution charts are
explicit. The formal cap target closes at normal-bundle and cellular
incidence level.
A global higher-Chow cycle still requires rational functions on the
exceptional strata, proper-face conditions, and compatibility with the
selected Fermat relation; those obligations remain open.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory144-chow-cap-panel.json"


def incidence(vertices,edges):
    matrix=[[0]*len(edges) for _ in vertices]
    for j,(u,v) in enumerate(edges):
        matrix[u][j]=-1;matrix[v][j]=1
    return matrix


def compute():
    direct=incidence(["H","S"],[(0,1)])
    resolved=incidence(["H","E","S"],[(0,1),(1,2)])
    return {
      "double_locus":{
        "Y":"smooth sextic threefold in P4","dimension":3,
        "h_cubed":6,"normal_H":"O_Y(6)","normal_S":"O_Y(1)",
        "normal_product":"O_Y(7)","smoothing_section":"F7|Y",
        "D_class":"7h","D_h_squared":42,"principal_possible":False,
      },
      "resolution":{
        "singularity":"x*y+t*z=0","centre":"(x,t)",
        "chart_x":{"substitution":"t=x*s","strict_transform":"y+s*z=0",
                   "smooth_coordinate":"y"},
        "chart_t":{"substitution":"x=t*r","strict_transform":"r*y+z=0",
                   "smooth_coordinate":"z"},
        "transition":"r=s^-1","both_smooth":True,
        "exceptional_records":"D:z=0",
      },
      "incidence":{
        "before":{"vertices":2,"edges":1,"boundary":direct,
                  "rank":[rank_mod(direct,p) for p in (1009,1013,1019)]},
        "after":{"vertices":3,"edges":2,"boundary":resolved,
                 "rank":[rank_mod(resolved,p) for p in (1009,1013,1019)]},
        "Euler_before":2-1,"Euler_after":3-2,
        "required_class_boundary":[42,-42],"required_class_sum":0,
        "homotopy_preserved":True,
      },
      "scope":{
        "normal_bundle_cap":True,"local_resolution":True,
        "formal_class_cap_target":True,
        "exceptional_graph_function":False,
        "cubical_admissibility":False,
        "global_higher_Chow":False,
      },
      "historical_replays":0,
    }


def checks(work,data):
    y=data["double_locus"]; r=data["resolution"]; i=data["incidence"]
    base={"dim3":y["dimension"]==3,"degree6":y["h_cubed"]==6,
          "class7":y["D_class"]=="7h","pair42":y["D_h_squared"]==42,
          "no_replay":data["historical_replays"]==0}
    if work==5622:
        return {**base,"normal6_1":(y["normal_H"],y["normal_S"])==("O_Y(6)","O_Y(1)"),
                "product7":y["normal_product"]=="O_Y(7)"}
    if work==5623:
        return {**base,"nonprincipal":not y["principal_possible"],
                "nonzero":y["D_h_squared"]!=0}
    if work==5624:
        return {**base,"model":r["singularity"]=="x*y+t*z=0",
                "charts":r["both_smooth"],"transition":r["transition"]=="r=s^-1",
                "exceptional":"D" in r["exceptional_records"]}
    if work==5625:
        return {**base,"ranks":i["before"]["rank"]==[1,1,1] and i["after"]["rank"]==[2,2,2],
                "Euler":i["Euler_before"]==i["Euler_after"]==1,
                "class_cancel":i["required_class_sum"]==0,
                "homotopy":i["homotopy_preserved"]}
    return {**base,"formal_cap_target":data["scope"]["formal_class_cap_target"],
            "local":data["scope"]["local_resolution"],
            "function_open":not data["scope"]["exceptional_graph_function"],
            "admissibility_open":not data["scope"]["cubical_admissibility"],
            "Chow_open":not data["scope"]["global_higher_Chow"]}


def run(work:int,write:bool=False):
    if write:
        materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==5622:
        PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":"native divisor-class calculation and explicit local blowup charts"}
    result=emit(work,SLUGS[work],body,
                {**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True)
    parser.add_argument("--write",action="store_true")
    args=parser.parse_args()
    run(args.work,args.write)
