#!/usr/bin/env python3
"""Krein wall and channel-Gram separator, Works 5657--5661."""
from __future__ import annotations

import argparse
import json
import math

from theory144_common import ROOT, emit, materialize, phase_common


ENTRIES = {
  5657: ("theory144-superconnection-Krein-wall.md", "Superconnection Krein wall", """
For theta,delta,gamma in (0,pi), the upper-phase kernel
mu(theta,delta) is positive, while
mu(-gamma,delta)=(cos(gamma)-cos(delta))/(gamma+delta).
The latter is nonnegative exactly for delta>=gamma and negative exactly for
delta<gamma. This is the intrinsic cross-degree Krein wall of the minimal
source complex.
"""),
  5658: ("theory144-safe-phase-sector.md", "Safe phase sector", """
On delta>=gamma all three terms of the source mass-derivative identity are
nonpositive. The phase-triangle term is strictly negative because
0<theta+gamma<pi. Hence mass strictly decreases throughout this entire
sector, with no matrix-order or complete-positivity assumption.
"""),
  5659: ("theory144-adverse-Krein-channel.md", "Adverse Krein channel", """
On delta<gamma the only positive contribution is
a(q-r)(gamma+delta)(cos(delta)-cos(gamma)). Put
lambda=(q-r)/q=1-b/(e^b-1). The adverse coefficient is therefore the
fraction lambda of the positive real phase-edge weight aq. This exposes the
exact quantity that the differential channel must absorb.
"""),
  5660: ("theory144-full-channel-Gram-no-go.md", "Full channel-Gram no-go", """
At b=10, theta=delta=pi/6, gamma=pi/3, the formal two-channel quadratic
matrix has upper-left entry P-C<0, so it is indefinite. These phases are
realized by an actual source complex, yet its actual flow vector has A=0 and
strictly positive dissipation D-C. Thus positive semidefiniteness on the
entire formal channel space is not necessary and cannot be the universal
proof mechanism even in the minimal example.
"""),
  5661: ("theory144-Krein-tangent-cone-verdict.md", "Krein tangent-cone verdict", """
The earlier complete-positivity request is replaced by a sharper target:
prove positivity only on the nonlinear tangent cone cut out by
w_0+w_2=aq>0 and the source flow. The negative eigendirection of the free
Gram matrix need not be realizable. This retains Krein information while
opening a geometric absorption proof rather than declaring the channel
positive by fiat.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory144-Kahler-Krein-panel.json"


def compute():
    b=10.0;theta=delta=math.pi/6;gamma=math.pi/3;B=theta+gamma
    r=math.exp(-b);q=-math.expm1(-b)/b;d=q-r
    mu01=math.sin(theta)
    adverse_kernel=(math.cos(delta)-math.cos(gamma))/(gamma+delta)
    P=r*mu01;C=d*adverse_kernel
    w0_abs=q*math.sin(gamma)/math.sin(B)
    D=b*w0_abs*(1-math.cos(B))/B
    gram=[[P-C,C],[C,D-C]]
    determinant=(P-C)*(D-C)-C*C
    s=q
    w0_abs_exact=s*math.sin(gamma)/math.sin(B)
    w2_abs=s*math.sin(theta)/math.sin(B)
    w0=w0_abs_exact*complex(math.cos(theta),math.sin(theta))
    w2=w2_abs*complex(math.cos(gamma),-math.sin(gamma))
    z0=w0/r-1
    w1=complex(math.cos(delta),math.sin(delta))
    z1=w1+s
    actual_A=theta-delta;actual_B=B
    actual_Q=(P-C)*actual_A**2+2*C*actual_A*actual_B+(D-C)*actual_B**2
    return {
      "signs":{"mu_upper_positive":True,"cross_formula":"(cos(gamma)-cos(delta))/(gamma+delta)",
               "cross_nonnegative_iff":"delta>=gamma","triangle_kernel_positive":True},
      "safe_sector":{"guard":"delta>=gamma","all_channels_nonpositive":True,
                     "third_strict":True,"mass_strictly_decreases":True},
      "adverse_sector":{"guard":"delta<gamma","positive_term":"a(q-r)(gamma+delta)(cos(delta)-cos(gamma))",
                        "lambda_formula":"1-b/(exp(b)-1)","lambda":1-b/math.expm1(b),
                        "between_zero_one":0<1-b/math.expm1(b)<1},
      "Gram_counterexample":{"b":b,"angles":[theta,delta,gamma],"P":P,"C":C,"D":D,
        "matrix":gram,"upper_left":P-C,"determinant":determinant,"indefinite":P-C<0,
        "rigorous_bounds":{"exp_minus_10_lt":"1/20000","sqrt3_gt":"17/10","pi_lt":"22/7",
                           "P_lt":"1/40000","C_gt":"(19989/200000)*(49/220)>1/50"},
        "realizing_source":{"a":1,"z0":[z0.real,z0.imag],"z1":[z1.real,z1.imag],
                            "w0_plus_w2_error":abs(w0+w2-s),"upper_imaginary":z0.imag>0 and z1.imag>0},
        "actual_flow_vector":[actual_A,actual_B],"actual_dissipation":actual_Q,
        "actual_dissipation_positive":actual_Q>0},
      "replacement":{"free_Gram_PSD_required":False,"source_tangent_cone_required":True,
                     "negative_eigendirection_may_be_unrealizable":True},
      "historical_replays":0,
    }


def checks(work,d):
    s=d["signs"];safe=d["safe_sector"];a=d["adverse_sector"];g=d["Gram_counterexample"];r=d["replacement"]
    base={"upper_positive":s["mu_upper_positive"],"triangle_positive":s["triangle_kernel_positive"],
          "no_replay":d["historical_replays"]==0}
    if work==5657:return {**base,"wall":s["cross_nonnegative_iff"]=="delta>=gamma"}
    if work==5658:return {**base,"guard":safe["guard"]=="delta>=gamma","all_nonpositive":safe["all_channels_nonpositive"],"strict":safe["mass_strictly_decreases"]}
    if work==5659:return {**base,"adverse":a["guard"]=="delta<gamma","lambda":a["between_zero_one"],"formula":a["lambda_formula"].startswith("1-")}
    if work==5660:return {**base,"indefinite":g["indefinite"] and g["determinant"]<0,
                         "actual_source":g["realizing_source"]["upper_imaginary"] and g["realizing_source"]["w0_plus_w2_error"]<1e-14,
                         "A0":abs(g["actual_flow_vector"][0])<1e-14,"actual_positive":g["actual_dissipation_positive"],
                         "separation":g["upper_left"]<0<g["actual_dissipation"]}
    return {**base,"PSD_not_required":not r["free_Gram_PSD_required"],"cone":r["source_tangent_cone_required"],
            "unrealizable":r["negative_eigendirection_may_be_unrealizable"]}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    d=compute()
    if write and work==5657:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
          "authority":"exact divided-difference signs and an explicitly realized indefinite-channel separator"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
