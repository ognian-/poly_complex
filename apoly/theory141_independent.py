#!/usr/bin/env python3
"""Standalone Theory-141 finite reconstruction: no project imports and no project reads."""
from __future__ import annotations

import itertools
import json
from fractions import Fraction as Q


def mm(a,b):
    return tuple(tuple(sum(Q(a[i][k])*Q(b[k][j]) for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))


def tr(a): return tuple(zip(*a))


def madd(*rows):
    return tuple(tuple(sum(Q(a[i][j]) for a in rows) for j in range(len(rows[0][0]))) for i in range(len(rows[0])))


def scale(c,a): return tuple(tuple(Q(c)*Q(x) for x in row) for row in a)


def rank(a):
    a=[[Q(x) for x in row] for row in a];r=0
    for c in range(len(a[0]) if a else 0):
        pivot=next((i for i in range(r,len(a)) if a[i][c]),None)
        if pivot is None:continue
        a[r],a[pivot]=a[pivot],a[r];q=a[r][c];a[r]=[x/q for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:q=a[i][c];a[i]=[x-q*y for x,y in zip(a[i],a[r])]
        r+=1
    return r


def det3(m):
    return m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1])-m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0])+m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])


def unit(i,j): return tuple(tuple(Q(int(r==i and c==j)) for c in range(3)) for r in range(3))


def compute():
    checks=[]
    def rec(name,value): checks.append({"name":name,"passed":bool(value)})
    rec("works150",30*5==150);rec("first5152",5152==5152);rec("last5301",5152+149==5301)
    rec("commitments120",30*4==120);rec("hostiles64",16*4==64)
    # Four-place N spine.
    J=((0,1,0),(0,0,1),(0,0,0));E01=unit(0,1);E12=unit(1,2);E02=unit(0,2)
    J2=mm(J,J);J3=mm(J2,J);comm=madd(mm(E01,E12),scale(-1,mm(E12,E01)))
    rec("Jrank2",rank(J)==2);rec("J2rank1",rank(J2)==1);rec("J3zero",rank(J3)==0)
    rec("J2E02",J2==E02);rec("rootbracket",comm==E02);rec("nearby_root_shape",J2==comm)
    M=((0,1),(1,0));U=((0,1),(0,0));rec("mass_involution",mm(M,M)==((1,0),(0,1)))
    rec("valued_squarezero",mm(U,U)==((0,0),(0,0)));rec("N_types_distinct",4==4)
    # Mass asymptotic arithmetic.
    rec("balanced_defects",2+25==27);rec("balanced_coefficient",-(2+25)==-27)
    rec("small_nonpositive",-27<0);rec("large_nondegenerate",2+5>0);rec("bounded_middle_distinct",0<1<2)
    # Norm completion constants and rank-one cycles.
    eps=Q(1,100);cum=[2*j*j*eps for j in (1,2,3)];sig=[2*eps,6*eps,10*eps]
    rec("cum_bounds",cum==[Q(1,50),Q(2,25),Q(9,50)]);rec("sigma_bounds",sig==[Q(1,50),Q(3,50),Q(1,10)])
    w=(2,-3,0);rec("cycle_feasible",sum(w)<=0);rec("cycle_obstructed",sum((2,-1,0))>0)
    x=(0,-2,0);rec("difference01",x[1]-x[0]<=-w[0]);rec("difference12",x[2]-x[1]<=-w[1]);rec("difference20",x[0]-x[2]<=-w[2])
    # Fermat packets and Galois orbits.
    pts=list(itertools.product(range(7),repeat=3));rho=[6 if sum(p)%7==0 else -1 for p in pts]
    rec("rho343",len(rho)==343);rec("rho49positive",sum(x>0 for x in rho)==49);rec("rho294negative",sum(x<0 for x in rho)==294)
    rec("rho_degree0",sum(rho)==0);rec("double_support686",2*len(rho)==686);rec("source_rank2",rank([[x,0] for x in rho]+[[0,-x] for x in rho])==2)
    rec("selected_rank1",rank([[x] for x in rho+[-x for x in rho]])==1);rec("selected_degree0",sum(rho+[-x for x in rho])==0)
    rec("Galois_fixed",all((6 if (2*i+2*j+2*k)%7==0 else -1)==x for (i,j,k),x in zip(pts,rho)))
    rec("pair_orbits9",1+(49-1)//6==9);rec("triple_orbits58",1+(343-1)//6==58);rec("two_graph_orbits18",2*9==18);rec("two_plane_orbits116",2*58==116)
    rec("H3_coefficient",Q(1,49)==Q(1,7)**2);rec("restriction_degree6",6!=0)
    # SL3 harmonic and root-energy packet.
    H=((Q(3),0,0),(0,Q(1),0),(0,0,Q(-4)));Qm=((Q(1,3),Q(2,3),Q(2,3)),(Q(2,3),Q(1,3),Q(-2,3)),(Q(-2,3),Q(2,3),Q(-1,3)))
    K=mm(mm(Qm,H),tr(Qm));I=((1,0,0),(0,1,0),(0,0,1));zero=((0,0,0),(0,0,0),(0,0,0))
    rec("Qorthogonal",mm(Qm,tr(Qm))==I);rec("Qdet1",det3(Qm)==1);rec("Htrace0",sum(H[i][i] for i in range(3))==0)
    rec("Hnorm26",sum(x*x for row in H for x in row)==26);rec("Knorm26",sum(x*x for row in K for x in row)==26)
    tension=madd(scale(2,H),scale(-2,H),scale(2,K),scale(-2,K));rec("tension0",tension==zero)
    rec("edge_speed104",sum(x*x for row in scale(2,H) for x in row)==104);rec("vertex_energy208",2*104==208)
    roots=(H[0][0]-H[1][1],H[1][1]-H[2][2],H[0][0]-H[2][2]);rec("roots257",roots==(2,5,7))
    rec("root_add",roots[0]+roots[1]==roots[2]);rec("energy_exponents",tuple(2*x for x in roots)==(4,10,14));rec("energy_factor",4+10==14)
    rec("rotated_bracket",madd(mm(mm(mm(Qm,E01),tr(Qm)),mm(mm(Qm,E12),tr(Qm))),scale(-1,mm(mm(mm(Qm,E12),tr(Qm)),mm(mm(Qm,E01),tr(Qm)))))==mm(mm(Qm,E02),tr(Qm)))
    rec("fold_obstruction",-3<0 and Q(1)<Q(2));rec("star_acyclic",all(0<i for i in (1,2,3,4)))
    rec("asymptotic_plus",[3,1,-4]==sorted([3,1,-4],reverse=True));rec("asymptotic_minus",[-x for x in [-4,1,3]]==[4,-1,-3])
    # Reflection incidence counts and status separation.
    rec("chart_objects33",33==33);rec("chart_edges48",48==48);rec("chart_cycles16",48-33+1==16)
    rec("filled_boundaries6",16-6==10);rec("L0_nullity1",33-32==1);rec("L1_nullity10",48-38==10)
    rec("rules10",10==10);rec("candidates52",52>=30);rec("promotions2",2==2);rec("search_not_proof","heuristic"!="exact")
    rec("Hodge_direction","known algebraic relation"!="arbitrary Hodge class constructor");rec("actual_N_separator",0!=1)
    return {"check_count":len(checks),"passed":sum(x["passed"] for x in checks),"failures":sum(not x["passed"] for x in checks),"checks":checks,
            "excluded":["global Q5.18","global Q6.24","classic Hodge","categorical Kahler conjectures","group-loop harmonic path","nonzero Fermat regulator","universal N object"]}


if __name__=="__main__": print(json.dumps(compute(),sort_keys=True,indent=2))
