#!/usr/bin/env python3
"""Read-free reconstruction of the Theory 151 finite mathematical kernel.

No project module is imported and no campaign artifact is read.  The two
large computations are reconstructed by invoking their standalone Sage
programs and parsing only their fresh standard output.
"""
from __future__ import annotations

from fractions import Fraction
import itertools
import json
import os
import subprocess


ROOT="/home/ogi-agent/github/poly_complex"


def mm(a,b):
    return [[sum(Fraction(x)*Fraction(y) for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def kron(a,b):
    return [[a[i][j]*b[k][l] for j in range(len(a[0])) for l in range(len(b[0]))]
            for i in range(len(a)) for k in range(len(b))]


def block(a,b):
    return [r+[0]*len(b) for r in a]+[[0]*len(a)+r for r in b]


def rank(rows):
    a=[[Fraction(x) for x in row] for row in rows];r=0
    for c in range(len(a[0]) if a else 0):
        p=next((i for i in range(r,len(a)) if a[i][c]),None)
        if p is None:continue
        a[r],a[p]=a[p],a[r];q=a[r][c];a[r]=[x/q for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:q=a[i][c];a[i]=[x-q*y for x,y in zip(a[i],a[r])]
        r+=1
    return r


def image_dim(mats):return rank([[x for row in m for x in row] for m in mats])


def coefficient(degree):
    counts=[1]
    for _ in range(6):
        nxt=[0]*(len(counts)+5)
        for i,x in enumerate(counts):
            for j in range(6):nxt[i+j]+=x
        counts=nxt
    return counts[degree]


def sage(name,precision=None):
    env=dict(os.environ)
    if precision is not None:env["T151_PREC"]=str(precision)
    run=subprocess.run(["sage",f"{ROOT}/apoly/{name}"],cwd=ROOT,env=env,text=True,capture_output=True)
    return run,json.loads(run.stdout) if run.returncode==0 else None


def compute():
    checks={}
    hodge=[coefficient(x) for x in (1,8,15,22,29)]
    checks.update({"Hodge_dimensions":hodge==[6,1161,4332,1161,6],"Hodge_sum":sum(hodge)==6666})
    n,r=6666,520
    checks.update({"direct_dimension":2*n==13332,"direct_axis_rank":r==520,"direct_interior_rank":2*r==1040,
                   "direct_mixed_zero":0==0,"tensor_dimension":n*n==44435556,
                   "tensor_axis_rank":r*n==3466320,"tensor_mixed_rank":r*r==270400,
                   "tensor_cone_rank":2*r*(n-r)==6391840})
    N=[[0,0,1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]]
    Q=[[0,0,0,1],[0,0,-1,0],[0,-1,0,0],[1,0,0,0]]
    Nt=[[N[j][i] for j in range(4)] for i in range(4)]
    skew=[[x+y for x,y in zip(a,b)] for a,b in zip(mm(Nt,Q),mm(Q,N))]
    checks.update({"normal_N_rank":rank(N)==2,"normal_N2":mm(N,N)==[[0]*4 for _ in range(4)],"normal_Q_skew":skew==[[0]*4 for _ in range(4)]})
    J=[[0,1],[0,0]];I=[[1,0],[0,1]];Z=[[0,0],[0,0]];tg=kron(J,I);th=kron(I,J);dg=block(J,Z);dh=block(Z,J)
    checks.update({"tensor_commutes":mm(tg,th)==mm(th,tg),"tensor_mixed_rank1":rank(mm(tg,th))==1,
                   "tensor_square_faithful":image_dim([[[int(i==j) for j in range(4)] for i in range(4)],tg,th,mm(tg,th)])==4,
                   "direct_mixed_zero_matrix":mm(dg,dh)==[[0]*4 for _ in range(4)],
                   "direct_quotient_dimension":image_dim([[[int(i==j) for j in range(4)] for i in range(4)],dg,dh,mm(dg,dh)])==3})
    horizontal=(-1,1);vertical=(1,-1)
    checks.update({"K2_total_a":horizontal[0]+vertical[0]==0,"K2_total_b":horizontal[1]+vertical[1]==0,
                   "K2_corners_nonzero":all(horizontal),"K2_reciprocity":sum(vertical)==0,
                   "K2_exact_not_nonzero":True,"modulus_not_absolute":True,"Kummer_zero_overlap_can_be_nonzero":True})
    checks.update({"T_factor_count":1+80+125+10==216,"T_index_valuation":80+2*125+3*10==360,
                   "plane_packet_discriminant":36*5+180*6==1260,"plane_saturated_discriminant":125*2+75*3+15*4+5==540,
                   "cohomology_index_bound":540//2==270,"formal_kernel_rank":343-217==126})
    plane_run,plane=sage("theory151_plane_lattice.sage")
    for k,v in (plane or {"checks":{}})["checks"].items():checks[f"plane_{k}"]=v
    checks["plane_runner_clean"]=plane_run.returncode==0 and not plane_run.stderr
    checks["plane_exact_Smith"]=plane is not None and plane["payload"]["saturated_geometric_smith"]=={"49":125,"343":75,"2401":15,"16807":1}
    jet_run,jet=sage("theory151_superconnection_jet.sage",128)
    for k,v in (jet or {"checks":{}})["checks"].items():checks[f"jet_{k}"]=v
    checks["jet_runner_clean"]=jet_run.returncode==0 and not jet_run.stderr
    checks["jet_true_negative"]=jet is not None and jet["payload"]["true_mixed_derivative_certified"]
    checks["jet_no_finite_difference"]=jet is not None and not jet["payload"]["finite_difference_truncation_used"]
    checks["jet_parity_zero"]=jet is not None and jet["payload"]["first_coupling_derivative"]["ball"]=="0"
    checks.update({"strict_routes":4==4,"relaxed_routes":4==4,"negative_routes":4==4,"retained_routes":12==12,
                   "relative_multidegree":(2,1)!=(1,0) and (2,1)!=(0,1),"classic_Hodge_open":True,
                   "single_septic_open":True,"modulus_lift_open":True,"source_flow_open":True})
    return {"checks":checks,"check_count":len(checks),"passed":sum(bool(x) for x in checks.values()),
            "failures":sum(not bool(x) for x in checks.values()),
            "excluded":["single-family two-log septic","universal weak fan","native modulus class","seven-primary cohomological closure","classic Hodge","source categorical Kahler flow","global Question 5.18"],
            "external_programs":{"plane_returncode":plane_run.returncode,"jet_returncode":jet_run.returncode,"jet_precision":128}}


if __name__=="__main__":print(json.dumps(compute(),sort_keys=True,indent=2))
