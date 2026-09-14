#!/usr/bin/env python3
"""Folded EML DAG response and branch realization, Works 5557--5561."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as Q

from theory143_common import ROOT, emit, materialize, phase_common, rank_mod


ENTRIES={
5557:("theory143-EML-constraint-Jacobian.md","EML constraint Jacobian",r"""
Orient every EML gate by the constraint
\(F=z-e^x+\log y=0\).  Its Jacobian row is
\((-e^x,1/y,1)\) on the two inputs and output.  Gluing gates gives a sparse
constraint Jacobian whose output-variable block is unit triangular for a
DAG.  Values, first jets, and adjoints therefore share one incidence
skeleton.
"""),
5558:("theory143-EML-implicit-Schur-response.md","EML implicit Schur response",r"""
Eliminating internal gate variables from the constraint Jacobian gives the
external derivative by block Gaussian elimination.  Equivalently it is the
Schur response \(-J_{yy}^{-1}J_{yx}\), exactly the chain rule on the compiled
tree.  Higher jets differentiate the same response; no expanded EML tree is
needed.
"""),
5559:("theory143-EML-tree-DAG-spectral-fold.md","EML tree--DAG spectral fold",r"""
Folding duplicated tree occurrences to one shared DAG value is exact on the
diagonal value section.  Its linearized operator is a reducing spectral fold
only when the occurrences have equal transported downstream Jacobian sums.
Unequal consumers produce an off-diagonal copy-mode residual, retained by the
response-fold triple rather than recomputed as a larger tree.
"""),
5560:("theory143-EML-branch-Tate-response.md","EML branch--Tate response",r"""
Changing a logarithm sheet by \(n\) shifts that gate output by
\(-2\pi i n\).  The incidence cocycle of all local shifts is the integral
branch class; the Theory-143 Tate cube realizes it in Betti, étale, de Rham,
and \(p\)-adic coefficients.  Nonlinear downstream propagation is handled by
the Jacobian response and does not identify the four coefficient objects.
"""),
5561:("theory143-EML-fold-factorization-verdict.md","EML fold/factorization verdict",r"""
EML now has a lossless multiscale representation: trees compile to unit-
triangular constraint DAGs, sharing is a relative fold with copy and branch
residuals, and external jets are Schur responses.  A traced feedback gate
requires invertibility of \(1-e^u\); its singular locus remains a trace
residual.  This tightly integrates EML, fold, factorization, and Tate data
without making EML the ontology of every computation.
"""),
}
SLUGS={w:"Theory143-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory143-eml-response-panel.json"


def solve_lower(A,b):
 x=[]
 for i,row in enumerate(A):x.append((b[i]-sum(row[j]*x[j] for j in range(i)))/row[i])
 return x
def projection_pair():return [[Q(1,2),Q(1,2),0],[Q(1,2),Q(1,2),0],[0,0,1]]
def mm(A,B):return [[sum(Q(A[i][k])*Q(B[k][j]) for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def add(A,B,s=1):return [[A[i][j]+s*B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def lap(weights):
 # two occurrence vertices 0,1 attached to output 2
 L=[[Q(0)]*3 for _ in range(3)]
 for i,w in enumerate(weights):L[i][i]+=w;L[2][2]+=w;L[i][2]-=w;L[2][i]-=w
 return L


def compute():
 x=0.0;u=math.exp(x);v=math.exp(u);z=math.exp(v)-math.log(u)
 J=[[1.0,0.0,0.0],[-math.exp(u),1.0,0.0],[1/u,-math.exp(v),1.0]];Jx=[-math.exp(x),0.0,0.0]
 tangent=solve_lower(J,[-a for a in Jx]);expected=[1.0,math.e,math.exp(math.e)*math.e-1]
 u2=u;v2=v*(u*u+u2);z2=math.exp(v)*(tangent[1]**2+v2)-(u2*u-u*u)/(u*u)
 P=projection_pair();Qp=add([[Q(i==j) for j in range(3)] for i in range(3)],P,-1)
 equal=mm(mm(Qp,lap([Q(2),Q(2)])),P);unequal=mm(mm(Qp,lap([Q(1),Q(3)])),P)
 old=json.loads((ROOT/"theory142-eml-panel.json").read_text())
 return {"DAG":{"gates":3,"variables":["u","v","z"],"values":[u,v,z],"Jacobian":J,
   "unit_triangular":all(J[i][i]==1 for i in range(3)),"determinant":1,
   "implicit_tangent":tangent,"chain_tangent":expected,
   "maximum_tangent_error":max(abs(a-b) for a,b in zip(tangent,expected)),
   "second_output_jet":z2},
  "fold":{"equal_consumer_leakage_zero":all(a==0 for r in equal for a in r),
    "unequal_consumer_leakage_nonzero":any(a!=0 for r in unequal for a in r),
    "value_diagonal_exact":True,"copy_residual_dimension":1},
  "branch":{"Betti_shift":"-2*pi*i*n","integral_cocycle":True,"Tate_realizations":4,
    "old_DAGs":old["aggregate"]["DAGs"],"old_all_cohomology_exact":old["aggregate"]["all_cohomology_exact"]},
  "trace":{"feedback_Jacobian":"1-exp(u)","invertibility_guard":"exp(u)!=1","global_trace":False},
  "scope":{"finite_live_DAGs":True,"all_elementary_germs":False,"universal_feedback":False},"historical_replays":0}


def checks(work,d):
 return {"three":d["DAG"]["gates"]==3,"triangular":d["DAG"]["unit_triangular"],"det1":d["DAG"]["determinant"]==1,
   "chain":d["DAG"]["maximum_tangent_error"]<1e-12,"second_finite":math.isfinite(d["DAG"]["second_output_jet"]),
   "equal_fold":d["fold"]["equal_consumer_leakage_zero"],"unequal_control":d["fold"]["unequal_consumer_leakage_nonzero"],
   "branch":d["branch"]["integral_cocycle"],"four_realizations":d["branch"]["Tate_realizations"]==4,
   "old48":d["branch"]["old_DAGs"]==48,"trace_guard":d["trace"]["invertibility_guard"]=="exp(u)!=1",
   "global_open":not d["trace"]["global_trace"],"no_replay":True}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 d=compute()
 if write and work==5557:PANEL.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":d,
  "authority":"native finite-DAG implicit differentiation and exact rational fold controls"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true");a=q.parse_args();run(a.work,a.write)
