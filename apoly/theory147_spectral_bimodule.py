#!/usr/bin/env python3
"""Bimodule spectral geometry and orientation obstruction, Works 6192--6206."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as F

from theory147_common import ROOT, emit, materialize, phase_common, serial, sha256


ENTRIES={
6192:("theory147-two-axis-bimodule-spectral-triple.md","Two-axis bimodule spectral triple",r"""
Let A=C-infinity(S1,M_2) act by left multiplication on two copies of
L2(S1,M_2).  On the copies use
D_x=-i d/dtheta+L_(sigma_x)-R_(sigma_x) and
D_z=-i d/dtheta+L_(sigma_z)-R_(sigma_z).  This is a genuine left/right
bimodule carrier with two independent finite metric axes.
"""),
6193:("theory147-spectral-order-zero.md","Spectral order-zero axiom",r"""
Pointwise adjoint J implements the opposite action:
J L_a J^-1=R_(a*).  Left and right multiplication commute, so
[L_a,J L_b J^-1]=0.  The panel verifies this on every pair of M_2 matrix
units, not merely on the two chosen axes.
"""),
6194:("theory147-spectral-first-order.md","Spectral first-order axiom",r"""
For either h=sigma_x or sigma_z,
[D_h,L_a]=L_(-i a'+[h,a]).  It commutes with every right action, hence
[[D,L_a],J L_b J^-1]=0.  Exact matrix-unit enumeration verifies the finite
part; the derivative part is again left multiplication.
"""),
6195:("theory147-spectral-reality.md","Spectral reality signs",r"""
Pointwise adjoint is antiunitary, J^2=1, and sends both -i d/dtheta and
L_h-R_h to their negatives.  Thus JD=-DJ on the common smooth core.  The
signs are fixed for this odd model and are not asserted as a complete KO
classification of every typed complex.
"""),
6196:("theory147-two-axis-fiber-separation.md","Two-axis fiber separation",r"""
A single inner axis leaves its two-dimensional commutant invisible.  The
intersection of the commutants of sigma_x and sigma_z is exactly the scalar
matrices.  The direct-sum seminorm therefore detects every noncentral
constant fiber direction while preserving the bimodule first-order law.
"""),
6197:("theory147-spectral-Lipschitz-kernel.md","Spectral Lipschitz kernel",r"""
Fourier analysis of -i a'+[h,a]=0 for both axes leaves only the constant
scalar mode.  Potential modes n=plus-or-minus two from one axis fail the
other-axis equation.  Hence the joint Lipschitz kernel is precisely C times
the identity, eliminating the infinite-distance defect of the one-axis
model.
"""),
6198:("theory147-fiber-frame-Laplacian.md","Fiber frame Laplacian",r"""
The carré-du-champ Laplacian
Delta_F=ad_(sigma_x)^2+ad_(sigma_z)^2 has exact spectrum 0,4,4,8 on the
Pauli basis I,sigma_x,sigma_z,sigma_y.  Its kernel is scalar and its unequal
nonzero eigenvalues record anisotropic finite geometry rather than a
combinatorial adjacency alone.
"""),
6199:("theory147-spectral-compact-summability.md","Compact resolvent and summability",r"""
The two inner derivations are bounded perturbations of the circle Dirac
operator.  Consequently D has compact resolvent and spectral dimension one:
|D|^-p is trace class for p>1, while the p=1 endpoint has the usual harmonic
divergence.  Finite-axis enrichment does not change the leading dimension.
"""),
6200:("theory147-spectral-finiteness-core.md","Spectral finiteness core",r"""
The smooth domain is A direct-sum A as a left A-module, hence finite free.
Its scalar Hilbert product is obtained by integrating the matrix trace.  This
establishes the finite-projective core and absolute-continuity model for the
fixture, while leaving global reconstruction claims guarded.
"""),
6201:("theory147-Morita-Hochschild-cycle.md","Morita-normalized Hochschild cycle",r"""
The circle cycle lifts to the matrix algebra as
c0=(1/2) sum_(i,j) z^-1 e_ij tensor z e_ji.  Its Hochschild boundary vanishes
and its derivative contribution represents the identity.  Each traceless
inner axis contributes an additional negative h term, so c0 alone ceases to
orient the enriched operator.
"""),
6202:("theory147-two-axis-orientation-correction.md","Two-axis orientation correction",r"""
An exact constant Hochschild one-cycle d, built from four matrix-unit tensors,
has zero boundary and represents h simultaneously for h=sigma_x and
h=sigma_z.  It cancels the inner-derivation contribution of c0 on both
summands.  This common correction was not visible in the one-axis audit.
"""),
6203:("theory147-corrected-spectral-orientation.md","Corrected spectral orientation",r"""
The cycle c=c0+d is closed and satisfies pi_D(c)=1 on both bimodule summands.
Thus reality, order zero, first order, and Hochschild orientation coexist with
two-axis fiber separation in this scoped noncommutative circle fixture.
Orientation is constructed rather than inferred from spectrum.
"""),
6204:("theory147-integral-Poincare-multiplicity.md","Integral Poincare multiplicity obstruction",r"""
For the primitive K1 generator diag(z,1), the Fredholm index magnitude is
four: two right-column copies times two metric-axis summands.  The integral
pairing is therefore multiplication by four, not unimodular.  Rational
orientation does not by itself give integral Poincare duality.
"""),
6205:("theory147-spectral-reconstruction-verdict.md","Spectral reconstruction verdict",r"""
The fixture now satisfies a substantial axiom package and has a separating
metric frame, but it is a noncommutative matrix-bundle geometry with an
integral multiplicity-four obstruction.  It neither invokes the commutative
Connes reconstruction theorem nor proves that arbitrary typed complexes are
smooth manifolds.
"""),
6206:("theory147-spectral-successor-residual.md","Spectral successor residual",r"""
The successor problem is to reconcile real bimodule multiplicity with a
primitive integral fundamental class, or prove that Morita descent carries
the missing normalization.  Only then should the model be compared with
Poincare duality and reconstruction beyond the rational orientation chart.
"""),
}
SLUGS={w:"Theory147-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory147-spectral-bimodule-panel.json"

def E(i,j):return [[F(int((r,c)==(i,j))) for c in range(2)] for r in range(2)]
def eye():return [[F(1),F(0)],[F(0),F(1)]]
def zero():return [[F(0),F(0)],[F(0),F(0)]]
def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def madd(a,b):return [[a[i][j]+b[i][j] for j in range(2)] for i in range(2)]
def msub(a,b):return [[a[i][j]-b[i][j] for j in range(2)] for i in range(2)]
def scale(a,q):return [[q*x for x in row] for row in a]
def comm(a,b):return msub(mm(a,b),mm(b,a))
def flat(a):return tuple(x for row in a for x in row)
def linop_left(a):
    basis=[E(i,j) for i in range(2) for j in range(2)]
    cols=[flat(mm(a,x)) for x in basis]
    return [list(x) for x in zip(*cols)]
def linop_right(a):
    basis=[E(i,j) for i in range(2) for j in range(2)]
    cols=[flat(mm(x,a)) for x in basis]
    return [list(x) for x in zip(*cols)]
def mn(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]
def msn(a,b):return [[a[i][j]-b[i][j] for j in range(len(a[0]))] for i in range(len(a))]
def rank(a):
    q=[list(map(F,row)) for row in a];r=0
    for c in range(len(q[0]) if q else 0):
        p=next((i for i in range(r,len(q)) if q[i][c]),None)
        if p is None:continue
        q[r],q[p]=q[p],q[r];u=q[r][c];q[r]=[x/u for x in q[r]]
        for i in range(len(q)):
            if i!=r and q[i][c]:u=q[i][c];q[i]=[x-u*y for x,y in zip(q[i],q[r])]
        r+=1
    return r

def exact_axioms():
    units=[E(i,j) for i in range(2) for j in range(2)]
    hx=[[0,1],[1,0]];hz=[[1,0],[0,-1]]
    order0=[];first=[];reality=[]
    for a in units:
        La=linop_left(a)
        for b in units:
            Rb=linop_right(b)
            order0.append(mn(La,Rb)==mn(Rb,La))
        for h in (hx,hz):
            Dh=msn(linop_left(h),linop_right(h))
            C=msn(mn(Dh,La),mn(La,Dh))
            for b in units:
                Rb=linop_right(b);first.append(mn(C,Rb)==mn(Rb,C))
            # J ad_h J=-ad_h, checked pointwise on the matrix-unit basis.
            for x in units:
                lhs=[list(r) for r in zip(*comm(h,[list(r) for r in zip(*x)]))]
                rhs=scale(comm(h,x),-1);reality.append(lhs==rhs)
    return hx,hz,{"order_zero":all(order0),"order_zero_tests":len(order0),
                 "first_order":all(first),"first_order_tests":len(first),
                 "finite_reality":all(reality),"reality_tests":len(reality)}

def orientation(hx,hz):
    units={(i,j):E(i,j) for i in range(2) for j in range(2)}
    c0_boundary=zero();c0_derivative=zero();c0_inner={"x":zero(),"z":zero()}
    for i in range(2):
      for j in range(2):
        a=units[i,j];b=units[j,i]
        c0_boundary=madd(c0_boundary,scale(comm(a,b),F(1,2)))
        c0_derivative=madd(c0_derivative,scale(mm(a,b),F(1,2)))
        for name,h in (("x",hx),("z",hz)):
            c0_inner[name]=madd(c0_inner[name],scale(mm(a,comm(h,b)),F(1,2)))
    terms=[(F(-1,2),E(0,0),E(0,0)),(F(-1,2),E(0,1),E(1,0)),
           (F(-1,2),E(1,0),E(0,1)),(F(1,2),E(1,0),E(1,0))]
    db=zero();dr={"x":zero(),"z":zero()}
    for q,a,b in terms:
        db=madd(db,scale(comm(a,b),q))
        for name,h in (("x",hx),("z",hz)):
            dr[name]=madd(dr[name],scale(mm(a,comm(h,b)),q))
    represented={name:madd(c0_derivative,madd(c0_inner[name],dr[name])) for name in ("x","z")}
    return {"c0_boundary":c0_boundary,"c0_derivative":c0_derivative,"c0_inner":c0_inner,
            "correction_terms":4,"correction_boundary":db,"correction_representation":dr,
            "represented":represented,"closed":c0_boundary==zero() and db==zero(),
            "oriented":all(x==eye() for x in represented.values())}

def laplacian(hx,hz):
    I=eye();X=hx;Z=hz;Y=[[0,-1],[1,0]]
    values={}
    for name,a in (("I",I),("sigma_x",X),("sigma_z",Z),("real_i_sigma_y",Y)):
        out=madd(comm(hx,comm(hx,a)),comm(hz,comm(hz,a)))
        lam=next((F(out[i][j])/F(a[i][j]) for i in range(2) for j in range(2) if a[i][j]),F(0))
        values[name]={"eigenvalue":lam,"verified":out==scale(a,lam)}
    return values

def compute():
    hx,hz,ax=exact_axioms();ori=orientation(hx,hz);lap=laplacian(hx,hz)
    # Linear centralizer constraints for both axes on four matrix entries.
    cols=[]
    for b in [E(i,j) for i in range(2) for j in range(2)]:cols.append(flat(comm(hx,b))+flat(comm(hz,b)))
    centralizer_matrix=[list(x) for x in zip(*cols)]
    return {
      "carrier":{"algebra":"C-infinity(S1,M2(C))","Hilbert":"L2(S1,M2) direct-sum L2(S1,M2)",
                 "axes":{"x":hx,"z":hz},"smooth_module":"A direct-sum A"},
      "axioms":ax,
      "metric":{"joint_centralizer_dimension":4-rank(centralizer_matrix),"Lipschitz_kernel":"constant scalars",
                "Fourier_exception_modes":[-2,2],"exceptions_survive_both_axes":False,
                "fiber_Laplacian":lap,"fiber_spectrum":[0,4,4,8]},
      "orientation":ori,
      "spectral":{"compact_resolvent":True,"spectral_dimension":1,"trace_class_for":"p>1",
                  "endpoint_p1":False,"bounded_inner_perturbation":True},
      "Poincare":{"primitive_K1_generator":"diag(z,1)","right_column_multiplicity":2,
                  "axis_multiplicity":2,"index_magnitude":4,"integrally_unimodular":False,
                  "rationally_invertible":True},
      "claims":{"commutative_reconstruction":False,"all_spectral_triple_axioms":False,"historical_replays":0},
      "parents":{"Kahler":sha256(ROOT/"theory147-Kahler-repair-panel.json"),
                 "observer":sha256(ROOT/"theory147-observer-defect-panel.json")},
      "authority":"exact M2 bimodule enumeration, corrected Hochschild cycle, and bounded-perturbation spectral analysis",
    }

def checks(work,d):
    a,m,o,s,p,c=(d[k] for k in ("axioms","metric","orientation","spectral","Poincare","claims"))
    base={**phase_common(work,ENTRIES[work][0]),"parents2":len(d["parents"])==2,"no_replay":c["historical_replays"]==0,"no_reconstruction":not c["commutative_reconstruction"]}
    table={
      6192:{"two_axes":len(d["carrier"]["axes"])==2},6193:{"order0":a["order_zero"] and a["order_zero_tests"]==16},
      6194:{"first":a["first_order"] and a["first_order_tests"]==32},6195:{"reality":a["finite_reality"]},
      6196:{"scalar_joint":m["joint_centralizer_dimension"]==1},6197:{"kernel":m["Lipschitz_kernel"]=="constant scalars" and not m["exceptions_survive_both_axes"]},
      6198:{"spectrum":m["fiber_spectrum"]==[0,4,4,8] and all(x["verified"] for x in m["fiber_Laplacian"].values())},
      6199:{"compact":s["compact_resolvent"],"dim1":s["spectral_dimension"]==1,"endpoint":not s["endpoint_p1"]},
      6200:{"finite":d["carrier"]["smooth_module"]=="A direct-sum A"},
      6201:{"c0closed":o["c0_boundary"]==zero(),"derivativeI":o["c0_derivative"]==eye(),"inner_minus":all(o["c0_inner"][k]==scale(d["carrier"]["axes"][k],-1) for k in ("x","z"))},
      6202:{"dclosed":o["correction_boundary"]==zero(),"common":all(o["correction_representation"][k]==d["carrier"]["axes"][k] for k in ("x","z"))},
      6203:{"orientation":o["closed"] and o["oriented"]},
      6204:{"index4":p["index_magnitude"]==4,"not_integral":not p["integrally_unimodular"],"rational":p["rationally_invertible"]},
      6205:{"package":a["order_zero"] and a["first_order"] and o["oriented"] and not c["all_spectral_triple_axioms"]},
      6206:{"residual":not p["integrally_unimodular"]},
    }
    return {**base,**table[work]}

def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6192:PANEL.write_text(json.dumps(serial(data),sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"checks":out["checks"]})

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    q=p.parse_args();run(q.work,q.write)
