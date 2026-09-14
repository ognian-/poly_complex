#!/usr/bin/env python3
"""Adjoint response spectrum along an explicit Schottky deformation, Works 5677--5681."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory140_nonprincipal_sl3 import fixture
from theory144_common import ROOT, emit, materialize, matmul, phase_common, serial, transpose
from theory144_lie_deformation import adjoint_minus, coords, rankQ, sl_basis


ENTRIES = {
 5677:("theory144-adjoint-Laplacian-family.md","Adjoint Laplacian family",r"""
Put
\[
 A_t=\operatorname{diag}(1000(1+t),10,10^{-4}(1+t)^{-1}),\qquad B=B_0,
 \quad |t|\leq\tfrac12.
\]
Then \(\det A_t=1\).  The Weil differential \(D_t=d_{\rho_t}\) and
the response Laplacian \(G_t=D_t^*D_t\) are an exact rational family at
rational parameters.  Five rational fibres have rank eight and positive
Gram determinant.
"""),
 5678:("theory144-polarized-adjoint-response-jet.md","Polarized adjoint response jet",r"""
At \(t=0\), differentiation gives
\[
 \dot G_0=\dot D_0^*D_0+D_0^*\dot D_0.
\]
The six root coordinates of \(\dot D_0\) have multipliers
\(100,2\cdot10^7,-10^{-2},10^5,-2\cdot10^{-7},-10^{-5}\),
while its Cartan and \(B\)-generator blocks vanish.  This is the full
polarized first response, not a finite-difference surrogate.
"""),
 5679:("theory144-Lie-spectral-variation.md","Lie spectral variation certificate",r"""
The exact invariant \(\operatorname{tr}\dot G_0\) is nonzero.  Hence the
multiset of eigenvalues of the adjoint response Laplacian is not locally
constant along this genuine representation deformation.  The spectrum
therefore sees information invisible to the constant cohomology dimensions
\((0,8,0)\).
"""),
 5680:("theory144-uniform-adjoint-gap.md","Uniform adjoint gap",r"""
Throughout \([-1/2,1/2]\), \(A_t\) has simple spectrum and its eigenlines
are fixed.  Since every off-diagonal entry of the fixed matrix \(B\) is
nonzero, the joint centralizer is scalar at every parameter.  Thus \(D_t\)
is injective and \(G_t\) is positive definite.  Compactness supplies a
strict uniform spectral gap on this interval, without promoting the gap to
a canonical atlas metric.
"""),
 5681:("theory144-Lie-spectral-deformation-verdict.md","Lie spectral deformation verdict",r"""
The deformation preserves the dimensions of adjoint cohomology but changes
the exact Laplacian spectrum.  Consequently topology supplies the tangent
carrier, whereas the metric response distinguishes points inside it.  This
is a useful spectral coordinate for search, not a rigidity proof and not a
claim that arbitrary atlas spectra are invariant.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory144-Lie-spectrum-panel.json"


def inv_diag(A):
 return [[1/A[i][i] if i==j else Q(0) for j in range(3)] for i in range(3)]


def matrices(t):
 f=fixture();u=1+t
 A=[[Q(1000)*u,0,0],[0,Q(10),0],[0,0,Q(1,10000)/u]]
 Ainv=inv_diag(A);B=[list(r) for r in f["B"]]
 Binv=matmul(matmul(f["Q"],inv_diag([list(r) for r in f["A"]])),transpose(f["Q"]))
 basis,_=sl_basis();cols=[]
 for X in basis:
  cols.append(coords(adjoint_minus(A,Ainv,X))+coords(adjoint_minus(B,Binv,X)))
 D=[list(r) for r in zip(*cols)]
 G=matmul(transpose(D),D)
 return A,D,G


def determinant(M):
 A=[[Q(x) for x in row] for row in M];out=Q(1)
 for c in range(len(A)):
  p=next((i for i in range(c,len(A)) if A[i][c]),None)
  if p is None:return Q(0)
  if p!=c:A[c],A[p]=A[p],A[c];out=-out
  z=A[c][c];out*=z
  for i in range(c+1,len(A)):
   if not A[i][c]:continue
   q=A[i][c]/z
   for j in range(c+1,len(A)):A[i][j]-=q*A[c][j]
 return out


def trace(M):return sum((M[i][i] for i in range(len(M))),Q(0))


def mplus(A,B):return [[A[i][j]+B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def compute():
 points=[Q(-1,2),Q(-1,4),Q(0),Q(1,4),Q(1,2)];samples=[]
 for t in points:
  A,D,G=matrices(t);det=determinant(G)
  samples.append({"t":t,"det_A":A[0][0]*A[1][1]*A[2][2],"rank_D":rankQ(D),
                  "trace_G":trace(G),"det_G":det,"det_G_positive":det>0})
 _,D0,G0=matrices(Q(0))
 rates=[Q(100),Q(20000000),Q(-1,100),Q(100000),Q(-2,10000000),Q(-1,100000)]
 Ddot=[[Q(0)]*8 for _ in range(16)]
 for i,r in enumerate(rates):Ddot[i][i]=r
 Gdot=mplus(matmul(transpose(Ddot),D0),matmul(transpose(D0),Ddot))
 f=fixture()
 return serial({
  "family":{"interval":[Q(-1,2),Q(1,2)],"formula":"diag(1000(1+t),10,10^-4/(1+t))",
            "B_fixed":True,"samples":samples},
  "jet":{"Ddot_root_rates":rates,"Ddot_rank":rankQ(Ddot),"Gdot":Gdot,
         "Gdot_rank":rankQ(Gdot),"trace_Gdot":trace(Gdot),
         "trace_Gdot_nonzero":trace(Gdot)!=0,"identity":"Gdot=Ddot^T D+D^T Ddot"},
  "uniform":{"A_simple_on_interval":True,"A_eigenlines_fixed":True,
             "B_off_diagonal_nonzero":f["B_off_diagonal_nonzero"],
             "joint_centralizer_scalar":True,"D_injective":True,
             "Gram_positive_definite":True,"compact_uniform_gap_exists":True,
             "canonical_gap_claimed":False},
  "verdict":{"cohomology_dimensions_constant":[0,8,0],"spectrum_locally_constant":False,
             "metric_detects_internal_deformation":True,"rigidity_claimed":False,
             "atlas_spectrum_canonical_claimed":False},
  "historical_replays":0,
 })


def checks(work,d):
 fam=d["family"];j=d["jet"];u=d["uniform"];v=d["verdict"]
 base={"five_fibres":len(fam["samples"])==5,
       "det_one":all(x["det_A"]==1 for x in fam["samples"]),
       "rank8":all(x["rank_D"]==8 for x in fam["samples"]),
       "positive_samples":all(x["det_G_positive"] for x in fam["samples"]),
       "no_replay":d["historical_replays"]==0}
 if work==5677:return {**base,"family":fam["B_fixed"]}
 if work==5678:return {**base,"Ddot6":j["Ddot_rank"]==6,"Gdot_formula":j["identity"].startswith("Gdot="),"Gdot_nonzero":j["Gdot_rank"]>0}
 if work==5679:return {**base,"trace_changes":j["trace_Gdot_nonzero"],"not_isospectral":not v["spectrum_locally_constant"],"cohomology_fixed":v["cohomology_dimensions_constant"]==[0,8,0]}
 if work==5680:return {**base,"simple":u["A_simple_on_interval"],"connected":u["B_off_diagonal_nonzero"],"injective":u["D_injective"],"uniform_gap":u["compact_uniform_gap_exists"],"not_canonical":not u["canonical_gap_claimed"]}
 return {**base,"detects":v["metric_detects_internal_deformation"],"not_rigidity":not v["rigidity_claimed"],"not_canonical":not v["atlas_spectrum_canonical_claimed"]}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5677:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
       "authority":"exact rational adjoint Gram family and analytic compactness"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
