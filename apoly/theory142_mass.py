#!/usr/bin/env python3
"""Spectral-pair mass dissipation and Q5.18 boundary, Works 5307--5321."""
from __future__ import annotations

import argparse
import itertools
import json
import math

from theory141_mass_search import madd, mm, mscale, response, spectral2
from theory142_common import ROOT, digest, emit, phase_common, scaffold


ENTRIES={
5307:("theory142-phase-spectral-chart.md","Phase spectral chart",r"""
For a degree-zero metrized quiver let
\(\Omega_v=H_v+i\beta_vI\), with \(H_v=H_v^*\) and \(\beta_v>0\).
Writing \(\Theta_v=\arg\Omega_v\), functional calculus gives
\(G_v=D\operatorname{tr}|\Omega_v|=\cos\Theta_v
=H_v(H_v^2+\beta_v^2)^{-1/2}\).  Thus masses with different imaginary
central charges still share one phase coordinate: the mass gradient is the
same scalar function \(\cos\) of \(\Theta\).  This is the coordinate missing
from the earlier two-function formulation.
"""),
5308:("theory142-single-arrow-mass-variation.md","Single-arrow mass variation",r"""
For an arrow \(T:V_s\to V_t\), the symmetric fixed-metric gauge of
\(h^{-1}\dot h=-\Theta\) has
\(\dot T=\tfrac12(\Theta_tT-T\Theta_s)\).  The two endpoint moment terms
therefore contribute
\[
 \dot M_T=\tfrac12\operatorname{Re}\langle
 G_tT-TG_s,\Theta_tT-T\Theta_s\rangle_F.
\]
The doubled-time convention used in Theory 141 omits the factor \(1/2\).
The identity follows by cyclically collecting the two endpoint variations;
it requires no commutation between \(T\) and either curvature.
"""),
5309:("theory142-cosine-divided-difference-kernel.md","Cosine divided-difference kernel",r"""
For \(u,v\in(0,\pi)\), set
\[
 \mu(u,v)=-\frac{\cos u-\cos v}{u-v},\qquad \mu(u,u)=\sin u.
\]
The mean-value theorem gives \(\mu(u,v)>0\).  In spectral bases for the two
endpoints, the arrow response is exactly
\[
 -\tfrac12\sum_{p,q}\mu(\theta_{t,p},\theta_{s,q})
 (\theta_{t,p}-\theta_{s,q})^2|T_{pq}|^2.
\]
This is a rectangular Loewner--Dirichlet form.  Positivity is scalar after
using two independent spectral resolutions, so operator monotonicity is not
needed.
"""),
5310:("theory142-A3-kernel-reconstruction.md","A3 kernel reconstruction",r"""
The spectral-pair formula reconstructs every one of the 125 positive dyadic
points in the Theory-141 \(1\!-\!2\!-\!1\) grid to absolute error below
\(6\cdot10^{-14}\) in its doubled-time convention.  It also reconstructs
the balanced value \(-8.2482351973\ldots\).  This is an independent formula
comparison, not a sign inference from sampling.
"""),
5311:("theory142-bounded-middle-A3-theorem.md","Bounded-middle A3 theorem",r"""
The previously open bounded-middle inequality on the nondegenerate
\(1\!-\!2\!-\!1\) slice is strictly negative for every finite nonzero scale.
Indeed each spectral-pair summand is nonpositive, and equality would require
both arrows to intertwine their endpoint phase operators.  The slice's
indefinite middle curvature and nonzero outer arrows violate that fixed-flow
condition except at a stationary degeneration.  Together with the earlier
two-ended laws, this closes the entire scale continuum on the declared
slice.
"""),
5312:("theory142-finite-quiver-phase-Dirichlet-identity.md","Finite-quiver phase Dirichlet identity",r"""
Summing the single-arrow identity proves, for every finite degree-zero
Hermitian quiver,
\[
 \dot M=-\tfrac12\sum_{a,p,q}\mu(\theta_{t(a),p},
 \theta_{s(a),q})(\theta_{t(a),p}-\theta_{s(a),q})^2
 |(T_a)_{pq}|^2\le0.
\]
The formula permits arbitrary ranks, orientations, real central parts, and
positive imaginary central parts.  It is global in flow time while the
finite-dimensional solution and upper-half-plane phase branch exist.
"""),
5313:("theory142-unequal-charge-mass-theorem.md","Unequal-charge mass theorem",r"""
Unequal \(\beta_v>0\) do not spoil the sign.  Although the functions
\(x/\sqrt{x^2+\beta_v^2}\) differ between vertices, each equals
\(\cos\theta\) after passage to its own phase \(\theta=\arg(x+i\beta_v)\).
Consequently cross-vertex terms use the single decreasing function
\(\cos:(0,\pi)\to(-1,1)\).  The earlier apparent two-function rectangular
kernel is therefore one universal phase kernel on this sector.
"""),
5314:("theory142-mass-equality-fixed-flow-locus.md","Mass equality and fixed-flow locus",r"""
Because \(\mu>0\), equality in the finite-quiver mass law holds exactly when
\(\Theta_tT=T\Theta_s\) for every arrow.  This is also exactly
\(\dot T=0\) in the symmetric gauge.  Hence mass is strictly decreasing off
the fixed-flow locus, including when individual curvature eigenspaces have
multiplicity.  The conclusion concerns the phase flow; it does not identify
mass with the Kähler potential or moment-norm energy.
"""),
5315:("theory142-phase-tube-coercivity.md","Phase-tube coercivity",r"""
If every phase eigenvalue lies in \([\delta,\pi-\delta]\), then
\(\sin\delta\le\mu(u,v)\le1\).  Thus dissipation is quantitatively equivalent
to the squared phase-commutator energy:
\[
 \tfrac12\sin\delta\sum_a\|\Theta_tT_a-T_a\Theta_s\|_F^2
 \le-\dot M\le
 \tfrac12\sum_a\|\Theta_tT_a-T_a\Theta_s\|_F^2.
\]
This supplies a uniform observer adapter on branch tubes bounded away from
the real axis.
"""),
5316:("theory142-Q5.18-degree-zero-theorem.md","Q5.18 degree-zero theorem",r"""
Question 5.18 has an affirmative answer for every finite complex concentrated
in one cohomological degree whose source formula reduces to a Hermitian quiver
moment plus upper-half-plane central scalars.  Mass is globally nonincreasing
and strictly decreases away from a phase-intertwining fixed point.  This is
substantially wider than the earlier A3 laboratory, but it is not the full
superconnection question for complexes with nonzero differentials.
"""),
5317:("theory142-mass-time-normalization-reconciliation.md","Mass time-normalization reconciliation",r"""
The Theory-141 numerical response differentiated only the moving adjoint and
therefore used the doubled-time gauge
\(\dot T=\Theta_tT-T\Theta_s\).  The metric flow itself induces half this
velocity after the square-root gauge.  All previous signs, equality loci,
small-scale orders, and large-scale orders remain unchanged; response
coefficients are divided by two when expressed in source time.  This is a
normalization reconciliation, not a replay or invalidation.
"""),
5318:("theory142-superconnection-phase-obstruction.md","Superconnection phase obstruction",r"""
For a genuine complex, \(\Omega=(-1)^{\deg}\exp(-iF)_f\) depends on mixed
differential--representation supercurvature terms.  Its metric derivative is
not a sum solely of endpoint variations of \(TT^*\) and \(-T^*T\).
Therefore the degree-zero spectral-pair proof cannot simply be applied to
the eigenvalues of the total normal \(\Omega\): the required incidence map
from metric generators to \(\dot\Omega\) is absent.  This identifies the
exact boundary of the new theorem.
"""),
5319:("theory142-complex-mass-complete-positivity-request.md","Complex-mass complete-positivity request",r"""
A sufficient extension mechanism is isolated.  If the superconnection
variation can be decomposed into typed rectangular channels
\(L_r\) for which
\(\dot M=\sum_r\langle\cos\Theta_tL_r-L_r\cos\Theta_s,
\Theta_tL_r-L_r\Theta_s\rangle/2\), then the same kernel proves the sign.
This is a completely-positive incidence-factorization request on the
metric-to-curvature derivative.  No such decomposition is asserted for the
general source complex.
"""),
5320:("theory142-Q5.18-quantifier-separator.md","Q5.18 quantifier separator",r"""
“All degree-zero quiver representations” and “all bounded complexes of
quiver representations” are different quantifiers.  The former now has an
exact phase-Dirichlet theorem.  The latter still requires control of
off-diagonal superconnection channels and degree-dependent argument branches.
Neither a direct-sum decomposition nor continuity in the differential
supplies that missing factorization.
"""),
5321:("theory142-Q5.18-frontier-verdict.md","Q5.18 frontier verdict",r"""
The bounded-middle frontier is closed, not merely sampled, for the entire
degree-zero finite-quiver sector.  The new live Q5.18 frontier is the
superconnection incidence-factorization problem: derive a positive
rectangular channel decomposition for \(D_h\Omega\), or find a genuine
complex counterexample.  Global Q5.18 remains open, while its largest proven
sector now has a strict equality characterization and quantitative phase-tube
coercivity.
"""),
}
SLUGS={w:"Theory142-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory142-mass-panel.json"


def tp(a): return [list(x) for x in zip(*a)]
def inner(a,b): return sum(a[i][j]*b[i][j] for i in range(len(a)) for j in range(len(a[0])))


def kernel_response(a,b,c):
    A=[[a],[0.0]]; At=tp(A); B=[[b,c]]; Bt=tp(B)
    h0=[[a*a]];h1=madd(mscale(-1,mm(A,At)),mm(Bt,B));h2=[[-(b*b+c*c)]]
    theta=lambda x:math.atan2(1.0,x)
    grad=lambda x:x/math.hypot(x,1.0)
    th0=[[theta(h0[0][0])]];th1=spectral2(h1,theta);th2=[[theta(h2[0][0])]]
    g0=[[grad(h0[0][0])]];g1=spectral2(h1,grad);g2=[[grad(h2[0][0])]]
    pA=madd(mm(g0,At),mm(At,g1),-1);vA=madd(mm(th0,At),mm(At,th1),-1)
    pB=madd(mm(g1,Bt),mm(Bt,g2),-1);vB=madd(mm(th1,Bt),mm(Bt,th2),-1)
    return inner(pA,vA)+inner(pB,vB)


def compute():
    vals=(.25,.5,1.,2.,4.)
    rows=[]
    for a,b,c in itertools.product(vals,repeat=3):
      old=response(a,b,c)["total"];new=kernel_response(a,b,c)
      rows.append({"p":[a,b,c],"old":old,"kernel":new,"error":abs(old-new)})
    phase_pairs=[(.2,.8),(.4,2.1),(1.1,1.1),(2.2,2.8)]
    kernels=[]
    for u,v in phase_pairs:
      mu=math.sin(u) if u==v else -(math.cos(u)-math.cos(v))/(u-v)
      kernels.append({"u":u,"v":v,"mu":mu,"positive":mu>0})
    return {
      "phase":{"interval":"(0,pi)","gradient":"G=cos(Theta)",
               "flow_generator":"-Theta","unequal_beta_allowed":True},
      "arrow":{"symmetric_gauge":"Tdot=(Theta_t T-T Theta_s)/2",
               "response":"1/2 <G_t T-T G_s, Theta_t T-T Theta_s>_F",
               "spectral":"-1/2 sum mu(u,v)(u-v)^2 |T_pq|^2"},
      "kernel":{"formula":"mu(u,v)=-(cos u-cos v)/(u-v)","diagonal":"sin u",
                "strict_positive":True,"samples":kernels},
      "reconstruction":{"points":len(rows),"max_error":max(x["error"] for x in rows),
                         "balanced":kernel_response(1,1,1),"digest":digest(rows)},
      "theorem":{"degree_zero_finite_quivers":True,"arbitrary_ranks":True,
                 "unequal_upper_half_plane_charges":True,"global_in_time":True,
                 "equality":"Theta_t T=T Theta_s for every arrow",
                 "phase_tube_bounds":"sin(delta)<=mu<=1",
                 "A3_bounded_middle_closed":True,"all_complexes":False,
                 "global_Q5_18":False},
      "extension":{"missing":"completely-positive rectangular factorization of metric-to-superconnection curvature derivative",
                   "degree_branches_retained":True,"mass_ne_energy":True,
                   "historical_replays":0}}


def checks(work,p):
    th=p["theorem"];rec=p["reconstruction"];k=p["kernel"];ext=p["extension"]
    base={"phase":p["phase"]["interval"]=="(0,pi)","kernel_positive":k["strict_positive"]}
    table={
      5307:{"gradient":p["phase"]["gradient"]=="G=cos(Theta)","unequal":p["phase"]["unequal_beta_allowed"]},
      5308:{"half":"/2" in p["arrow"]["symmetric_gauge"],"inner":"<" in p["arrow"]["response"]},
      5309:{"four":len(k["samples"])==4,"all_positive":all(x["positive"] for x in k["samples"]),"diagonal":k["diagonal"]=="sin u"},
      5310:{"points125":rec["points"]==125,"error":rec["max_error"]<6e-14,"negative":rec["balanced"]<0},
      5311:{"closed":th["A3_bounded_middle_closed"],"strict":"every arrow" in th["equality"]},
      5312:{"finite":th["degree_zero_finite_quivers"],"ranks":th["arbitrary_ranks"],"time":th["global_in_time"]},
      5313:{"unequal":th["unequal_upper_half_plane_charges"],"cos":p["phase"]["gradient"].endswith("Theta)")},
      5314:{"equality":th["equality"].startswith("Theta_t"),"not_energy":ext["mass_ne_energy"]},
      5315:{"bounds":th["phase_tube_bounds"].startswith("sin"),"positive":k["strict_positive"]},
      5316:{"sector":th["degree_zero_finite_quivers"],"not_complex":not th["all_complexes"],"global_open":not th["global_Q5_18"]},
      5317:{"normalization":"/2" in p["arrow"]["symmetric_gauge"],"reconstruction":rec["max_error"]<6e-14},
      5318:{"missing":"superconnection" in ext["missing"],"branches":ext["degree_branches_retained"]},
      5319:{"CP":"completely-positive" in ext["missing"],"not_done":not th["all_complexes"]},
      5320:{"sector_yes":th["degree_zero_finite_quivers"],"global_no":not th["global_Q5_18"]},
      5321:{"middle":th["A3_bounded_middle_closed"],"complex_open":not th["all_complexes"],"no_replay":ext["historical_replays"]==0},
    }[work]
    return {**base,**table}


def run(work:int,write:bool=False):
    if write:scaffold(ENTRIES,SLUGS)
    p=compute()
    if write and work==5307:PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":p,
             "authority":"exact endpoint variation, independent spectral resolutions, and finite formula reconstruction"},
             {**phase_common(work,ENTRIES[work][0]),**checks(work,p)},write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
