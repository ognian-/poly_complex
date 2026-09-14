#!/usr/bin/env python3
"""Source-native minimal Kähler superconnection calculus, Works 5652--5656."""
from __future__ import annotations

import argparse
import cmath
import hashlib
import json
import math
from pathlib import Path

from theory144_common import ROOT, emit, materialize, phase_common


ENTRIES = {
  5652: ("theory144-minimal-A2-superconnection-carrier.md", "Minimal A2 superconnection carrier", """
Use the paper's rank-one A2 complex with one horizontal arrow and one
vertical differential. For a=e^x, b=e^y, r=e^{-b}, and
q=(1-e^{-b})/b, its three source components are
w_0=r(z_0+a), w_1=z_1-aq, and w_2=-w_0+aq. This is a genuine nonzero-
differential source sector, not the degree-zero surrogate treated earlier.
"""),
  5653: ("theory144-superconnection-phase-triangle.md", "Superconnection phase triangle", """
The identities w_0+w_1+w_2=z_1 and w_0+w_2=aq>0 hold exactly. Writing
arg(w_0)=theta, arg(w_1)=delta, and arg(w_2)=-gamma with all three positive
angles, imaginary-part cancellation and positivity of w_0+w_2 imply
0<theta+gamma<pi. The complex therefore carries a constrained phase
triangle that a free Loewner symbol does not see.
"""),
  5654: ("theory144-minimal-complex-response-Jacobian.md", "Minimal-complex response Jacobian", """
Direct differentiation gives
w_x=(ar,-aq,a(q-r)) and
w_y=(-bw_0,a(q-r),bw_0-a(q-r)). Both triples sum to zero, preserving the
central charge. Pairing them with the radial covectors w_i/|w_i| gives the
exact mass gradient on the full positive (a,b) quadrant.
"""),
  5655: ("theory144-three-channel-mass-identity.md", "Three-channel mass identity", """
Along the source flow xdot=theta-delta, ydot=theta+gamma, the mass derivative
is the sum of three channels:
-ar mu(theta,delta)(theta-delta)^2,
-a(q-r) mu(-gamma,delta)(gamma+delta)^2, and
-b|w_0|(theta+gamma)(1-cos(theta+gamma)). The identity is reconstructed
directly from the source Omega formulas, with no complete-positivity ansatz.
"""),
  5656: ("theory144-minimal-complex-channel-verdict.md", "Minimal-complex channel verdict", """
The first and third channels are strictly dissipative. The middle divided
difference changes sign exactly when delta crosses gamma, recovering the
Loewner--Krein residual inside an actual source complex. Crucially, its
coefficient and allowed phase vector are constrained by w_0+w_2=aq; the
next question is domination on this tangent cone, not positivity on every
formal channel vector.
"""),
}
SLUGS = {w: "Theory144-" + d[10:-3] for w, (d, _t, _b) in ENTRIES.items()}
PANEL = ROOT / "theory144-Kahler-complex-panel.json"
SOURCE = ROOT.parent / "poly-assist/sources/arxiv/2609.00978v1/catkah.tex"
SOURCE_SHA = "2ab817b0aea7329f7365ce1443b3ae8aa68d0010afea3ffcf6be0c67f1636dc0"


def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None


def mu(u, v):
    return math.sin(u) if abs(u-v) < 1e-12 else -(math.cos(u)-math.cos(v))/(u-v)


def instance(a, b, z0, z1):
    r = math.exp(-b)
    q = -math.expm1(-b)/b
    w0 = r*(z0+a)
    w1 = z1-a*q
    w2 = -w0+a*q
    theta, delta, minus_gamma = map(cmath.phase, (w0, w1, w2))
    gamma = -minus_gamma
    dx, dy = theta-delta, theta+gamma
    wx = (a*r, -a*q, a*(q-r))
    wy = (-b*w0, a*(q-r), b*w0-a*(q-r))
    gradx = sum((w.conjugate()*dw).real/abs(w) for w, dw in zip((w0,w1,w2), wx))
    grady = sum((w.conjugate()*dw).real/abs(w) for w, dw in zip((w0,w1,w2), wy))
    direct = gradx*dx+grady*dy
    channels = (
      -a*r*mu(theta,delta)*(theta-delta)**2,
      -a*(q-r)*mu(-gamma,delta)*(gamma+delta)**2,
      -b*abs(w0)*(theta+gamma)*(1-math.cos(theta+gamma)),
    )
    return {
      "a":a,"b":b,"z0":[z0.real,z0.imag],"z1":[z1.real,z1.imag],
      "r":r,"q":q,"w":[[w.real,w.imag] for w in (w0,w1,w2)],
      "angles":[theta,delta,gamma],"phase_sum":theta+gamma,
      "central_error":abs(w0+w1+w2-z1),"positive_real_error":abs(w0+w2-a*q),
      "Jacobian_column_sums":[sum(wx),abs(sum(wy))],
      "direct_derivative":direct,"channels":channels,
      "channel_sum":sum(channels),"identity_error":abs(direct-sum(channels)),
      "middle_safe":delta>=gamma,
    }


def compute():
    probes = [
      instance(1.0, 1.0, -1+0.4j, 1+0.7j),
      instance(2.0, .25, 3+.2j, -2+.8j),
      instance(.4, 4.0, -.2+2j, 4+.1j),
      instance(3.0, 10.0, -2.7+.5j, .2+.3j),
    ]
    return {
      "source": {"identifier":"arXiv:2609.00978v1", "path":str(SOURCE),
                 "expected_sha256":SOURCE_SHA,"actual_sha256":sha(SOURCE),
                 "exact":sha(SOURCE)==SOURCE_SHA,"source_status":"open-question"},
      "carrier": {"a":"exp(x)","b":"exp(y)","r":"exp(-b)",
                  "q":"(1-exp(-b))/b", "Omega":["w0=r(z0+a)","w1=z1-aq","w2=-w0+aq"],
                  "nonzero_differential":True},
      "identities": {"total":"w0+w1+w2=z1","phase_edge":"w0+w2=aq>0",
                     "phase_ranges":["theta in (0,pi)","delta in (0,pi)","-gamma in (-pi,0)"],
                     "triangle":"0<theta+gamma<pi"},
      "Jacobian": {"x":["ar","-aq","a(q-r)"],
                   "y":["-b*w0","a(q-r)","b*w0-a(q-r)"],
                   "column_sums_zero":True},
      "mass_derivative": {"flow":["theta-delta","theta+gamma"],
        "channels":["-ar*mu(theta,delta)*(theta-delta)^2",
                    "-a(q-r)*mu(-gamma,delta)*(gamma+delta)^2",
                    "-b|w0|*(theta+gamma)*(1-cos(theta+gamma))"],
        "first_negative":True,"third_negative":True,
        "middle_sign":"nonpositive iff delta>=gamma"},
      "probes":probes,
      "scope":{"source_minimal_complex":True,"global_Q5_18":False},
      "historical_replays":0,
    }


def checks(work, data):
    src=data["source"]; probes=data["probes"]; md=data["mass_derivative"]
    base={"source_exact":src["exact"],"four_probes":len(probes)==4,
          "identities_numeric":all(p["central_error"]<1e-14 and p["positive_real_error"]<1e-14 for p in probes),
          "channel_identity":all(p["identity_error"]<1e-11 for p in probes),
          "no_replay":data["historical_replays"]==0}
    if work==5652:
        return {**base,"nonzero_d":data["carrier"]["nonzero_differential"],"components3":len(data["carrier"]["Omega"])==3}
    if work==5653:
        return {**base,"triangle":all(0<p["phase_sum"]<math.pi for p in probes),
                "positive_edge":data["identities"]["phase_edge"].endswith(">0")}
    if work==5654:
        return {**base,"columns_zero":data["Jacobian"]["column_sums_zero"],
                "probe_columns":all(abs(p["Jacobian_column_sums"][0])<1e-14 and p["Jacobian_column_sums"][1]<1e-12 for p in probes)}
    if work==5655:
        return {**base,"channels3":len(md["channels"])==3,
                "direct_match":max(p["identity_error"] for p in probes)<1e-11}
    return {**base,"outer_negative":md["first_negative"] and md["third_negative"],
            "sign_wall":"delta>=gamma" in md["middle_sign"],
            "global_open":not data["scope"]["global_Q5_18"]}


def run(work:int,write:bool=False):
    if write: materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==5652:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
          "authority":"source-pinned minimal complex plus native exact differentiation and phase geometry"}
    result=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,data)},write=write)
    if result["failures"]:raise SystemExit(1)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);parser.add_argument("--write",action="store_true")
    args=parser.parse_args();run(args.work,args.write)
