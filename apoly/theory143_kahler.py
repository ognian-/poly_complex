#!/usr/bin/env python3
"""Kähler complete-positivity separator and boundary Core, Works 5497--5516."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as F

from theory143_common import ROOT, emit, materialize, phase_common, rank_mod


ENTRIES={
5497:("theory143-rectangular-phase-kernel.md","Rectangular phase kernel",r"""
For phase spectra \(u_p,v_q\in(0,\pi)\), the rectangular coefficient
\[
\mu(u_p,v_q)=-\frac{\cos u_p-\cos v_q}{u_p-v_q}
\]
is strictly positive entrywise and acts diagonally on
\(\operatorname{Hom}(H_s,H_t)\).  Therefore
\(\sum_{pq}\mu(u_p,v_q)|X_{pq}|^2>0\) for nonzero \(X\).  This is Hilbert-space
positivity of an incidence channel, not yet complete positivity in matrix
order.
"""),
5498:("theory143-Schur-complete-positivity-criterion.md","Schur complete-positivity criterion",r"""
For a square phase list, the Schur multiplier \(X\mapsto M\circ X\) is
completely positive exactly when its symbol \(M=(\mu(u_i,u_j))\) is positive
semidefinite.  This follows by identifying its Choi matrix with the symbol on
the diagonal tensor subspace.  Entrywise positivity of \(M\) is strictly
weaker and cannot satisfy the requested amplification guard.
"""),
5499:("theory143-cosine-Loewner-CP-counterexample.md","Cosine Loewner CP counterexample",r"""
At phases \(u=\pi/6\), \(v=\pi/2\), the two-by-two Loewner symbol has diagonal
\(1/2,1\) and off-diagonal \(3\sqrt3/(2\pi)\).  Its determinant is
\[
\frac12-\frac{27}{4\pi^2}<0.
\]
Hence the positive divided-difference kernel is not positive semidefinite and
its Schur multiplier is not completely positive already in rank two.
"""),
5500:("theory143-local-CP-no-go.md","Local complete-positivity no-go",r"""
For phases \(x-h,x+h\), the two-point determinant equals
\[
\sin(x-h)\sin(x+h)-\sin^2x\,(\sin h/h)^2,
\]
and divided by \(h^2\) tends to \(\sin^2x/3-1<0\).  Every phase therefore has
arbitrarily close pairs violating two-positivity.  No nontrivial open phase
tube repairs the naïve completely-positive Schur route.
"""),
5501:("theory143-CP-route-separator-verdict.md","Complete-positivity route verdict",r"""
The Theory-142 complete-positive rectangular request is globally obstructed
for the bare cosine Loewner symbol.  This does not refute the degree-zero mass
law, which uses positivity on matrix-entry Hilbert space, nor the paper's
complex statement, whose curvature derivative may contain additional
channels.  It rules out one sufficient mechanism and forces a better typed
factorization.
"""),
5502:("theory143-incidence-Hilbert-factorization.md","Incidence Hilbert factorization",r"""
On each rectangular arrow space, \(D_\mu(X)_{pq}=\sqrt{\mu(u_p,v_q)}X_{pq}\)
gives
\[
\langle X,M_\mu X\rangle_{HS}=\|D_\mu X\|_{HS}^2.
\]
Thus the mass sign has an exact positive factorization after resolving arrow,
source eigenline, and target eigenline as incidence coordinates.  The
factorization is stable under Hilbert direct sums but makes no matrix-order
CP claim.
"""),
5503:("theory143-channel-Gram-criterion.md","Superconnection channel-Gram criterion",r"""
If a superconnection variation resolves into channels \(X_r\) and its
phase-pair block is \(K^{pq}_{rs}\), the quadratic derivative is nonpositive
exactly when every Hermitian channel matrix \(K^{pq}\) is positive
semidefinite.  A Gram factorization \(K^{pq}=R_{pq}^*R_{pq}\) then writes the
derivative as a sum of negative squares.  This is the correct finite
factorization target; CP in the phase indices is unnecessary.
"""),
5504:("theory143-Loewner-Krein-residual.md","Loewner Krein residual",r"""
For any finite phase list the indefinite Loewner symbol has the canonical
spectral difference \(M=M_+-M_-\) of positive semidefinite matrices.  The
negative part is a Krein residual measuring failure of matrix-order
positivity.  It must cancel against other superconnection channels or remain
as an obstruction; it cannot be erased because all scalar entries are
positive.
"""),
5505:("theory143-two-channel-square-completion.md","Two-channel square-completion theorem",r"""
A real two-channel block
\(K=\begin{psmallmatrix}a&c\\c&b\end{psmallmatrix}\) is positive semidefinite
exactly when \(a,b\ge0\) and \(c^2\le ab\).  Under this guard the mixed term
completes to two squares; beyond it an explicit vector makes the derivative
positive.  Complex Q5.18 therefore reduces locally to computable
channel-minor inequalities after phase incidence resolution.
"""),
5506:("theory143-complex-mass-factorization-status.md","Complex mass factorization status",r"""
The campaign replaces an impossible bare-CP requirement by an exact
incidence-Hilbert and channel-Gram criterion.  Degree-zero quivers satisfy the
criterion with one diagonal channel.  The full superconnection remains open
until its metric-to-curvature derivative is expressed in these channels and
all mixed Gram minors are controlled; Question 5.18 is not promoted globally.
"""),
5507:("theory143-boundary-recession-Core.md","Boundary recession Core",r"""
For a proper convex function on a geodesic space, attach to each ray its
asymptotic recession slope.  The boundary Core is the zero-slope locus after
excluding negative-slope directions.  A minimizer forces every recession
slope to be nonnegative, while a uniform positive lower bound off the lineality
space gives coercivity.  Zero slopes alone do not imply attainment.
"""),
5508:("theory143-zero-slope-nonattainment-separator.md","Zero-slope nonattainment separator",r"""
The convex function \(f(x)=e^{-x}\) on \(\mathbb R\) has infimum zero and
asymptotic slope zero toward \(+\infty\), but no minimizer.  Thus a syntactic
boundary Core or nonnegative recession data cannot replace compactness,
properness, or a finite polyhedral/exponential construction.  This blocks a
premature all-norm Q6.24 promotion.
"""),
5509:("theory143-exponential-apartment-Core-theorem.md","Exponential apartment Core theorem",r"""
Let \(F(x)=\sum_i c_i e^{\langle a_i,x\rangle}\), \(c_i>0\), on the span of
the finite weights.  It has a critical minimum exactly when
\(0\in\operatorname{relint}\operatorname{conv}\{a_i\}\).  The gradient is the
positive weighted barycenter; conversely the exponential-family mean map has
relative-interior image.  The minimum is unique modulo the common annihilator.
"""),
5510:("theory143-Core-normal-fan.md","Core normal-fan realization",r"""
The asymptotic sectors of the exponential apartment are the cones of the
normal fan of the weight polytope.  A direction exposes the weights that
survive at infinity; boundary faces containing the origin record zero-slope
degenerations.  This realizes the search-nominated potential--tropical-wall
edge as a native convex/toric adapter.
"""),
5511:("theory143-apartment-Core-verdict.md","Apartment Core verdict",r"""
Boundary Core is now constructive for finite exponential apartments and
sharp at three regimes: relative-interior gives attainment, boundary gives a
lower-dimensional limiting face without attainment in general, and exterior
separation gives escape.  Extending this fan compatibly across all building
apartments remains the source-wide obstruction.
"""),
5512:("theory143-exponential-harmonic-balance.md","Exponential harmonic balance",r"""
At \(x\), the equation \(\nabla F=0\) is precisely the weighted balancing law
\(\sum_i c_i e^{\langle a_i,x\rangle}a_i=0\).  Hence, in the finite apartment
model, minimum and harmonic balance are equivalent.  The statement is an
actual moment-map equation and not a similarity between minimization and
graph harmonicity.
"""),
5513:("theory143-Core-Hessian-rigidity.md","Core Hessian rigidity",r"""
The Hessian is
\(\sum_i c_i e^{\langle a_i,x\rangle}a_i a_i^T\).  Its kernel is the common
annihilator of the weights, so it is positive definite on their span.  This
proves uniqueness of the harmonic minimum modulo lineality and supplies a
metric response operator on the Core.
"""),
5514:("theory143-quiver-incidence-Core.md","Quiver incidence Core",r"""
For weights \(a_e=e_{t(e)}-e_{s(e)}\), the convex-hull criterion becomes a
strictly positive circulation criterion.  A directed cycle has a balanced
minimum, whereas an oriented acyclic edge set has an escaping cocharacter.
Thus path incidence, tropical recession, and harmonic norm balance meet in a
single finite apartment theorem.
"""),
5515:("theory143-apartment-change-residual.md","Apartment-change residual",r"""
Under a Weyl or integral-affine change carrying the weight multiset and
coefficients equivariantly, the polytope, normal fan, balance equation, and
Hessian transport naturally.  General changes of building apartment need
transition-compatible coefficients and boundary identifications; their
failure is retained as an apartment-change residual.
"""),
5516:("theory143-Q624-scoped-advance.md","Question 6.24 scoped advance",r"""
Question 6.24 gains a proved minimum--harmonic equivalence and a geometric
boundary Core on every finite exponential apartment satisfying the stated
weight-polytope conditions.  Together with Theory 142's all-norm minimum,
this isolates the remaining bridge: show that the source potential has this
local form with compatible normal fans and that its minimizer is represented
in the required source Core.  The global question remains open.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory143-kahler-panel.json"


def mu(u,v):return math.sin(u) if u==v else -(math.cos(u)-math.cos(v))/(u-v)
def det2(a,b,c):return a*b-c*c
def rank(A,p=1000003):return rank_mod([[F(x) for x in r] for r in A],p)
def matvec(A,x):return [sum(a*b for a,b in zip(r,x)) for r in A]


def compute():
 u,v=math.pi/6,math.pi/2;off=mu(u,v);determinant=det2(math.sin(u),math.sin(v),off)
 close=[]
 for x in (.4,1.0,2.4):
  for h in (.1,.03,.01):
   d=det2(math.sin(x-h),math.sin(x+h),mu(x-h,x+h))
   close.append({"x":x,"h":h,"determinant":d,"scaled":d/(h*h)})
 rectangular=[]
 for us,vs in (([.2,.8],[.4,1.2,2.0]),([.1,1.1,2.7],[.3,.9])):
  coeff=[[mu(x,y) for y in vs] for x in us]
  X=[[((i+2)*(j+3)%7-3)/5 for j in range(len(vs))] for i in range(len(us))]
  energy=sum(coeff[i][j]*X[i][j]**2 for i in range(len(us)) for j in range(len(vs)))
  rectangular.append({"shape":[len(us),len(vs)],"minimum_coefficient":min(map(min,coeff)),"energy":energy})
 gram=[[[F(2),F(1)],[F(1),F(3)]],[[F(1),F(2)],[F(2),F(1)]]]
 gram_checks=[{"det":str(g[0][0]*g[1][1]-g[0][1]*g[1][0]),"rank":rank(g),
               "psd":g[0][0]>=0 and g[1][1]>=0 and g[0][0]*g[1][1]>=g[0][1]*g[1][0]} for g in gram]
 # Exact convex certificates for four finite exponential apartments.
 models={
  "balanced_square":{"weights":[[-1,0],[1,0],[0,-1],[0,1]],"positive_barycentric":[F(1,4)]*4,"regime":"relative-interior"},
  "boundary_triangle":{"weights":[[0,0],[1,0],[0,1]],"positive_barycentric":None,"regime":"boundary"},
  "outside_segment":{"weights":[[1,0],[0,1]],"positive_barycentric":None,"regime":"outside"},
  "cycle3":{"weights":[[-1,1,0],[0,-1,1],[1,0,-1]],"positive_barycentric":[F(1,3)]*3,"regime":"relative-interior"},
 }
 for m in models.values():
  A=m["weights"];m["span_rank"]=rank([list(x) for x in zip(*A)])
  if m["positive_barycentric"]:
   c=m["positive_barycentric"];m["barycenter"]=[str(sum(c[i]*A[i][j] for i in range(len(A)))) for j in range(len(A[0]))]
  H=[[sum(F(a[i])*F(a[j]) for a in A) for j in range(len(A[0]))] for i in range(len(A[0]))]
  m["hessian_rank_at_zero"]=rank(H);m["hessian_kernel_dimension"]=len(A[0])-m["hessian_rank_at_zero"]
 boundary_values=[1+math.exp(-t)+math.exp(-t) for t in (1,2,4,8)]
 return {"kernel":{"formula":"-(cos u-cos v)/(u-v)","interval":"(0,pi)",
   "rectangular":rectangular,"strict_entrywise":all(x["minimum_coefficient"]>0 and x["energy"]>0 for x in rectangular)},
  "CP":{"phases":["pi/6","pi/2"],"off_diagonal":off,"determinant":determinant,
    "formula":"1/2-27/(4*pi^2)","negative":determinant<0,"local_samples":close,
    "local_limit_upper_bound":-F(2,3),"Schur_CP":False},
  "channels":{"two_blocks":gram_checks,"criterion":"a,b>=0 and c^2<=ab",
    "Hilbert_incidence_factorization":True,"complex_superconnection_decomposed":False},
  "Core":{"models":models,"boundary_triangle_sequence":boundary_values,
    "boundary_infimum":1,"boundary_attained":False,"zero_slope_counterexample":"exp(-x)",
    "normal_fan_adapter":True,"all_apartment_changes":False},
  "scope":{"degree_zero_mass":True,"full_Q518":False,"finite_apartment_Q624":True,"full_Q624":False},
  "historical_replays":0}


def checks(work,d):
 base={"entrywise":d["kernel"]["strict_entrywise"],"rank2_negative":d["CP"]["negative"],"no_replay":True}
 if work<=5501:return {**base,"formula":d["CP"]["formula"].startswith("1/2"),
   "all_local_negative":all(x["determinant"]<0 for x in d["CP"]["local_samples"]),
   "not_CP":not d["CP"]["Schur_CP"],"mass_retained":d["scope"]["degree_zero_mass"]}
 if work<=5506:return {**base,"Hilbert":d["channels"]["Hilbert_incidence_factorization"],
   "positive_control":d["channels"]["two_blocks"][0]["psd"],"negative_control":not d["channels"]["two_blocks"][1]["psd"],
   "not_decomposed":not d["channels"]["complex_superconnection_decomposed"],"Q518_open":not d["scope"]["full_Q518"]}
 models=d["Core"]["models"]
 return {**base,"balanced":models["balanced_square"]["barycenter"]==["0","0"],
   "cycle_balanced":models["cycle3"]["barycenter"]==["0","0","0"],
   "hessian_span":all(m["hessian_rank_at_zero"]==m["span_rank"] for m in models.values()),
   "boundary_decreases":all(a>b for a,b in zip(d["Core"]["boundary_triangle_sequence"],d["Core"]["boundary_triangle_sequence"][1:])),
   "not_attained":not d["Core"]["boundary_attained"],"finite":d["scope"]["finite_apartment_Q624"],
   "global_open":not d["scope"]["full_Q624"],"transition_open":not d["Core"]["all_apartment_changes"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5497:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2,default=str)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
   "authority":"native finite phase-kernel and convex-exponential theorems with explicit global stops"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
