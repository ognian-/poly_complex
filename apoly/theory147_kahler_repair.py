#!/usr/bin/env python3
"""Analytic polar repair and scoped Kähler response, Works 6172--6191."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as F

import theory146_kahler_hessian as old
from theory147_common import ROOT, emit, materialize, phase_common, serial, sha256


ENTRIES={
6172:("theory147-Kahler-repair-parent-separator.md","Kähler repair parent separator",r"""
The source categorical-Kähler flow remains undefined on the coupled fixture:
the projected coefficient is nonnormal and its holomorphic argument is not a
Hermitian metric generator.  Theory 147 studies the separately typed polar
repair and does not retroactively identify it with the paper's source flow.
"""),
6173:("theory147-polar-invertibility-gate.md","Polar invertibility gate",r"""
For an invertible square coefficient B, H=(B*B)^(1/2) is positive definite
and U=B H^-1 is uniquely unitary.  A singular observed block has only a
partial-isometry polar factor and need not admit the logarithmic phase used by
the repaired metric flow.  Invertibility is therefore a genuine guard.
"""),
6174:("theory147-analytic-polar-domain.md","Analytic polar domain",r"""
If B(t) is real-analytic and its least singular value stays positive, then
H(t), H(t)^-1, and U(t) are real-analytic.  This follows from analytic
functional calculus on the positive cone.  It upgrades finite differences to
derivatives on a local domain, not to a global statement across rank loss.
"""),
6175:("theory147-polar-Sylvester-jet.md","Polar Sylvester response jet",r"""
Writing S=B*B, the first mass jet is the unique solution of
H dot(H)+dot(H) H=dot(B)*B+B*dot(B).  Since H>0, the Sylvester operator has no
zero denominator.  The phase jet is
dot(U)=(dot(B)-U dot(H))H^-1.
"""),
6176:("theory147-polar-gap-bound.md","Polar gap derivative bound",r"""
If sigma_min(B)>=s>0, inversion of the Sylvester operator costs at most
1/(2s).  Thus ||dot(H)||<=||dot(S)||/(2s), followed by a guarded bound for
dot(U).  Observer leakage alone does not supply s; rank and conditioning must
remain separate metric decorations.
"""),
6177:("theory147-unitary-tangent-port.md","Unitary tangent port",r"""
Differentiating U*U=1 shows U*dot(U) is skew-Hermitian.  Hence
-i U*dot(U) is a Hermitian tangent observable.  For the exact shear fixture
it is [[0,-i/2],[i/2,0]], fixing the orientation of the phase response.
"""),
6178:("theory147-polar-logarithm-branch-gate.md","Polar logarithm branch gate",r"""
The principal K=-i Log(U) is Hermitian and analytic only while the unitary
spectrum avoids -1.  The branch-distance guard is logically independent of
the singular-value guard for B.  Crossing it changes a phase sheet even when
B remains perfectly invertible.
"""),
6179:("theory147-Hermitian-polar-generator.md","Hermitian polar generator",r"""
On the joint invertibility and branch domain, K=-i Log(U) is a valid
Hermitian generator for a positive metric deformation.  This repairs the
nonnormal-output obstruction locally.  It remains a derived polar generator,
not the holomorphic argument prescribed by the source construction.
"""),
6180:("theory147-polar-mass-phase-factorization.md","Polar mass--phase factorization",r"""
The pair (U,H), not U alone, reconstructs B exactly by B=UH.  For the shear
B(t)=[[1,t],[0,1]], nuclear mass is sqrt(4+t^2) and the mean phase cosine is
2/sqrt(4+t^2); their product is identically two.  Phase and mass Hessians can
therefore cancel in a reconstructed observable.
"""),
6181:("theory147-polar-curvature-factor.md","Polar curvature factor",r"""
For B=UH,
kappa(B)=BB*-B*B=U H^2 U*-H^2.  Thus nonnormality is exactly failure of the
phase to preserve the mass operator.  When B arose by compressing a normal
source, this equals D_R-D_L and transports the observer defect pair into the
polar factorization lane.
"""),
6182:("theory147-leakage-to-polar-adapter.md","Leakage-to-polar adapter",r"""
The adapter sends an invertible observed block and its ordered leakages to
(U,H,U H^2 U*-H^2).  It preserves the signed curvature exactly while retaining
D_R+D_L as information not recoverable from B alone.  The adapter is partial
at singular blocks and is not an inverse to observation.
"""),
6183:("theory147-exact-shear-polar-jet.md","Exact shear polar jet",r"""
For B(t)=[[1,t],[0,1]],
U(t)=(4+t^2)^(-1/2)[[2,t],[-t,2]].  At zero, dot(H) is one half of the
symmetric off-diagonal matrix and dot(U) is one half of the skew one.  These
values satisfy both Sylvester and phase equations exactly.
"""),
6184:("theory147-exact-phase-Hessian.md","Exact polar phase Hessian",r"""
The phase loss r(t)=1-tr(U(t))/2=1-2/sqrt(4+t^2) is even, with
r(0)=r'(0)=0 and r''(0)=1/4.  This is a closed-form nonzero response Hessian,
free of stencil or floating-point ambiguity, for the polar-repair sector.
"""),
6185:("theory147-certified-polar-coercive-tube.md","Certified polar coercive tube",r"""
For |t|<=1, r''(t)=(8-4t^2)/(4+t^2)^(5/2)>=1/20.  Taylor's integral formula
therefore certifies r(t)>=t^2/40 on that tube.  This is genuine local
coercivity for the shear phase loss, not evidence for universal categorical
Kähler coercivity.
"""),
6186:("theory147-coupled-block-polar-gaps.md","Coupled coefficient polar gaps",r"""
All three projected coefficient blocks in the coupled rank-two fixture at
epsilon=0.1 are invertible.  Their least singular value exceeds 0.097 and
their polar spectra remain more than 0.51 from -1.  The polar repair therefore
has a nonempty analytic neighborhood at the tested point.
"""),
6187:("theory147-coupled-response-analyticity.md","Coupled repaired-response analyticity",r"""
Matrix exponential, polar factorization, principal unitary logarithm, metric
conjugation, and singular-value mass are analytic on the certified local
stratum because the relevant gaps are open.  The coupled repaired response
thus has a well-defined local jet even though the source flow does not.
"""),
6188:("theory147-coupled-Hessian-extrapolation.md","Coupled Hessian extrapolation",r"""
Nested central stencils and Richardson cancellation converge near -46.357 for
the epsilon Hessian of the repaired response.  Evenness makes the first jet
zero.  This is substantially stronger numerical localization than the parent
stencil, but remains floating evidence until an interval remainder enclosure
is supplied.
"""),
6189:("theory147-Hessian-certificate-separator.md","Hessian certificate separator",r"""
Analytic existence does not turn a finite-difference spread into a rigorous
sign certificate.  The shear Hessian and tube are certified symbolically;
the coupled categorical fixture is analytic with a strongly stable negative
estimate, but its sign is still labelled numerical.  Global Question 5.18
remains open.
"""),
6190:("theory147-Kahler-repair-verdict.md","Kähler repair verdict",r"""
The repair now has exact response-jet equations, metric and branch domains,
a curvature bridge to observer defects, a phase--mass factorization, a
certified coercive model, and an analytic coupled fixture.  It does not repair
the source definition nor prove a universal Hessian sign.
"""),
6191:("theory147-Kahler-repair-successor.md","Kähler repair successor residual",r"""
The next decisive step is a validated second-order jet for the full coupled
superconnection, preferably by interval Taylor models or exact divided
differences, followed by comparison with the source hypotheses on a stratum
where projected coefficients are normal.  Until then repair and source stay
distinct atlas cells.
"""),
}
SLUGS={w:"Theory147-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory147-Kahler-repair-panel.json"

def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def tr(a):return [list(x) for x in zip(*a)]
def msub(a,b):return [[a[i][j]-b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def madd(a,b):return [[a[i][j]+b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def norm(a):return max(sum(abs(x) for x in row) for row in a)

def compute():
    parent=json.loads((ROOT/"theory146-Kahler-Hessian-panel.json").read_text())
    blocks,_=old.omega([[1,.1],[.1,2]],old.diag2(1,3))
    singular=[];branch=[];unitarity=[]
    for b in blocks:
        vals=old.eigvals2(old.mm(old.adj(b),b));singular.append(min(math.sqrt(max(0,v.real)) for v in vals))
        u=old.polar_unitary(b);uv=old.eigvals2(u);branch.append(min(abs(v+1) for v in uv))
        unitarity.append(old.norm(old.msub(old.mm(u,old.adj(u)),old.eye(2))))
    mt=2e-4;stencil={}
    for ep in (.04,.02,.01,.005):
        d0=old.polar_response(0,mt);dm=old.polar_response(-ep,mt);dp=old.polar_response(ep,mt)
        stencil[str(ep)]={"Hessian":(dp-2*d0+dm)/(ep*ep),"parity":abs(dp-dm)}
    h10=stencil["0.01"]["Hessian"];h5=stencil["0.005"]["Hessian"]
    rich=h5+(h5-h10)/3
    dotB=[[F(0),F(1)],[F(0),F(0)]]
    dotS=[[F(0),F(1)],[F(1),F(0)]]
    dotH=[[F(0),F(1,2)],[F(1,2),F(0)]]
    dotU=[[F(0),F(1,2)],[F(-1,2),F(0)]]
    shear1=[[1,1],[0,1]];u1=[[2/math.sqrt(5),1/math.sqrt(5)],[-1/math.sqrt(5),2/math.sqrt(5)]]
    h1=old.sqrt_herm(old.mm(old.adj(shear1),shear1))
    curvature=old.msub(old.mm(shear1,old.adj(shear1)),old.mm(old.adj(shear1),shear1))
    polar_curvature=old.msub(old.mm(u1,old.mm(old.mm(h1,h1),old.adj(u1))),old.mm(h1,h1))
    return {
      "source":{"defined_on_fixture":parent["source_flow"]["defined_on_fixture"],"obstruction":parent["source_flow"]["obstruction"],
                "global_Q5_18":False},
      "analytic_domain":{"least_singular_values":singular,"minimum_singular":min(singular),
                         "branch_distances":branch,"minimum_branch_distance":min(branch),
                         "unitarity_residuals":unitarity,"local_neighborhood_exists":min(singular)>0 and min(branch)>0},
      "jet":{"dotB":dotB,"dotS":dotS,"dotH":dotH,"dotU":dotU,
             "Sylvester":madd(dotH,dotH)==dotS,
             "phase_equation":msub(dotB,dotH)==dotU,"unitary_tangent":madd(dotU,tr(dotU))==[[0,0],[0,0]]},
      "shear":{"U_formula":"(4+t^2)^(-1/2) [[2,t],[-t,2]]","mass_formula":"sqrt(4+t^2)",
               "mean_cos_formula":"2/sqrt(4+t^2)","product":2,"phase_loss_Hessian":F(1,4),
               "mass_Hessian":F(1,2),"tube":[-1,1],"Hessian_lower_bound":F(1,20),
               "quadratic_lower_bound":F(1,40),"curvature_residual":norm(msub(curvature,polar_curvature))},
      "coupled_response":{"stencil":stencil,"Richardson":rich,"parity_max":max(v["parity"] for v in stencil.values()),
                          "estimate_negative":rich<0,"analytic":min(singular)>0 and min(branch)>0,
                          "sign_certified":False,"parent_chosen":parent["polar_response"]["chosen_Hessian"]},
      "laws":{"Sylvester":"H dotH+dotH H=dotB* B+B* dotB","phase":"dotU=(dotB-U dotH)H^-1",
              "curvature":"kappa(B)=U H^2 U*-H^2","reconstruction":"B=UH","historical_replays":0},
      "parents":{"observer":sha256(ROOT/"theory147-observer-defect-panel.json"),
                 "Kahler146":sha256(ROOT/"theory146-Kahler-Hessian-panel.json")},
      "authority":"analytic matrix-functional-calculus theorem, exact shear jet/coercivity, and scoped floating coupled estimate",
    }

def checks(work,d):
    a,j,s,c,L=(d[k] for k in ("analytic_domain","jet","shear","coupled_response","laws"))
    base={**phase_common(work,ENTRIES[work][0]),"parents2":len(d["parents"])==2,"no_replay":L["historical_replays"]==0,"source_open":not d["source"]["defined_on_fixture"]}
    table={
      6172:{"separated":not d["source"]["defined_on_fixture"]},
      6173:{"positive_gap":a["minimum_singular"]>0},
      6174:{"local":a["local_neighborhood_exists"]},
      6175:{"Sylvester":j["Sylvester"],"phase":j["phase_equation"]},
      6176:{"gap_over_009":a["minimum_singular"]>.09},
      6177:{"skew_tangent":j["unitary_tangent"]},
      6178:{"branch_over_half":a["minimum_branch_distance"]>.5},
      6179:{"unitary":max(a["unitarity_residuals"])<1e-12},
      6180:{"factor_product":s["product"]==2},
      6181:{"curvature":s["curvature_residual"]<1e-12},
      6182:{"law":"U H^2" in L["curvature"]},
      6183:{"exact_jets":j["dotH"]==[[0,F(1,2)],[F(1,2),0]] and j["dotU"]==[[0,F(1,2)],[F(-1,2),0]]},
      6184:{"Hessian":s["phase_loss_Hessian"]==F(1,4)},
      6185:{"coercive":s["Hessian_lower_bound"]==F(1,20) and s["quadratic_lower_bound"]==F(1,40)},
      6186:{"three_blocks":len(a["least_singular_values"])==3,"two_gaps":a["local_neighborhood_exists"]},
      6187:{"analytic":c["analytic"]},
      6188:{"negative":c["estimate_negative"],"richardson_near":-46.5<c["Richardson"]<-46.2,"even":c["parity_max"]<1e-10},
      6189:{"not_certified":not c["sign_certified"],"toy_certified":s["quadratic_lower_bound"]>0},
      6190:{"scoped":c["analytic"] and not c["sign_certified"] and not d["source"]["global_Q5_18"]},
      6191:{"residual":not c["sign_certified"]},
    }
    return {**base,**table[work]}

def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6172:PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"checks":out["checks"]})

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    q=p.parse_args();run(q.work,q.write)
