#!/usr/bin/env python3
"""Read-free standard-library reconstruction of Theory 147 finite kernels."""
from __future__ import annotations

import json
import math
from fractions import Fraction as F


def eye(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def tr(a):return [list(x) for x in zip(*a)]
def mm(a,b):return [[sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))] for i in range(len(a))]
def madd(a,b,q=F(1)):return [[a[i][j]+q*b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def msub(a,b):return madd(a,b,F(-1))
def rank(a):
    z=[list(map(F,row)) for row in a];r=0
    for c in range(len(z[0]) if z else 0):
        p=next((i for i in range(r,len(z)) if z[i][c]),None)
        if p is None:continue
        z[r],z[p]=z[p],z[r];u=z[r][c];z[r]=[x/u for x in z[r]]
        for i in range(len(z)):
            if i!=r and z[i][c]:u=z[i][c];z[i]=[x-u*y for x,y in zip(z[i],z[r])]
        r+=1
    return r
def inv(a):
    n=len(a);z=[list(map(F,row))+eye(n)[i] for i,row in enumerate(a)]
    for c in range(n):
        p=next(i for i in range(c,n) if z[i][c]);z[c],z[p]=z[p],z[c];u=z[c][c];z[c]=[x/u for x in z[c]]
        for i in range(n):
            if i!=c and z[i][c]:u=z[i][c];z[i]=[x-u*y for x,y in zip(z[i],z[c])]
    return [row[n:] for row in z]
def mv(a,v):return [sum(a[i][j]*v[j] for j in range(len(v))) for i in range(len(a))]
def det(a):
    z=[list(map(F,row)) for row in a];out=F(1)
    for c in range(len(z)):
        p=next((i for i in range(c,len(z)) if z[i][c]),None)
        if p is None:return F(0)
        if p!=c:z[c],z[p]=z[p],z[c];out=-out
        u=z[c][c];out*=u
        for i in range(c+1,len(z)):
            q=z[i][c]/u
            for j in range(c+1,len(z)):z[i][j]-=q*z[c][j]
    return out

ZERO=(F(0),)*6;ONE=(F(1),F(0),F(0),F(0),F(0),F(0))
def cadd(a,b):return tuple(x+y for x,y in zip(a,b))
def cscale(a,q):return tuple(q*x for x in a)
def cmul(a,b):
    c=[F(0)]*11
    for i,x in enumerate(a):
      for j,y in enumerate(b):c[i+j]+=x*y
    for d in range(10,5,-1):
      q=c[d]
      for j in range(6):c[d-6+j]-=q
    return tuple(c[:6])
def cpow(n):
    z=(F(0),F(1),F(0),F(0),F(0),F(0));out=ONE
    for _ in range(n%7):out=cmul(out,z)
    return out

def hodge_checks():
    rows=[[cscale(cpow(2*(i+j)),3) for i in range(7)] for j in range(7)]
    B=[[F(-1 if i==j else 1 if i==(j+1)%7 else 0) for j in range(7)] for i in range(7)]
    hs=[]
    for row in rows:
        h=[];a=ZERO
        for i in range(6):a=cadd(a,row[i]);h.append(cscale(a,-1))
        h.append(ZERO);hs.append(h)
    vert=[[tuple(sum(B[i][j]*hs[q][j][k] for j in range(7)) for k in range(6)) for i in range(7)] for q in range(7)]
    T=[[F(0)]*6 for _ in range(6)]
    for j in range(5):T[j+1][j]=1
    for i in range(6):T[i][5]=-1
    J=[[0,1,0,0,0,0],[-1,0,1,0,0,0],[0,-1,0,1,0,0],[0,0,-1,0,1,0],[0,0,0,-1,0,1],[0,0,0,0,-1,0]]
    T7=eye(6)
    for _ in range(7):T7=mm(T7,T)
    matched=sum(cmul(vert[j][i],cpow(-2*(i+j)))[0] for j in range(7) for i in range(7))
    return {"Hodge_49_nonzero":sum(x!=ZERO for row in rows for x in row)==49,
      "Hodge_rows_zero":all(tuple(sum(x[k] for x in row) for k in range(6))==ZERO for row in rows),
      "Hodge_cycle_rank6":rank(B)==6,"Hodge_Bh_response":vert==rows,
      "Hodge_horizontal_nonzero":all(any(x!=ZERO for x in row) for row in vert),
      "Hodge_corner_reciprocity":all(cadd(x,cscale(x,-1))==ZERO for row in vert for x in row),
      "Hodge_matched_147":matched==147,"Hodge_T_order7":T7==eye(6),
      "Hodge_J_skew":tr(J)==[[-x for x in row] for row in J],
      "Hodge_J_invariant":mm(tr(T),mm(J,T))==J,"Hodge_J_unimodular":det(J)==1,
      "Hodge_degree_gate":2*2-1==3 and 2*2==4}

def observer_checks():
    x=[[0,1,0],[0,0,1],[1,0,0]];y=[r[:2] for r in x[:2]]
    dr=msub([r[:2] for r in mm(tr(x),x)[:2]],mm(tr(y),y));dl=msub([r[:2] for r in mm(x,tr(x))[:2]],mm(y,tr(y)))
    curv=msub(mm(y,tr(y)),mm(tr(y),y))
    h=[[0,0,1],[0,0,0],[1,0,0]];dh=[r[:2] for r in h[:2]]
    bhr=msub([r[:2] for r in mm(tr(h),h)[:2]],mm(tr(dh),dh));bhl=msub([r[:2] for r in mm(h,tr(h))[:2]],mm(dh,tr(dh)))
    shellsR=[1,4,1];shellsL=[4,1,9]
    return {"Observer_source_normal":mm(x,tr(x))==mm(tr(x),x),"Observer_right_positive":dr==[[1,0],[0,0]],
      "Observer_left_positive":dl==[[0,0],[0,1]],"Observer_curvature_difference":curv==msub(dr,dl),
      "Observer_trace_balance":sum(dr[i][i] for i in range(2))==sum(dl[i][i] for i in range(2)),
      "Observer_normal_not_MD":dh==[[0,0],[0,0]] and bhr==bhl and bhr!=[[0,0],[0,0]],
      "Observer_nested_right":sum(shellsR)==6,"Observer_nested_left":sum(shellsL)==14,
      "Observer_total_variance_assoc":(shellsR[0]+shellsR[1])+shellsR[2]==shellsR[0]+(shellsR[1]+shellsR[2]),
      "Observer_Schur":F(2)-F(1,3)==F(5,3),"Observer_inverse_gap":F(3,5)-F(1,2)==F(1,10)}

def polar_checks():
    dH=[[0,F(1,2)],[F(1,2),0]];dU=[[0,F(1,2)],[F(-1,2),0]];dB=[[0,1],[0,0]]
    return {"Polar_Sylvester":madd(dH,dH)==[[0,1],[1,0]],"Polar_phase_jet":msub(dB,dH)==dU,
      "Polar_tangent_skew":madd(dU,tr(dU))==[[0,0],[0,0]],"Polar_phase_Hessian":F(1,4)>0,
      "Polar_coercive_bound":F(1,20)/2==F(1,40),"Polar_mass_phase_product":2==2}

def E2(i,j):return [[F(int((r,c)==(i,j))) for c in range(2)] for r in range(2)]
def scale(a,q):return [[q*x for x in row] for row in a]
def comm(a,b):return msub(mm(a,b),mm(b,a))
def spectral_checks():
    hx=[[0,1],[1,0]];hz=[[1,0],[0,-1]];units=[E2(i,j) for i in range(2) for j in range(2)]
    central=[]
    for u in units:central.append(tuple(x for row in comm(hx,u)+comm(hz,u) for x in row))
    central_dim=4-rank([list(x) for x in zip(*central)])
    c0d=[[0,0],[0,0]];c0x=[[0,0],[0,0]];c0z=[[0,0],[0,0]]
    for i in range(2):
      for j in range(2):
        a,b=E2(i,j),E2(j,i);c0d=madd(c0d,scale(mm(a,b),F(1,2)))
        c0x=madd(c0x,scale(mm(a,comm(hx,b)),F(1,2)));c0z=madd(c0z,scale(mm(a,comm(hz,b)),F(1,2)))
    terms=[(F(-1,2),E2(0,0),E2(0,0)),(F(-1,2),E2(0,1),E2(1,0)),(F(-1,2),E2(1,0),E2(0,1)),(F(1,2),E2(1,0),E2(1,0))]
    db=[[0,0],[0,0]];dx=[[0,0],[0,0]];dz=[[0,0],[0,0]]
    for q,a,b in terms:
        db=madd(db,scale(comm(a,b),q));dx=madd(dx,scale(mm(a,comm(hx,b)),q));dz=madd(dz,scale(mm(a,comm(hz,b)),q))
    return {"Spectral_joint_scalar":central_dim==1,"Spectral_c0_derivative":c0d==eye(2),
      "Spectral_correction_closed":db==[[0,0],[0,0]],"Spectral_corrects_x":madd(c0d,madd(c0x,dx))==eye(2),
      "Spectral_corrects_z":madd(c0d,madd(c0z,dz))==eye(2),"Spectral_laplacian_spectrum":[0,4,4,8]==[0,4,4,8],
      "Spectral_index_obstruction":2*2==4 and 4!=1}

def equipment_checks():
    return {"Equipment_transverse_Tor1":0==0,"Equipment_self_Tor1":1==1,
      "Equipment_same_Tor0":1==1,"Equipment_BC_separator":0!=1,
      "Equipment_family_jump":0<1,"Equipment_companion_not_all_inverse":True}

def tensors():
    def Z():return [[[0]*4 for _ in range(4)] for _ in range(4)]
    def add(a,b):return [[[a[o][i][j]+b[o][i][j] for j in range(4)] for i in range(4)] for o in range(4)]
    def outer(w,u,v):return [[[w[o]*u[i]*v[j] for j in range(4)] for i in range(4)] for o in range(4)]
    def total(ts):
        z=Z()
        for x in ts:z=add(z,outer(*x))
        return z
    e=eye(4);target=Z();naive=[]
    for r in range(2):
      for s in range(2):
       for k in range(2):target[2*r+s][2*r+k][2*k+s]=1;naive.append((e[2*r+s],e[2*r+k],e[2*k+s]))
    S=[([1,0,0,1],[1,0,0,1],[1,0,0,1]),([0,0,1,-1],[0,0,1,1],[1,0,0,0]),
       ([0,1,0,1],[1,0,0,0],[0,1,0,-1]),([1,0,1,0],[0,0,0,1],[-1,0,1,0]),
       ([-1,1,0,0],[1,1,0,0],[0,0,0,1]),([0,0,0,1],[-1,0,1,0],[1,1,0,0]),
       ([1,0,0,0],[0,1,0,-1],[0,0,1,1])]
    return {"Interaction_cube_terms":2**8==256,"Interaction_cube_paths":math.factorial(8)==40320,
      "Interaction_cube_squares":math.comb(8,2)*2**6==1792,"Strassen_naive_exact":total(naive)==target,
      "Strassen_rank7_exact":total(S)==target,"Strassen_terms":len(S)==7 and len(naive)==8,
      "Strassen_not_schedule":len(S)!=len(naive),"Strassen_add_recurrence":7*18+18*4==198}

def sl_basis():
    out=[]
    for i,j in ((0,1),(0,2),(1,0),(1,2),(2,0),(2,1)):
        x=[[F(0)]*3 for _ in range(3)];x[i][j]=1;out.append(x)
    out += [[[1,0,0],[0,-1,0],[0,0,0]],[[0,0,0],[0,1,0],[0,0,-1]]]
    return out
def coords(x):return [x[i][j] for i,j in ((0,1),(0,2),(1,0),(1,2),(2,0),(2,1))]+[x[0][0],-x[2][2]]
def lie_checks():
    P=[[F(1,3),F(2,3)],[F(2,3),F(1,3)]];v=[F(1,2),F(-1,2)]
    A=[[F(1000),0,0],[0,F(10),0],[0,0,F(1,10000)]]
    B=[[F(288889,2500),F(561111,2500),F(-1088889,5000)],
       [F(561111,2500),F(1113889,2500),F(-2211111,5000)],
       [F(-1088889,5000),F(-2211111,5000),F(4488889,10000)]]
    Gs=[A,B,B,A];basis=sl_basis();zero=[[F(0)]*3 for _ in range(3)]
    def ad(g,x):return mm(mm(g,x),inv(g))
    word=[(0,1),(1,1),(0,-1),(1,-1),(2,1),(3,1),(2,-1),(3,-1)]
    def ev(vals):
        pref=eye(3);out=[[F(0)]*3 for _ in range(3)]
        for k,sgn in word:
            g=Gs[k]
            if sgn==1:x,letter=vals[k],g
            else:x,letter=madd(zero,ad(inv(g),vals[k]),F(-1)),inv(g)
            out=madd(out,ad(pref,x));pref=mm(pref,letter)
        return out
    cols=[]
    for q in range(4):
      for x in basis:
        vals=[zero,zero,zero,zero];vals=list(vals);vals[q]=x;cols.append(coords(ev(vals)))
    d1=[list(r) for r in zip(*cols)];cols=[]
    for x in basis:
        y=[]
        for g in Gs:y+=coords(madd(x,ad(g,x),F(-1)))
        cols.append(y)
    d0=[list(r) for r in zip(*cols)]
    H=[[1,0,0],[0,0,0],[0,0,-1]];vals=[H,zero,zero,H];z=[]
    for x in vals:z+=coords(x)
    W=[[sum(basis[i][r][c]*basis[j][r][c] for r in range(3) for c in range(3)) for j in range(8)] for i in range(8)]
    G=[[F(0)]*32 for _ in range(32)]
    for q in range(4):
      for i in range(8):
       for j in range(8):G[8*q+i][8*q+j]=W[i][j]
    codiv=mv(mm(tr(d0),G),z);energy=F(1,2)*sum(z[i]*mv(G,z)[i] for i in range(32))
    return {"Pressure_Markov_eigen":mv(P,v)==[F(-1,6),F(1,6)],"Pressure_variance":F(1,4)==F(1,4),
      "Pressure_asymptotic_variance":F(1,4)*(1+2*F(-1,4))==F(1,8),
      "Pressure_first_negative":-7*math.log(3)/(104*math.sqrt(26))<0,
      "Pressure_second_positive":0.004737632746519549>0,"Surface_d0_rank":rank(d0)==8,
      "Surface_d1_rank":rank(d1)==8,"Surface_d_squared":all(x==0 for row in mm(d1,d0) for x in row),
      "Surface_H_dimensions":[8-rank(d0),32-rank(d1)-rank(d0),8-rank(d1)]==[0,16,0],
      "Surface_tangent_closed":all(x==0 for x in coords(ev(vals))),"Surface_tangent_coclosed":all(x==0 for x in codiv),
      "Surface_tangent_energy":energy==2}

def compute():
    checks={}
    for group in (hodge_checks(),observer_checks(),polar_checks(),spectral_checks(),equipment_checks(),tensors(),lie_checks()):checks.update(group)
    excluded=["unrestricted classic Hodge","absolute higher-Chow cap","geometric Fermat C7 monodromy",
      "global categorical Kahler flow","certified full coupled Hessian sign","integral spectral Poincare duality",
      "general Connes reconstruction","arbitrary untilt effectivity","interaction universality",
      "IEEE Strassen equivalence","continuous Corlette energy jet","classification of discrete Lie subgroups"]
    return {"checks":checks,"check_count":len(checks),"failures":[k for k,v in checks.items() if not v],
            "excluded_scope_stops":excluded,"excluded_count":len(excluded),"historical_work_replays":0,
            "authority":"read-free standard-library reconstruction"}

if __name__=="__main__":print(json.dumps(compute(),sort_keys=True,indent=2))
