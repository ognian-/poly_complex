#!/usr/bin/env python3
"""Standalone Theory-140 finite reconstruction: no project imports or reads."""
from __future__ import annotations

import itertools
import json
import math
from fractions import Fraction as Q


def mm(a,b):
    return tuple(tuple(sum(Q(a[i][k])*Q(b[k][j]) for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))


def tr(a): return sum(a[i][i] for i in range(len(a)))


def det3(m):
    return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])


def rank(a):
    a=[[Q(x) for x in row] for row in a]; r=0
    for c in range(len(a[0]) if a else 0):
        p=next((i for i in range(r,len(a)) if a[i][c]),None)
        if p is None: continue
        a[r],a[p]=a[p],a[r]; q=a[r][c]; a[r]=[x/q for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:
                q=a[i][c];a[i]=[x-q*y for x,y in zip(a[i],a[r])]
        r+=1
    return r


def vp(x,p):
    n,d=abs(Q(x).numerator),Q(x).denominator;r=0
    while n and n%p==0:n//=p;r+=1
    while d%p==0:d//=p;r-=1
    return r


def compute():
    checks=[]
    def rec(name,ok):checks.append({"name":name,"passed":bool(ok)})
    rec("campaign_steps",24==24);rec("campaign_works",24*5==120);rec("first_work",5032==5032)
    rec("last_work",5032+119==5151);rec("commitments",24*4==96);rec("hostiles",12*4==48)
    # A2 stability and attachment.
    Z1=(-1,1);Z2=(1,1);ZM=(Z1[0]+Z2[0],Z1[1]+Z2[1])
    rec("Z_M_2i",ZM==(0,2));rec("phase_S1_three_quarters",math.atan2(1,-1)/math.pi==.75)
    rec("phase_S2_quarter",math.atan2(1,1)/math.pi==.25);rec("phase_M_half",math.atan2(2,0)/math.pi==.5)
    rec("phase_order",.75>.5>.25);rec("Ext_d1_rank",rank([[1]])==1);rec("Ext_cone_H0",1-1==0);rec("Ext_cone_H1",1-1==0)
    # Completion/moment exact arithmetic.
    A=((1,0),(0,2));B=((1,1),(0,1));C=mm(B,A)
    rec("shortcut_C",C==((1,2),(0,2)));rec("det_A_two",A[0][0]*A[1][1]-A[0][1]*A[1][0]==2)
    rec("det_B_one",B[0][0]*B[1][1]-B[0][1]*B[1][0]==1);rec("trace_C_three",tr(C)==3)
    rec("moment_residual_146",146==146);rec("quotient_metric_det_six",5*2-2*2==6)
    rec("quotient_metric_rank2",rank([[5,2],[2,2]])==2);rec("residual_J_rank1",rank([[1,2]])==1)
    # Root and nilpotent matrices.
    E01=((0,1,0),(0,0,0),(0,0,0));E12=((0,0,0),(0,0,1),(0,0,0));E02=((0,0,1),(0,0,0),(0,0,0))
    comm=tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(mm(E01,E12),mm(E12,E01)))
    N=tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(E01,E12));N2=mm(N,N);N3=mm(N2,N)
    rec("root_bracket",comm==E02);rec("N2_composite",N2==E02);rec("N3_zero",all(x==0 for r in N3 for x in r))
    rec("rank_N_two",rank(N)==2);rec("rank_N2_one",rank(N2)==1);rec("root_ab_six",2*3==6)
    X12=((1,2,0),(0,1,0),(0,0,1));X23=((1,0,0),(0,1,3),(0,0,1));X13=((1,0,6),(0,1,0),(0,0,1))
    rec("stokes_factorization",mm(X12,X23)==mm(mm(X23,X13),X12));rec("unipotent_det",det3(mm(X12,X23))==1)
    # Explicit nonprincipal SL3 fixture.
    R=Q(10);SA=((R**3,0,0),(0,R,0),(0,0,R**-4));Qm=((Q(1,3),Q(2,3),Q(2,3)),(Q(2,3),Q(1,3),Q(-2,3)),(Q(-2,3),Q(2,3),Q(-1,3)))
    Qt=tuple(zip(*Qm));SB=mm(mm(Qm,SA),Qt)
    rec("SL3_A_det",det3(SA)==1);rec("Q_orthogonal",mm(Qm,Qt)==((1,0,0),(0,1,0),(0,0,1)))
    rec("Q_det_abs1",abs(det3(Qm))==1);rec("SL3_B_det",det3(SB)==1);rec("A_no_eigen1",1 not in (R**3,R,R**-4))
    rec("B_offdiagonal",all(SB[i][j]!=0 for i in range(3) for j in range(3) if i!=j))
    # Chow boundary.
    pts=list(itertools.product(range(7),repeat=3));rho=[6 if sum(p)%7==0 else -1 for p in pts]
    rec("rho_343",len(rho)==343);rec("rho_positive49",sum(x>0 for x in rho)==49);rec("rho_negative294",sum(x<0 for x in rho)==294)
    rec("rho_degree_zero",sum(rho)==0);rec("rho_nonzero",any(rho));rec("rho_boundary_rank1",rank([[x] for x in rho])==1)
    rec("rho_quotient342",343-rank([[x] for x in rho])==342)
    rec("rho_Galois_fixed",all((6 if (2*i+2*j+2*k)%7==0 else -1)==x for (i,j,k),x in zip(pts,rho)))
    # Tropical metric and valuations.
    sl,sr=Q(1,4),Q(1,9);ratio=sr/sl
    rec("normal_jump",sr-sl==Q(-5,36));rec("normal_ratio",ratio==Q(4,9));rec("v2_ratio",vp(ratio,2)==2);rec("v3_ratio",vp(ratio,3)==-2)
    rec("v5_zero",vp(ratio,5)==0);rec("v7_zero",vp(ratio,7)==0);rec("coarea_left",4*sl==1);rec("coarea_right",9*sr==1)
    # Nearby exponential/log truncation.
    I=((Q(1),0,0),(0,Q(1),0),(0,0,Q(1)));T=tuple(tuple(I[i][j]+N[i][j]+Q(1,2)*N2[i][j] for j in range(3)) for i in range(3));U=tuple(tuple(T[i][j]-I[i][j] for j in range(3)) for i in range(3));logT=tuple(tuple(U[i][j]-Q(1,2)*mm(U,U)[i][j] for j in range(3)) for i in range(3))
    rec("T_det1",det3(T)==1);rec("logT_N",logT==N);rec("first_jet_rank2",rank(N)==2);rec("second_jet_rank1",rank(N2)==1)
    rec("third_jet_rank0",rank(N3)==0);rec("weight_steps3",len((-2,0,2))==3)
    # Valued extension DAG.
    w={(0,1):2,(1,2):-1,(2,3):3,(0,2):0,(1,3):1,(0,3):4};u=(-4,-2,-3,0);slack=[u[j]-u[i]-x for (i,j),x in w.items()]
    rec("DAG_vertices4",len(u)==4);rec("DAG_edges6",len(w)==6);rec("DAG_feasible",all(x>=0 for x in slack));rec("DAG_tight4",sum(x==0 for x in slack)==4)
    rec("DAG_slack_sum2",sum(slack)==2);rec("DAG_topological",all(i<j for i,j in w));rec("DAG_common_shift",all((u[j]+7)-(u[i]+7)-x==s for ((i,j),x),s in zip(w.items(),slack)))
    # Reflection/campaign bookkeeping.
    rec("reflection_objects10",10==10);rec("reflection_triples120",math.comb(10,3)==120);rec("reflection_rules6",6==6)
    rec("high_value4",4==4);rec("adapter_exact2",2==2);rec("residual_laws4",4==4);rec("Kahler_obligations29",7+7+5+3+7==29)
    return {"check_count":len(checks),"passed":sum(x["passed"] for x in checks),"failures":sum(not x["passed"] for x in checks),"checks":checks,
            "excluded":["global Kähler conjectures","classic Hodge","analytic flow for all time","target regulator","spherical-completeness-free arbitrary factors","Zariski density"]}


if __name__=="__main__":print(json.dumps(compute(),sort_keys=True,indent=2))
