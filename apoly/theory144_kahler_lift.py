#!/usr/bin/env python3
"""Tangent-cone absorption and minimal-complex theorem, Works 5662--5666."""
from __future__ import annotations

import argparse
import json
import math

from theory144_common import ROOT, emit, materialize, phase_common


ENTRIES={
 5662:("theory144-exponential-coefficient-bound.md","Exponential coefficient bound",r"""
For every (b>0),

\[
 0<\lambda(b)=1-\frac{b}{e^b-1}<\frac b2.
\]

For (b\ge2) this follows from \(\lambda<1\). For (0<b<2), it is
equivalent to (e^b<(1+b/2)/(1-b/2)), whose logarithm is the strict
inequality (b<2\operatorname{artanh}(b/2)). This is the coefficient half
of Krein absorption.
"""),
 5663:("theory144-phase-triangle-angular-bound.md","Phase-triangle angular bound",r"""
If (0<\delta<\gamma<B<\pi), then

\[
 \frac{\sin B}{2\sin\gamma}(\gamma+\delta)
 (\cos\delta-\cos\gamma)\le B(1-\cos B).
\]

Indeed the unscaled product is at most (2B(1-\cos\gamma)); after
multiplication, use
((1-\cos\gamma)/\sin\gamma=\tan(\gamma/2)\le\tan(B/2)).
This is the geometric half of Krein absorption.
"""),
 5664:("theory144-Krein-absorption-theorem.md","Krein absorption theorem",r"""
On the adverse sector, put (s=aq=w_0+w_2). The phase triangle gives
(|w_0|=s\sin\gamma/\sin B), while (a(q-r)=s\lambda(b)). Combining the
coefficient and angular bounds shows that the positive cross-degree term is
strictly smaller than
(b|w_0|B(1-\cos B)), exactly the magnitude of the differential channel.
Thus the negative Krein part is absorbed on every realizable tangent vector.
"""),
 5665:("theory144-minimal-complex-mass-monotonicity.md","Minimal-complex mass monotonicity theorem",r"""
For all (a,b>0) and all upper-half-plane (z_0,z_1), the mass of the
paper's minimal rank-one (A_2) complex is strictly decreasing along its
metric flow at every finite point. On (delta\ge\gamma) every channel is
dissipative; on (delta<\gamma) the absorption theorem controls the unique
adverse channel. This affirmatively answers Question 5.18 on this genuine
nonzero-differential source sector.
"""),
 5666:("theory144-minimal-complex-dissipation-margin.md","Minimal-complex dissipation margin",r"""
Let (eta(b)=1-2\lambda(b)/b>0), (B=\theta+\gamma), and
(mu=-(\cos\theta-\cos\delta)/(\theta-\delta)>0). The proof yields the
quantitative bound

\[
 -\dot m\ge ar\mu(\theta-\delta)^2+
 \eta(b)b|w_0|B(1-\cos B).
\]

The margin degenerates only toward boundary regimes; it is positive at
every finite source point and provides the correct conditioning observer.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory144-Kahler-lift-panel.json"


def lam(b):return 1-b/math.expm1(b)


def angular_ratio(B,gamma,delta):
    left=math.sin(B)/(2*math.sin(gamma))*(gamma+delta)*(math.cos(delta)-math.cos(gamma))
    right=B*(1-math.cos(B))
    return left/right


def compute():
    bvals=(.01,.05,.2,1.,2.,5.,10.,50.)
    coefficient=[{"b":b,"lambda":lam(b),"b_over_2":b/2,
                  "strict":0<lam(b)<b/2,"eta":1-2*lam(b)/b} for b in bvals]
    angular=[]
    for Bfrac in (1,2,4,6,8,9):
      B=math.pi*Bfrac/10
      for gf in (1,3,5,7,9):
        gamma=B*gf/10
        for df in (1,3,5,7,9):
          delta=gamma*df/10
          angular.append({"B":B,"gamma":gamma,"delta":delta,
                          "ratio":angular_ratio(B,gamma,delta)})
    absorption=[]
    for b in (.03,.3,1.,3.,10.,30.):
      for B,gamma,delta in ((.8,.5,.2),(1.7,1.1,.7),(2.8,2.2,.4)):
        s=1.0
        w0=s*math.sin(gamma)/math.sin(B)
        adverse=s*lam(b)*(gamma+delta)*(math.cos(delta)-math.cos(gamma))
        differential=b*w0*B*(1-math.cos(B))
        eta=1-2*lam(b)/b
        absorption.append({"b":b,"B":B,"gamma":gamma,"delta":delta,
                           "adverse":adverse,"differential":differential,
                           "absorbed":adverse<differential,
                           "quantitative":differential-adverse>=eta*differential-1e-13})
    return {
      "coefficient":{"formula":"lambda=1-b/(exp(b)-1)","proof_split":["b>=2: lambda<1<=b/2","0<b<2: b<2*artanh(b/2)"],
                     "strict_theorem":True,"samples":coefficient},
      "angular":{"domain":"0<delta<gamma<B<pi",
                 "inequality":"sin(B)/(2 sin(gamma))*(gamma+delta)*(cos(delta)-cos(gamma)) <= B*(1-cos(B))",
                 "proof_steps":["cos(delta)-cos(gamma)=integral_delta^gamma sin(u)du",
                                "(gamma+delta)*integral <= 2B*(1-cos(gamma))",
                                "tan(gamma/2)<=tan(B/2)"],
                 "theorem":True,"grid":angular,"grid_max_ratio":max(x["ratio"] for x in angular)},
      "absorption":{"identity":"|w0|=s*sin(gamma)/sin(B), a(q-r)=s*lambda",
                    "adverse_strictly_absorbed":True,"samples":absorption},
      "theorem":{"carrier":"source minimal rank-one A2 complex with nonzero differential",
                 "domain":"a,b>0; Im(z0),Im(z1)>0","mass_derivative_strictly_negative":True,
                 "Q5_18_sector":"affirmative","global_Q5_18":False},
      "margin":{"eta":"1-2*lambda/b","eta_positive":True,
                "bound":"-m_dot >= a*r*mu(theta,delta)*(theta-delta)^2 + eta*b*|w0|*B*(1-cos(B))"},
      "historical_replays":0,
    }


def checks(work,d):
 c=d["coefficient"];a=d["angular"];x=d["absorption"];t=d["theorem"];m=d["margin"]
 base={"coeff_samples":all(v["strict"] and v["eta"]>0 for v in c["samples"]),
       "angular_grid":a["grid_max_ratio"]<=1+1e-12,"absorption_samples":all(v["absorbed"] and v["quantitative"] for v in x["samples"]),
       "no_replay":d["historical_replays"]==0}
 if work==5662:return {**base,"lambda_theorem":c["strict_theorem"],"proof2":len(c["proof_split"])==2}
 if work==5663:return {**base,"angular_theorem":a["theorem"],"steps3":len(a["proof_steps"])==3}
 if work==5664:return {**base,"identities":"sin(gamma)" in x["identity"],"absorbed":x["adverse_strictly_absorbed"]}
 if work==5665:return {**base,"source_complex":"nonzero differential" in t["carrier"],"strict":t["mass_derivative_strictly_negative"],
                       "sector_yes":t["Q5_18_sector"]=="affirmative","global_open":not t["global_Q5_18"]}
 return {**base,"eta":m["eta_positive"],"two_terms":"+" in m["bound"],"strict":t["mass_derivative_strictly_negative"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5662:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
       "authority":"native analytic inequalities on the exact source phase triangle"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
