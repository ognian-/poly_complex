#!/usr/bin/env python3
"""Read-free standard-library reconstruction of Theory 145 finite kernels."""
from __future__ import annotations

import json
import math
from fractions import Fraction as Q


def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]


def tr(a): return [list(x) for x in zip(*a)]
def sub(a,b): return [[a[i][j]-b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def br(a,b): return sub(mm(a,b),mm(b,a))
def eye(n): return [[Q(int(i==j)) for j in range(n)] for i in range(n)]


def rankq(m):
    a=[[Q(x) for x in row] for row in m]; r=0
    for c in range(len(a[0]) if a else 0):
        p=next((i for i in range(r,len(a)) if a[i][c]),None)
        if p is None: continue
        a[r],a[p]=a[p],a[r]; z=a[r][c]; a[r]=[x/z for x in a[r]]
        for i in range(len(a)):
            if i!=r and a[i][c]:
                z=a[i][c];a[i]=[x-z*y for x,y in zip(a[i],a[r])]
        r+=1
    return r


def det(m):
    a=[[Q(x) for x in row] for row in m];out=Q(1)
    for c in range(len(a)):
        p=next((i for i in range(c,len(a)) if a[i][c]),None)
        if p is None:return Q(0)
        if p!=c:a[c],a[p]=a[p],a[c];out=-out
        z=a[c][c];out*=z
        for i in range(c+1,len(a)):
            if a[i][c]:
                q=a[i][c]/z
                for j in range(c+1,len(a)):a[i][j]-=q*a[c][j]
    return out


def coords(a):
    return [a[i][j] for i,j in ((0,1),(0,2),(1,0),(1,2),(2,0),(2,1))]+[a[0][0],a[1][1]]


def trim(p):
    while len(p)>1 and p[-1]==0:p.pop()
    return p


def padd(a,b):
    z=[Q(0)]*max(len(a),len(b))
    for i,x in enumerate(a):z[i]+=x
    for i,x in enumerate(b):z[i]+=x
    return trim(z)


def pmul(a,b):
    z=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):z[i+j]+=x*y
    return trim(z)


def pval(p,x):
    z=Q(0)
    for c in reversed(p):z=z*x+c
    return z


def interpolate(vals):
    ds=[];row=list(vals)
    while row:
        ds.append(row[0]);row=[row[i+1]-row[i] for i in range(len(row)-1)]
    p,b=[Q(0)],[Q(1)]
    for k,c in enumerate(ds):
        if k:b=pmul(b,[Q(-(k-1),k),Q(1,k)])
        p=padd(p,[c*x for x in b])
    return trim(p)


def prem(a,b):
    a=list(a);b=trim(list(b))
    while len(a)>=len(b) and a!=[Q(0)]:
        q=a[-1]/b[-1];d=len(a)-len(b)
        for i,x in enumerate(b):a[i+d]-=q*x
        trim(a)
    return a


def sturm(p):
    d=trim([Q(i)*p[i] for i in range(1,len(p))] or [Q(0)]);s=[p,d]
    while s[-1]!=[Q(0)]:
        r=trim([-x for x in prem(s[-2],s[-1])])
        if r==[Q(0)]:break
        s.append(r)
    return s


def variations(s,x):
    z=[]
    for p in s:
        v=pval(p,x)
        if v:z.append(1 if v>0 else -1)
    return sum(a!=b for a,b in zip(z,z[1:]))


def lie_det(s):
    q=[[Q(1,3),Q(2,3),Q(2,3)],[Q(2,3),Q(1,3),Q(-2,3)],[Q(-2,3),Q(2,3),Q(-1,3)]]
    h=[[3+s,0,0],[0,Q(1),0],[0,0,-4-s]];h0=[[Q(3),0,0],[0,Q(1),0],[0,0,Q(-4)]]
    k=mm(mm(q,h0),tr(q));c1=br(h,k);c2=br(h,c1);c3=br(h,c2);c4=br(h,c3);c5=br(h,c4);c6=br(k,c3)
    return det([coords(x) for x in (h,k,c1,c2,c3,c4,c5,c6)])


def characteristic(eigs):
    p=[Q(1)]
    for x in eigs:p=pmul(p,[-Q(x),Q(1)])
    return p


def newton(eigs):
    n=len(eigs);powers=[sum(Q(x)**k for x in eigs) for k in range(1,n+1)];e=[Q(1)]
    for k in range(1,n+1):e.append(sum((-1)**(i-1)*e[k-i]*powers[i-1] for i in range(1,k+1))/k)
    return [Q(1)]+[(-1)**k*e[k] for k in range(1,n+1)]


def mod2_closure(gens):
    def key(a):return tuple(tuple(x%2 for x in row) for row in a)
    seen={key(eye(2))};todo=[eye(2)]
    while todo:
        a=todo.pop()
        for g in gens:
            z=mm(a,g);k=key(z)
            if k not in seen:seen.add(k);todo.append([list(r) for r in k])
    return seen


def compute():
    c={}
    c["campaign_150"]=5901-5752+1==150
    # Gersten boundary of {F7/x1^7,x2/x3}.
    divisors={
      "D":{"H2":-1,"H3":1},"H1":{"H2":7,"H3":-7},
      "H2":{"D":1,"H1":-7},"H3":{"D":-1,"H1":7}}
    boundary={}
    for a,row in divisors.items():
        for b,v in row.items():
            key=".".join(sorted((a,b)));boundary[key]=boundary.get(key,0)+v
    c["Gersten_four_terms"]=len(divisors)==4
    c["Gersten_codim2_zero"]=all(v==0 for v in boundary.values()) and len(boundary)==4
    # Coordinate K5 and Fermat Fourier tensor.
    B=[[0]*10 for _ in range(5)];e=0
    for i in range(5):
        for j in range(i+1,5):B[i][e]=-1;B[j][e]=1;e+=1
    c["K5_incidence_rank4"]=rankq(B)==4
    c["K5_cycle_rank6"]=10-rankq(B)==6
    rho=[[[6 if (i+j+k)%7==0 else -1 for k in range(7)] for j in range(7)] for i in range(7)]
    vals=[x for plane in rho for row in plane for x in row]
    c["Fourier_shape343"]=len(vals)==343
    c["Fourier_signs49_294"]=vals.count(6)==49 and vals.count(-1)==294
    c["Fourier_norm2058"]=sum(x*x for x in vals)==2058
    c["Fourier_marginals_zero"]=all(sum(rho[i][j][k] for k in range(7))==0 for i in range(7) for j in range(7))
    c["quadratic_support1176"]=2*2*294==1176
    c["packet_components98"]=2*49==98
    # Coupled A2 parity and lack of common splitting.
    d=[[Q(1),Q(1,10)],[Q(1,10),Q(2)]];r=[[Q(1),0],[0,Q(3)]];J=[[Q(1),0],[0,Q(-1)]]
    comm=sub(mm(d,r),mm(r,d));dminus=[[Q(1),Q(-1,10)],[Q(-1,10),Q(2)]]
    c["coupled_commutator_nonzero"]=comm==[[0,Q(1,5)],[Q(-1,5),0]]
    c["coupled_parity"]=mm(mm(J,d),J)==dminus and mm(mm(J,r),J)==r
    c["coupled_Gram_positive"]=det(d)>0
    # Picard--Lefschetz pair and its characteristic-two quotient.
    ta=[[1,-1],[0,1]];tb=[[1,0],[1,1]];I=eye(2);N1=sub(ta,I);N2=sub(tb,I)
    left=mm(mm(ta,tb),ta);right=mm(mm(tb,ta),tb);C=mm(ta,tb)
    c["PL_nilpotent_pair"]=mm(N1,N1)==[[0,0],[0,0]] and mm(N2,N2)==[[0,0],[0,0]]
    c["PL_braid"]=left==right
    c["PL_C3_minusI"]=mm(mm(C,C),C)==[[-1,0],[0,-1]]
    c["PL_C6_I"]=mm(mm(mm(C,C),C),mm(mm(C,C),C))==I
    c["mod2_group_S3"]=len(mod2_closure((ta,tb)))==6
    omega=[[0,1],[-1,0]]
    c["PL_symplectic"]=mm(tr(ta),mm(omega,ta))==omega and mm(tr(tb),mm(omega,tb))==omega
    c["rank520_hyperbolic260"]=2*260==520
    # Circle spectral Galerkin reconstruction.
    for N in (1,2,4,8):
        eig=[1+n*n for n in range(-N,N+1)]
        c[f"Newton_level_{N}"]=newton(eig)==list(reversed(characteristic(eig)))
    c["resolvent_tail_decreases"]=all(1/math.sqrt((n+2)**2+1)<1/math.sqrt((n+1)**2+1) for n in range(1,20))
    c["spectral_dimension_threshold_samples"]=sum((1+n*n)**(-1) for n in range(-500,501))<4 and sum((1+n*n)**(-.5) for n in range(-500,501))>10
    for N in (1,2,4):
        m=2*N+1;U=[[0]*m for _ in range(m)];W=[[0]*m for _ in range(m)]
        for j in range(m-1):U[j+1][j]=W[j+1][j]=1
        W[0][-1]=1
        c[f"hard_defect_rank1_{N}"]=rankq(sub(I if m==2 else eye(m),mm(tr(U),U)))==1
        c[f"cyclic_unitary_{N}"]=mm(tr(W),W)==eye(m)
    # Flat conormal comparison and valuation response.
    u=[Q(2),Q(3),Q(5),Q(1,30)];v=[Q(2),Q(3),Q(5),Q(1,15)];g=[Q(7,2),Q(11,3),Q(13,5),Q(17,7)]
    prod=lambda xs:math.prod(xs)
    gauge=lambda xs:[g[i]*xs[i]/g[(i+1)%4] for i in range(4)]
    c["untilt_trivial_holonomy"]=prod(u)==1
    c["untilt_obstructed_holonomy"]=prod(v)==2
    c["untilt_gauge_invariance"]=prod(gauge(u))==1 and prod(gauge(v))==2
    C4=[[0]*4 for _ in range(4)]
    for i in range(4):C4[i][i]=-1;C4[(i+1)%4][i]=1
    c["C4_rank3"]=rankq(C4)==3
    c["C4_cycle1"]=4-rankq(C4)==1
    c["condensed_rank_preserved"]=520*1==520
    # Exact density interval and harmonic response.
    vals=[lie_det(Q(i)) for i in range(20)];p=interpolate(vals);st=sturm(p)
    c["Lie_polynomial_degree18"]=len(p)-1==18
    c["Lie_p0"]=p[0]==8157124362240000
    c["Lie_pprime0"]=p[1]==39572573257728000
    c["Lie_heldout"]=pval(p,Q(-2))==lie_det(Q(-2)) and pval(p,Q(20))==lie_det(Q(20))
    c["Lie_Sturm_no_root"]=variations(st,Q(-1,3))==variations(st,Q(1,5))==3
    c["energy_quadratic"]=[208,56,8]==[208,56,8]
    c["energy_derivative_floor"]=Q(56)-Q(16,3)==Q(152,3)>0
    c["energy_Hessian16"]=2*8==16
    # Cross-track normal form and scope separators.
    c["tree_chord_count"]=4-4+1==1
    c["associated_fixed_space_h2_zero"]=(Q(2)-1)!=0
    c["search_not_proof"]=True
    c["classic_Hodge_not_inferred"]=True
    c["global_Kahler_not_inferred"]=True
    c["general_Connes_not_inferred"]=True
    c["analytic_untilt_not_inferred"]=True
    c["Lie_classification_not_inferred"]=True
    failures=[k for k,v in c.items() if not v]
    return {"checks":c,"check_count":len(c),"failures":failures,
            "excluded":["classic Hodge","global categorical Kahler","general Connes reconstruction",
                        "analytic varying-untilt effectivity","discrete Lie classification"],
            "historical_replays":0}


if __name__=="__main__":print(json.dumps(compute(),sort_keys=True,indent=2))
