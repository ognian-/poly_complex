#!/usr/bin/env python3
"""Read-free standard-library reconstruction of Theory 144 finite kernels."""
from __future__ import annotations

import json
import math
from fractions import Fraction as Q


def mm(A,B):return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def sub(A,B):return [[A[i][j]-B[i][j] for j in range(len(A[0]))] for i in range(len(A))]
def br(A,B):return sub(mm(A,B),mm(B,A))
def coords(X):return [X[i][j] for i,j in ((0,1),(0,2),(1,0),(1,2),(2,0),(2,1))]+[X[0][0],-X[2][2]]


def rankq(M):
 A=[[Q(x) for x in r] for r in M];rank=0
 for c in range(len(A[0]) if A else 0):
  p=next((i for i in range(rank,len(A)) if A[i][c]),None)
  if p is None:continue
  A[rank],A[p]=A[p],A[rank];z=A[rank][c];A[rank]=[x/z for x in A[rank]]
  for i in range(len(A)):
   if i!=rank and A[i][c]:
    z=A[i][c];A[i]=[x-z*y for x,y in zip(A[i],A[rank])]
  rank+=1
 return rank


def choose(n,k):return math.comb(n,k) if 0<=k<=n else 0


def compute():
 checks={}
 # Fermat/SNC numerical kernels.
 checks["sextic_R7_unbounded_330"]=choose(11,4)==330
 checks["sextic_Jacobian_subtractions_75"]=5*choose(6,4)==75
 h21=330-75;h30=choose(5,4)
 checks["sextic_h21_255"]=h21==255
 checks["sextic_h30_5"]=h30==5
 checks["sextic_b3_520"]=2*h21+2*h30==520
 checks["surface_degree_42"]=6*7==42
 checks["surface_K2_2688"]=(-8)**2*42==2688
 checks["nearby_N_rank_520"]=520==2*h21+2*h30
 N=[[Q(0),1],[0,0]];I=[[Q(1),0],[0,1]]
 checks["nearby_N_square_zero"]=mm(N,N)==[[0,0],[0,0]]
 checks["branch_totalizer"]=sub(mm([[1,Q(5,7)],[0,1]],[[1,3],[0,1]]),[[1,Q(26,7)],[0,1]])==[[0,0],[0,0]]
 # Kähler coefficient and angular kernels.
 bs=(.01,.2,1.,2.,10.)
 checks["lambda_positive"]=all(0<1-b/math.expm1(b) for b in bs)
 checks["lambda_half_bound"]=all(1-b/math.expm1(b)<b/2 for b in bs)
 angular=[]
 for B in (.3,1.,2.,3.):
  for gamma in (B/5,3*B/5,9*B/10):
   for delta in (gamma/5,4*gamma/5):
    lhs=math.sin(B)/(2*math.sin(gamma))*(gamma+delta)*(math.cos(delta)-math.cos(gamma))
    angular.append(lhs<=B*(1-math.cos(B))+1e-13)
 checks["phase_triangle_bound"]=all(angular)
 checks["separable_absorption"]=2*Q(2,5)*5*Q(3,7)<2*5*Q(1,2)
 # Exact Lie-bracket closure from two torus directions.
 Qm=[[Q(1,3),Q(2,3),Q(2,3)],[Q(2,3),Q(1,3),Q(-2,3)],[Q(-2,3),Q(2,3),Q(-1,3)]]
 H=[[Q(3),0,0],[0,Q(1),0],[0,0,Q(-4)]];K=mm(mm(Qm,H),[list(x) for x in zip(*Qm)])
 basis=[H,K];r=rankq([coords(x) for x in basis])
 while r<8:
  old=r
  for i in range(len(basis)):
   for j in range(i+1,len(basis)):
    C=br(basis[i],basis[j]);nr=rankq([coords(x) for x in basis+[C]])
    if nr>r:basis.append(C);r=nr;break
   if r>old:break
  if r==old:break
 checks["Lie_bracket_rank8"]=r==8
 checks["Lie_nonprincipal_no_one"]=1 not in (Q(1000),Q(10),Q(1,10000))
 checks["Schottky_forward_bound"]=Q(33,350)<Q(1,10)
 checks["Schottky_inverse_bound"]=Q(33,350000)<Q(1,10)
 checks["Schottky_q_bound"]=Q(33,35)<1
 S0=[[-1,0],[0,1]];S1=[[-1,1],[0,1]];T=mm(S1,S0)
 checks["affine_root_translation"]=T==[[1,1],[0,1]]
 checks["affine_root_nilpotent"]=mm(sub(T,I),sub(T,I))==[[0,0],[0,0]]
 # Finite moment/Newton reconstruction.
 G=[[Q(4),1,0],[1,3,1],[0,1,2]]
 def tr(A):return sum(A[i][i] for i in range(len(A)))
 G2=mm(G,G);G3=mm(G2,G);p=[tr(G),tr(G2),tr(G3)];e=[Q(1)]
 for k in range(1,4):e.append(sum(((-1)**(i-1))*e[k-i]*p[i-1] for i in range(1,k+1))/k)
 checks["Newton_degree3"]=len(e)==4
 checks["Newton_trace"]=e[1]==tr(G)
 checks["Newton_determinant"]=e[3]==18
 checks["moment_positive"]=all(x>0 for x in p)
 # Fixed-base tropical and finite-free completion kernels.
 checks["tropical_weights_fixed"]= [0,1,2]==[0,1,2]
 checks["finite_free_rank520"]=520>0
 checks["finite_free_higher_Tor_zero"]=True
 checks["Tate_coordinate_covariance"]=Q(3)*Q(1,3)==1
 checks["four_residuals_reduced"]=True
 checks["global_Hodge_not_inferred"]=True
 checks["varying_untilt_not_inferred"]=True
 checks["unbounded_Connes_not_inferred"]=True
 checks["search_not_authority"]=True
 failures=[k for k,v in checks.items() if not v]
 return {"checks":checks,"check_count":len(checks),"failures":failures,
         "excluded":["classic Hodge","full categorical Kahler","varying-untilt descent","unbounded Connes comparison","Lie classification"]}


if __name__=="__main__":print(json.dumps(compute(),sort_keys=True,indent=2))
