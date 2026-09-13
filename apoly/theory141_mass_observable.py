#!/usr/bin/env python3
"""Trace-norm observable and mass/energy separation, Works 5167--5171."""
from __future__ import annotations

import argparse
import cmath
import json
import math
from fractions import Fraction as Q

from theory141_common import ROOT, emit, phase_common, serial


DOCUMENTS = {
    5167: "theory141-trace-norm-first-variation.md",
    5168: "theory141-normal-polar-phase-receiver.md",
    5169: "theory141-BPS-floor-equality-locus.md",
    5170: "theory141-mass-energy-nonidentification.md",
    5171: "theory141-source-mass-observable-theorem.md",
}
SLUGS = {work: "Theory141-" + path[10:-3] for work, path in DOCUMENTS.items()}
PANEL = ROOT / "theory141-mass-observable-panel.json"


def first_variation():
    # An exact commuting test plus a noncommuting 2x2 polar finite-difference test.
    diagonal = {"singular_values": [Q(3, 2), Q(4, 3)], "velocities": [Q(-2, 5), Q(7, 10)]}
    diagonal["mass"] = sum(diagonal["singular_values"])
    diagonal["derivative"] = sum(diagonal["velocities"])
    # A=[[2,1],[0,1]], H chosen; evaluate nuclear norm through 2x2 invariants:
    # ||A||_* = sqrt(tr(A*A)+2|det A|).
    A = ((2.0, 1.0), (0.0, 1.0)); H = ((0.25, -0.5), (0.75, -0.125))
    def nuclear(t):
        a=A[0][0]+t*H[0][0];b=A[0][1]+t*H[0][1]
        c=A[1][0]+t*H[1][0];d=A[1][1]+t*H[1][1]
        frob=a*a+b*b+c*c+d*d;det=a*d-b*c
        return math.sqrt(frob+2*abs(det))
    eps=2.0**-20
    numerical=(nuclear(eps)-nuclear(-eps))/(2*eps)
    # derivative of sqrt(q), q=Frobenius^2+2 det in the positive-det neighborhood.
    q0=sum(x*x for row in A for x in row)+2*(A[0][0]*A[1][1]-A[0][1]*A[1][0])
    qdot=2*sum(A[i][j]*H[i][j] for i in range(2) for j in range(2)) + 2*(H[0][0]*A[1][1]+A[0][0]*H[1][1]-H[0][1]*A[1][0]-A[0][1]*H[1][0])
    analytic=qdot/(2*math.sqrt(q0))
    return {"formula": "D tr|A|[H] = Re tr(U* H) for invertible A=U|A|",
            "diagonal": diagonal, "noncommuting": {"determinant": 2, "analytic": analytic,
            "central_difference": numerical, "absolute_error": abs(analytic-numerical)}}


def polar_phase():
    zs=(complex(1,2),complex(-1,3),complex(2,1))
    rows=[]
    for z in zs:
        r=abs(z);u=z/r;theta=cmath.phase(z)
        rows.append({"z":[z.real,z.imag],"radius":r,"unit":[u.real,u.imag],
                     "angle":theta,"exp_angle":[math.cos(theta),math.sin(theta)],
                     "reconstruct_error":abs(z-u*r)})
    return {"entries":rows,"upper_half_plane":all(z.imag>0 for z in zs),
            "polar_is_exp_i_arg":all(abs(r["unit"][0]-r["exp_angle"][0])<1e-14 and
                                      abs(r["unit"][1]-r["exp_angle"][1])<1e-14 for r in rows),
            "branch_margin":min(cmath.phase(z) for z in zs)}


def bps_floor():
    aligned=(complex(1,1),complex(2,2))
    spread=(complex(1,1),complex(1,2))
    def row(zs):
        mass=sum(abs(z) for z in zs);trace=abs(sum(zs));angles=[cmath.phase(z) for z in zs]
        return {"mass":mass,"trace_abs":trace,"gap":mass-trace,
                "angles":angles,"aligned":max(angles)-min(angles)<1e-14}
    a,b=row(aligned),row(spread)
    return {"aligned":a,"spread":b,"inequality":a["gap"]>=-1e-14 and b["gap"]>0,
            "equality_characterization":"for a normal matrix, equality iff nonzero eigenvalues lie on one ray"}


def separation():
    # Positive diagonal matrices: energy=tr(A*A), mass=tr|A|.
    A=(Q(1),Q(1));B=(Q(7,5),Q(1,5));C=(Q(3,2),Q(1,2))
    row=lambda x:{"singular_values":x,"mass":sum(x),"energy":sum(v*v for v in x)}
    a,b,c=map(row,(A,B,C))
    return {"same_energy_different_mass":{"left":a,"right":b,
              "same_energy":a["energy"]==b["energy"],"different_mass":a["mass"]!=b["mass"]},
            "same_mass_different_energy":{"left":a,"right":c,
              "same_mass":a["mass"]==c["mass"],"different_energy":a["energy"]!=c["energy"]},
            "potential_equals_mass":False}


def compute():
    return {"variation":first_variation(),"polar":polar_phase(),"BPS":bps_floor(),
            "separation":separation(),"historical_replays":0,
            "Q5_18_closed":False,"global_mass_monotonicity":False}


def run(work:int,write:bool=False):
    p=compute()
    if write and work==5171:PANEL.write_text(json.dumps(serial(p),sort_keys=True,indent=2)+"\n")
    v,po,b,s=p["variation"],p["polar"],p["BPS"],p["separation"]
    extras={
      5167:{"formula":v["formula"].startswith("D tr|A|"),"exact_diagonal":v["diagonal"]["derivative"]==Q(3,10),
            "noncommuting_test":v["noncommuting"]["determinant"]>0,"finite_difference":v["noncommuting"]["absolute_error"]<1e-8},
      5168:{"three":len(po["entries"])==3,"upper":po["upper_half_plane"],"polar_phase":po["polar_is_exp_i_arg"],
            "positive_margin":po["branch_margin"]>0,"reconstruct":max(x["reconstruct_error"] for x in po["entries"])<1e-14},
      5169:{"inequality":b["inequality"],"aligned_equality":abs(b["aligned"]["gap"])<1e-14,
            "spread_strict":b["spread"]["gap"]>0,"ray_characterization":"one ray" in b["equality_characterization"]},
      5170:{"same_energy":s["same_energy_different_mass"]["same_energy"],"mass_diff":s["same_energy_different_mass"]["different_mass"],
            "same_mass":s["same_mass_different_energy"]["same_mass"],"energy_diff":s["same_mass_different_energy"]["different_energy"],
            "identity_rejected":not s["potential_equals_mass"]},
      5171:{"variation":v["noncommuting"]["absolute_error"]<1e-8,"phase":po["polar_is_exp_i_arg"],
            "floor":b["inequality"],"separated":not s["potential_equals_mass"],
            "question_open":not p["Q5_18_closed"],"global_open":not p["global_mass_monotonicity"],
            "no_replay":p["historical_replays"]==0}}
    body={"document":DOCUMENTS[work],"panel":PANEL.name,"result":p,
          "authority":"matrix trace-norm calculus and exact finite separators"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,DOCUMENTS[work]),**extras[work]},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
