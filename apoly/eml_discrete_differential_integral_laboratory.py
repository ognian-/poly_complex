#!/usr/bin/env python3
"""Work 2207: finite EML branch periods, discrete d, integration and Stokes."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import matmul,rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2207-EML-discrete-differential-integral/v1"
ARCHIVE="evidence/EML-discrete-differential-integral-v1.json"
PINS={
 'evidence/Coefficiented-EML-branch-descent-v1.json':'a8724769e0702e2a3ecd0fa56d56fb31b8866dca191815f1db44964ce8640b28',
 'evidence/EML-jet-monodromy-descent-v1.json':'a4d92bfbf7292eccb3144c9494d53945e73684990565ff862aade8c15adb7083',
}
D=((-1,1,0),(0,-1,1),(1,0,-1)); FACE=((1,1,1),)
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(len(x))) for i in range(len(A)))
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};f=(0,1,-1);omega=mv(D,f);log=(0,0,1)
 dlog=mv(FACE,log)[0];domega=mv(FACE,omega)[0];interval_D=((-1,1),);interval_f=(2,5);idf=mv(interval_D,interval_f)[0]
 text=(ROOT/'eml-discrete-differential-integral-laboratory.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'cycle_coboundary_rank_two':rank_q(D)==2,
  'boundary_of_boundary_zero':matmul(FACE,D)==((0,0,0),),
  'zero_period_form_integrates':omega==(1,-2,1) and sum(omega)==0,
  'log_cocycle_period_one':sum(log)==dlog==1,
  'log_cocycle_not_exact':dlog!=0,
  'Stokes_zero_form':domega==sum(omega)==0,
  'orientation_reversal_covariant':-dlog==sum(tuple(-x for x in log)),
  'finite_fundamental_theorem':idf==interval_f[1]-interval_f[0]==3,
  'constant_of_integration_rank_one':3-rank_q(D)==1,
  'object_per_dimension_roles_declared':'values on\nvertices, differentials on edges, curvature on faces' in text,
  'analytic_integration_withheld':'not analytic\nquadrature' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'cycle':{'coboundary':D,'face_derivative':FACE,'exact_form':omega,'primitive':f,
           'log_branch_form':log,'log_period_curvature':dlog},
  'interval':{'function':interval_f,'df_integral':idf,'boundary_evaluation':3},
  'typed_roles':{0:'value/branch section',1:'jet/differential and period',2:'curvature/Stokes receiver'},
  'authority':'exact finite cochain, period, orientation, Stokes, and fundamental-theorem calculation',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
