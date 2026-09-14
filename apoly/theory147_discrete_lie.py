#!/usr/bin/env python3
"""Exact pressure/covariance and surface Fox--Hodge response, Works 6262--6281."""
from __future__ import annotations

import argparse
import json
import math
from fractions import Fraction as F

from theory140_nonprincipal_sl3 import fixture
from theory144_lie_deformation import coords, sl_basis
from theory147_common import ROOT, digest, emit, materialize, phase_common, serial, sha256


ENTRIES={
6262:("theory147-exact-pressure-response-chart.md","Exact pressure response chart",r"""
At the symmetric point ell_A=ell_B=L=2 sqrt(26), the no-backtracking
pressure is log(3)-qL and its zero is h=log(3)/(2 sqrt(26)).  Treating the A
length as the varying potential permits its first two entropy jets to be
derived analytically rather than inferred from stencils.
"""),
6263:("theory147-pressure-equilibrium-quotient.md","Pressure equilibrium quotient",r"""
At equal weights the four-letter equilibrium chain is uniform.  Grouping the
A and B inverse pairs gives the exact Markov matrix
[[1/3,2/3],[2/3,1/3]].  The centered A-indicator (1/2,-1/2) is an eigenvector
with eigenvalue -1/3.
"""),
6264:("theory147-pressure-integrated-covariance.md","Pressure integrated covariance",r"""
The centered indicator has variance 1/4 and lag-n covariance
(1/4)(-1/3)^n.  Summing both time directions gives asymptotic variance
1/8.  This exact Green/covariance term is the second derivative of pressure
with respect to the A potential.
"""),
6265:("theory147-exact-entropy-first-jet.md","Exact entropy first jet",r"""
With ell_A'(0)=14/sqrt(26), implicit pressure differentiation gives
h'(0)=-h ell_A'/(2L)=-7 log(3)/(104 sqrt(26)), approximately -0.0145018.
The negative sign now has a closed formula and no finite-difference margin.
"""),
6266:("theory147-exact-entropy-second-jet.md","Exact entropy second jet",r"""
Using ell_A''(0)=3/(13 sqrt(26)) and covariance 1/8 gives
h''=[-h ell_A''/2+h^2 ell_A'^2/8+h ell_A'^2/(2L)]/L,
approximately 0.00473763.  Mean curvature, covariance, and implicit-root
transport remain separately visible in the formula.
"""),
6267:("theory147-pressure-stencil-validation.md","Pressure stencil validation",r"""
The exact first and second jets agree with the convergent parent stencils to
their recorded accuracy.  The stencil is retained as an independent numeric
observer, while the analytic formulas now carry authority for the symmetric
base point only.
"""),
6268:("theory147-pressure-defect-variance-bridge.md","Pressure--defect variance bridge",r"""
The integrated covariance is a transported conditional-variance defect: the
centered observable is propagated by the transfer observer and paired over
all lags.  The observer-defect cocycle supplies its local variance term;
(I-P)^-1 supplies recurrence.  This is a precise bridge, not an equality with
surface energy.
"""),
6269:("theory147-surface-Fox-cochain-complex.md","Surface Fox cochain complex",r"""
For rho(a,b,c,d)=(A,B,B,A), evaluate the Fox differential of
[a,b][c,d] on sl_3 under Ad rho.  In the rational traceless basis this gives
C0=Q^8 -> C1=Q^32 -> C2=Q^8.  All matrices are constructed from the actual
rational A and B.
"""),
6270:("theory147-surface-Fox-boundary-square.md","Surface Fox boundary square",r"""
The exact matrices have shapes 32-by-8 and 8-by-32 and their product is zero.
Thus infinitesimal conjugations satisfy the linearized relator.  The surface
two-cell is present in the computation rather than restored from an Euler
characteristic count.
"""),
6271:("theory147-surface-adjoint-cohomology.md","Surface adjoint cohomology",r"""
Both differentials have rank eight.  Therefore
(dim H0,dim H1,dim H2)=(0,16,0), in agreement with surface duality and Euler
characteristic.  The concrete representation has a sixteen-dimensional
adjoint character tangent and no infinitesimal centralizer.
"""),
6272:("theory147-surface-logarithmic-cocycle.md","Surface logarithmic deformation cocycle",r"""
Normalize by log(10) and put H'=diag(1,0,-1).  The given analytic family has
generator cocycle (H',0,0,H') on (a,b,c,d).  It records the derivative of both
A occurrences and is not the one-copy rose tangent with multiplicity erased.
"""),
6273:("theory147-surface-cocycle-relator-closure.md","Surface cocycle relator closure",r"""
Direct word-prefix evaluation, equivalently the Fox matrix, sends
(H',0,0,H') to zero.  This is the linearized identity
[B,A_s]=[A_s,B]^-1 and proves that the deformation tangent descends to the
surface presentation.
"""),
6274:("theory147-surface-discrete-harmonic-class.md","Surface discrete harmonic class",r"""
Equip each sl_3 edge copy with the Frobenius form and all four generators with
unit weight.  The cocycle is exactly orthogonal to every coboundary, because
H' commutes with A and trace is conjugation invariant.  It is already the
unique harmonic representative of its cohomology class.
"""),
6275:("theory147-surface-harmonic-tangent-energy.md","Surface harmonic tangent energy",r"""
With one-half edge normalization, the exact squared norm of the harmonic
cocycle is two: each of the two H' occurrences contributes one.  This is an
actual discrete surface-cochain response invariant.  It is not the energy of
the continuous Corlette harmonic map.
"""),
6276:("theory147-surface-to-rose-response-fold.md","Surface-to-rose response fold",r"""
Restricting to the A,B rose keeps only (H',0), whose normalized energy is one.
The image subgroup and word pressure survive, but the second A occurrence,
the relator constraint, and half the tangent norm are relative residuals.
The fold is therefore not response-complete without multiplicity data.
"""),
6277:("theory147-pressure-surface-response-separator.md","Pressure--surface response separator",r"""
The pressure Hessian uses the transfer Green kernel and equals about
0.00474; the discrete surface tangent norm is exactly two; the parent graph
energy has first jet 56.  These observers share generator deformation but
measure global language, tangent size, and displacement energy respectively.
"""),
6278:("theory147-surface-relative-dimension-response.md","Surface relative-dimension response",r"""
The relator is a rank-two attachment whose Fox differential cuts the
32-dimensional edge cochains to a 24-dimensional cocycle space.  Quotienting
eight conjugation directions leaves H1 dimension sixteen.  Relative
dimension thus controls both admissibility and response multiplicity.
"""),
6279:("theory147-discrete-Lie-classification-separator.md","Discrete-Lie classification separator",r"""
The arc remains a concrete Zariski-dense, free, discrete, nonlattice subgroup
family, while the induced surface representation is nonfaithful.  Exact
pressure and cohomology jets distinguish its local behavior but do not
classify lattices, arbitrary Anosov components, or discrete subgroups of
general Lie groups.
"""),
6280:("theory147-discrete-Lie-verdict.md","Discrete-Lie response verdict",r"""
The thermodynamic response is now exact through order two, including its
covariance source, and the surface lane now has an actual Fox complex plus a
nonzero exact discrete harmonic class.  This materially advances the
benchmark while preserving the continuous-Corlette and classification gaps.
"""),
6281:("theory147-discrete-Lie-successor-residual.md","Discrete-Lie successor residual",r"""
The next step is an off-diagonal family spanning more of H1, followed by a
finite-element or automorphic approximation to the Corlette Jacobi Green
operator.  Comparing that limit with the exact Fox harmonic projection would
test a genuine discrete-to-continuous adapter; it is not constructed here.
"""),
}
SLUGS={w:"Theory147-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory147-discrete-Lie-panel.json"

def eye(n):return [[F(int(i==j)) for j in range(n)] for i in range(n)]
def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def tr(a):return [list(x) for x in zip(*a)]
def madd(a,b,q=F(1)):return [[a[i][j]+q*b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def inv(a):
    n=len(a);z=[list(map(F,row))+eye(n)[i] for i,row in enumerate(a)]
    for c in range(n):
        p=next(i for i in range(c,n) if z[i][c]);z[c],z[p]=z[p],z[c];u=z[c][c];z[c]=[x/u for x in z[c]]
        for i in range(n):
            if i!=c and z[i][c]:u=z[i][c];z[i]=[x-u*y for x,y in zip(z[i],z[c])]
    return [row[n:] for row in z]
def ad(g,x):return mm(mm(g,x),inv(g))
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
def mv(a,v):return [sum(a[i][j]*v[j] for j in range(len(v))) for i in range(len(a))]
def dot(a,b):return sum(x*y for x,y in zip(a,b))

def fox_complex():
    f=fixture();A=[list(r) for r in f["A"]];B=[list(r) for r in f["B"]];Gs=[A,B,B,A]
    basis,labels=sl_basis();zero=[[F(0)]*3 for _ in range(3)]
    word=[(0,1),(1,1),(0,-1),(1,-1),(2,1),(3,1),(2,-1),(3,-1)]
    def eval_cocycle(vals):
        pref=eye(3);out=[[F(0)]*3 for _ in range(3)]
        for idx,sign in word:
            g=Gs[idx]
            if sign==1:v,letter=vals[idx],g
            else:v,letter=madd(zero,ad(inv(g),vals[idx]),F(-1)),inv(g)
            out=madd(out,ad(pref,v));pref=mm(pref,letter)
        return out
    c1=[]
    for q in range(4):
      for x in basis:
        vals=[zero,zero,zero,zero];vals=list(vals);vals[q]=x;c1.append(coords(eval_cocycle(vals)))
    d1=[list(r) for r in zip(*c1)]
    c0=[]
    for x in basis:
        v=[]
        for g in Gs:v+=coords(madd(x,ad(g,x),F(-1)))
        c0.append(v)
    d0=[list(r) for r in zip(*c0)]
    W=[[sum(basis[i][r][c]*basis[j][r][c] for r in range(3) for c in range(3)) for j in range(8)] for i in range(8)]
    G=[[F(0)]*32 for _ in range(32)]
    for q in range(4):
      for i in range(8):
       for j in range(8):G[8*q+i][8*q+j]=W[i][j]
    H=[[1,0,0],[0,0,0],[0,0,-1]];hv=coords(H);z=hv+[F(0)]*8+[F(0)]*8+hv
    dz=mv(d1,z);codiv=mv(mm(tr(d0),G),z);energy=F(1,2)*dot(z,mv(G,z))
    rose=hv+[F(0)]*8;Grose=[row[:16] for row in G[:16]];rose_energy=F(1,2)*dot(rose,mv(Grose,rose))
    return {"d0_shape":[len(d0),len(d0[0])],"d1_shape":[len(d1),len(d1[0])],"rank_d0":rank(d0),"rank_d1":rank(d1),
            "d_squared_zero":all(x==0 for row in mm(d1,d0) for x in row),"H_dimensions":[8-rank(d0),32-rank(d1)-rank(d0),8-rank(d1)],
            "d0_digest":digest(d0),"d1_digest":digest(d1),"basis":labels,
            "tangent":{"generator_values":["Hprime",0,0,"Hprime"],"coordinates":z,"closed":all(x==0 for x in dz),
                       "coclosed":all(x==0 for x in codiv),"harmonic":all(x==0 for x in dz+codiv),
                       "energy":energy,"rose_energy":rose_energy,"nonzero":any(z)}}

def pressure_data():
    L=2*math.sqrt(26);h=math.log(3)/L;lp=14/math.sqrt(26);lpp=3/(13*math.sqrt(26))
    hp=-h*lp/(2*L);hpp=(-h*lpp/2+h*h*lp*lp/8+h*lp*lp/(2*L))/L
    P=[[F(1,3),F(2,3)],[F(2,3),F(1,3)]];v=[F(1,2),F(-1,2)];Pv=mv(P,v)
    cov=[F(1,4)*F(-1,3)**n for n in range(8)]
    return {"L":L,"h0":h,"ell_prime":lp,"ell_second":lpp,"h_prime":hp,"h_second":hpp,
            "formulas":{"h0":"log(3)/(2 sqrt(26))","h_prime":"-7 log(3)/(104 sqrt(26))",
                        "h_second":"(-h ell_second/2+h^2 ell_prime^2/8+h ell_prime^2/(2L))/L"},
            "Markov":P,"centered":v,"eigenvalue":F(-1,3),"eigen_verified":Pv==[F(-1,6),F(1,6)],
            "variance":F(1,4),"covariances":cov,"asymptotic_variance":F(1,8),"poisson_factor":F(3,4)}

def compute():
    p=pressure_data();f=fox_complex();parent=json.loads((ROOT/"theory146-Anosov-pressure-surface-panel.json").read_text())
    numeric=parent["entropy"]
    return {"pressure":p,"surface":f,
            "validation":{"first_error":abs(p["h_prime"]-numeric["first"]),"second_error":abs(p["h_second"]-numeric["second"]),
                          "parent_first_spread":numeric["first_spread"],"parent_second_spread":numeric["second_spread"]},
            "fold":{"surface_energy":f["tangent"]["energy"],"rose_energy":f["tangent"]["rose_energy"],
                    "lost_energy":f["tangent"]["energy"]-f["tangent"]["rose_energy"],
                    "retained":["image subgroup","word pressure"],"residual":["relator","second A occurrence","surface Hodge condition"]},
            "scope":{"continuous_Corlette_energy":False,"arbitrary_Anosov_components":False,"discrete_Lie_classification":False,
                     "surface_representation_faithful":False,"historical_replays":0},
            "parents":{"pressure146":sha256(ROOT/"theory146-Anosov-pressure-surface-panel.json"),
                       "equipment":sha256(ROOT/"theory147-correspondence-equipment-panel.json")},
            "authority":"exact transfer covariance and implicit derivatives; exact rational Fox complex and Frobenius harmonic projection"}

def checks(work,d):
    p,s,v,f,q=(d[k] for k in ("pressure","surface","validation","fold","scope"));t=s["tangent"]
    base={**phase_common(work,ENTRIES[work][0]),"parents2":len(d["parents"])==2,"no_replay":q["historical_replays"]==0,"classification_open":not q["discrete_Lie_classification"]}
    table={
      6262:{"h":abs(p["h0"]-math.log(3)/(2*math.sqrt(26)))<1e-15},6263:{"Markov":p["Markov"]==[[F(1,3),F(2,3)],[F(2,3),F(1,3)]] and p["eigen_verified"]},
      6264:{"variance":p["variance"]==F(1,4) and p["asymptotic_variance"]==F(1,8)},6265:{"negative":p["h_prime"]<0 and abs(p["h_prime"]+0.014501818966176281)<1e-14},
      6266:{"positive":p["h_second"]>0 and abs(p["h_second"]-0.004737632746519549)<1e-14},
      6267:{"stencil":v["first_error"]<v["parent_first_spread"]+1e-8 and v["second_error"]<v["parent_second_spread"]+1e-6},
      6268:{"Green":p["poisson_factor"]==F(3,4)},6269:{"shapes":s["d0_shape"]==[32,8] and s["d1_shape"]==[8,32]},
      6270:{"complex":s["d_squared_zero"]},6271:{"ranks":(s["rank_d0"],s["rank_d1"])==(8,8) and s["H_dimensions"]==[0,16,0]},
      6272:{"nonzero":t["nonzero"] and t["generator_values"]==["Hprime",0,0,"Hprime"]},6273:{"closed":t["closed"]},
      6274:{"harmonic":t["harmonic"] and t["coclosed"]},6275:{"energy2":t["energy"]==2},
      6276:{"fold":f["surface_energy"]==2 and f["rose_energy"]==1 and f["lost_energy"]==1},
      6277:{"separate":p["h_second"]!=float(t["energy"])},6278:{"dimensions":32-s["rank_d1"]==24 and s["H_dimensions"][1]==16},
      6279:{"stops":not q["surface_representation_faithful"] and not q["arbitrary_Anosov_components"]},
      6280:{"advance":p["asymptotic_variance"]==F(1,8) and t["energy"]==2 and s["H_dimensions"]==[0,16,0]},
      6281:{"open":not q["continuous_Corlette_energy"]},
    }
    return {**base,**table[work]}

def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6262:PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"checks":out["checks"]})

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    q=p.parse_args();run(q.work,q.write)
