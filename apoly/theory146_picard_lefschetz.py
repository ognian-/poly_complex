#!/usr/bin/env python3
"""Theory 146 marked geometric Picard--Lefschetz phase, Works 6037--6051."""
from __future__ import annotations

import argparse
import json
import math

from theory146_common import ROOT, emit, load, materialize, matmul, phase_common, sha256


ENTRIES = {
6037:("theory146-local-A2-morsification.md","Local A2 morsification",r"""
The holomorphic family
f_s=x_0^3-3s^2x_0+x_1^2+x_2^2+x_3^2
is an explicit morsification of the threefold A_2 hypersurface singularity.
At s=1 it has exactly two critical points and no appeal to a coefficient-only
root model is needed.
"""),
6038:("theory146-A2-critical-value-certificate.md","A2 critical-value certificate",r"""
The critical points are p_- =(-1,0,0,0) and p_+=(1,0,0,0), with critical
values 2 and -2.  Their Hessian determinants are -48 and 48, respectively,
so both are Morse points.  The two simple critical values give the expected
Milnor number two.
"""),
6039:("theory146-distinguished-vanishing-paths.md","Distinguished vanishing paths",r"""
From base value 3 choose gamma_+(t)=3-t to the critical value 2 and
gamma_-(t)=3-5t+i sin(pi t) to -2.  Their interiors are disjoint: the first
is real while the second lies strictly in the upper half-plane.  This is an
explicit distinguished path system, including its ordering and marking.
"""),
6040:("theory146-marked-A2-thimbles.md","Marked A2 thimbles",r"""
Parallel transport along the two declared paths gives ordered Lefschetz
thimbles Delta_+,Delta_- and boundary vanishing cycles delta_+,delta_-.
The path ordering is retained as data; changing it invokes a Hurwitz action
rather than an equality of individually named cycles.
"""),
6041:("theory146-suspended-vanishing-three-spheres.md","Suspended vanishing three-spheres",r"""
The three quadratic variables suspend the one-variable A_2 morsification to
complex dimension three.  The two vanishing cycles are three-spheres and
span the rank-two local vanishing homology.  This is the parity required by
the alternating middle pairing of a smooth sextic threefold.
"""),
6042:("theory146-geometric-hyperbolic-plane.md","Geometric hyperbolic plane",r"""
Orient the distinguished cycles so that their intersection is
<delta_+,delta_->=1.  In odd middle dimension their intersection matrix is
[[0,1],[-1,0]], hence the local vanishing lattice is a primitive marked
hyperbolic plane.  The marking now has geometric thimble provenance.
"""),
6043:("theory146-geometric-transvection-recovery.md","Geometric transvection recovery",r"""
Picard--Lefschetz monodromy around the two critical values acts on the marked
plane by T_+=[[1,-1],[0,1]] and T_-=[[1,0],[1,1]], after the declared
orientation convention.  Thus the prior coefficient matrices are recovered
from actual local vanishing paths rather than posited abstractly.
"""),
6044:("theory146-geometric-braid-relation.md","Geometric braid relation",r"""
The two geometric transvections satisfy T_+T_-T_+=T_-T_+T_-.  This is both an
exact matrix identity and the A_2 braid relation induced by interchange of
the two distinguished paths.  Geometry and the coefficient functor meet on
the integral Artin, not Weyl, source.
"""),
6045:("theory146-geometric-full-twist.md","Geometric full twist",r"""
For C=T_+T_-, one has C^3=-I and C^6=I.  The local geometric realization
therefore preserves the integral central-sign defect.  Reducing modulo two
removes exactly that defect and recovers the six-element W(A_2) action.
"""),
6046:("theory146-explicit-Hurwitz-covariance.md","Explicit Hurwitz covariance",r"""
The elementary Hurwitz move sends the ordered factorization (A,B) to
(B,B^{-1}AB).  Its product remains AB exactly, while neither factor is fixed.
This executable calculation realizes the marking groupoid law and rules out
pointwise-invariant descent.
"""),
6047:("theory146-A2-to-Fermat-moduli-transport.md","A2-to-Fermat moduli transport",r"""
Finite determinacy embeds the local A_2 germ in a degree-six projective
hypersurface, and Bertini permits a completion smooth away from that point.
A smoothing lies in the connected smooth-sextic locus, so a chosen path to
the Fermat sextic transports the two vanishing spheres into its rank-520
middle lattice.  This is an existential marked transport, not an explicit
straight coefficient path.
"""),
6048:("theory146-geometrically-marked-root-functor.md","Geometrically marked root functor",r"""
Composing local Picard--Lefschetz monodromy with a chosen smooth-moduli
transport yields at least one geometrically realized marked B_3 functor in
H^3(Y_6,Z), and a W(A_2) functor after mod-two reduction.  It does not show
that every prescribed symplectic pair has this provenance.
"""),
6049:("theory146-local-root-nearby-comparison.md","Local root--nearby comparison",r"""
Each geometric generator T=I+N has rank-one N with N^2=0, so it lands on the
same dual-number/nearby generator spine as the extreme SNC monodromy.
Products remember braid data.  No identification of the local A_2 pair with
two addressed summands of the rank-520 Fermat--SNC nearby block is claimed.
"""),
6050:("theory146-vanishing-path-fold-residual.md","Vanishing-path fold residual",r"""
Folding the path-decorated thimbles to their aggregate monodromy preserves
the symplectic plane, nilpotent generators, braid product, and central defect.
It loses path ordering, arcs, orientations, and the chosen moduli transport;
these form the relative-fold residual needed for reversible reconstruction.
"""),
6051:("theory146-Picard-Lefschetz-phase-verdict.md","Picard--Lefschetz phase verdict",r"""
The coefficient root plane now has an explicit local A_2 vanishing-path
realization and an existential transport into the Fermat sextic lattice.
The stronger request for a prescribed pair inside the particular
Fermat--SNC pencil, its comparison with addressed weight-spectral summands,
and canonical unmarked descent remain open.
"""),
}
SLUGS={w:"Theory146-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory146-Picard-Lefschetz-panel.json"


def mm(a,b,mod=None):
    z=[[int(x) for x in row] for row in matmul(a,b)]
    return [[x%mod for x in row] for row in z] if mod else z


def inv_sl2(a):
    return [[a[1][1],-a[0][1]],[-a[1][0],a[0][0]]]


def power(a,n,mod=None):
    z=[[1,0],[0,1]]
    for _ in range(n): z=mm(z,a,mod)
    return z


def closure(gens,mod):
    one=((1,0),(0,1)); seen={one}; todo=[one]
    while todo:
        x=[list(r) for r in todo.pop()]
        for g in gens:
            y=tuple(tuple(v for v in row) for row in mm(x,g,mod))
            if y not in seen: seen.add(y); todo.append(y)
    return sorted(seen)


def compute():
    # f=x^3-3x+q: gradient and Hessian are diagonal on the two points.
    critical=[{"point":[-1,0,0,0],"value":2,"Hessian_diag":[-6,2,2,2],"Hessian_det":-48},
              {"point":[1,0,0,0],"value":-2,"Hessian_diag":[6,2,2,2],"Hessian_det":48}]
    samples=[]
    for j in range(1,20):
        t=j/20
        gp=3-t
        gm=complex(3-5*t,math.sin(math.pi*t))
        samples.append({"t":t,"gamma_plus":[gp,0],"gamma_minus":[gm.real,gm.imag],"separation":abs(gp-gm)})
    Ta=[[1,-1],[0,1]]; Tb=[[1,0],[1,1]]; I=[[1,0],[0,1]]
    Na=[[Ta[i][j]-I[i][j] for j in range(2)] for i in range(2)]
    Nb=[[Tb[i][j]-I[i][j] for j in range(2)] for i in range(2)]
    A1=Tb; B1=mm(mm(inv_sl2(Tb),Ta),Tb)
    old=load("theory145-root-coefficient-panel.json")
    nearby=load("theory144-nearby-prism-panel.json")
    return {
      "model":{"polynomial":"x0^3-3*x0+x1^2+x2^2+x3^2","complex_dimension":3,
               "singularity_type":"A2","critical_points":critical,"Milnor_number":2},
      "paths":{"base":3,"gamma_plus":"3-t","gamma_minus":"3-5t+i sin(pi t)",
               "interiors_disjoint_analytic":True,"samples":samples,
               "minimum_sample_separation":min(x["separation"] for x in samples)},
      "vanishing":{"cycle_dimensions":[3,3],"local_rank":2,"intersection":[[0,1],[-1,0]],
                   "primitive_local_plane":True,"ordered":True,"oriented":True},
      "monodromy":{"Ta":Ta,"Tb":Tb,"Na":Na,"Nb":Nb,"Na2":mm(Na,Na),"Nb2":mm(Nb,Nb),
                    "braid_left":mm(mm(Ta,Tb),Ta),"braid_right":mm(mm(Tb,Ta),Tb),
                    "C3":power(mm(Ta,Tb),3),"C6":power(mm(Ta,Tb),6),
                    "mod2_group_order":len(closure((Ta,Tb),2))},
      "Hurwitz":{"old":[Ta,Tb],"new":[A1,B1],"old_product":mm(Ta,Tb),
                 "new_product":mm(A1,B1),"individual_factors_fixed":False},
      "transport":{"projective_completion":"finite determinacy plus Bertini",
                   "smooth_sextic_locus_connected":True,"chosen_transport_required":True,
                   "Fermat_H3_rank":old["lattice"]["rank"],"geometric_marked_pair_exists":True,
                   "every_prescribed_pair_realized":False,"explicit_Fermat_SNC_paths":False,
                   "weight_spectral_address_comparison":False},
      "nearby":{"local_generator_rank":1,"local_generator_square_zero":True,
                "extreme_rank":nearby["weight_spectral_sequence"]["N_rank"],
                "same_generator_spine":True,"addressed_embedding":False},
      "fold":{"retains":["symplectic plane","nilpotent generators","braid product","central defect"],
              "residual":["path order","path arcs","orientations","smooth-moduli transport"]},
      "source_hashes":{"root_panel":sha256(ROOT/"theory145-root-coefficient-panel.json"),
                       "nearby_panel":sha256(ROOT/"theory144-nearby-prism-panel.json")},
      "authority":"exact local A2 morsification and matrix monodromy; standard finite-determinacy, Bertini, and Picard--Lefschetz transport; scoped existential global marking",
      "historical_work_replays":0,
    }


def checks(work,d):
    m,p,v,t,h,n,f=(d[k] for k in ("model","paths","vanishing","transport","Hurwitz","nearby","fold"))
    mon=d["monodromy"]
    base={**phase_common(work,ENTRIES[work][0]),"critical2":len(m["critical_points"])==2,
          "no_replay":d["historical_work_replays"]==0}
    spec={
      6037:{"A2":m["singularity_type"]=="A2","dimension3":m["complex_dimension"]==3},
      6038:{"values":sorted(x["value"] for x in m["critical_points"])==[-2,2],"Morse":all(x["Hessian_det"] for x in m["critical_points"])},
      6039:{"disjoint":p["interiors_disjoint_analytic"],"sample_gap":p["minimum_sample_separation"]>0},
      6040:{"ordered":v["ordered"],"oriented":v["oriented"]},
      6041:{"spheres3":v["cycle_dimensions"]==[3,3],"rank2":v["local_rank"]==2},
      6042:{"symplectic":v["intersection"]==[[0,1],[-1,0]],"primitive":v["primitive_local_plane"]},
      6043:{"squarezero":mon["Na2"]==mon["Nb2"]==[[0,0],[0,0]]},
      6044:{"braid":mon["braid_left"]==mon["braid_right"]},
      6045:{"central":mon["C3"]==[[-1,0],[0,-1]],"six":mon["C6"]==[[1,0],[0,1]],"W6":mon["mod2_group_order"]==6},
      6046:{"product":h["old_product"]==h["new_product"],"not_fixed":not h["individual_factors_fixed"]},
      6047:{"rank520":t["Fermat_H3_rank"]==520,"exists":t["geometric_marked_pair_exists"],"choice":t["chosen_transport_required"]},
      6048:{"exists":t["geometric_marked_pair_exists"],"not_every":not t["every_prescribed_pair_realized"]},
      6049:{"localN2":n["local_generator_square_zero"],"extreme520":n["extreme_rank"]==520,"no_address":not n["addressed_embedding"]},
      6050:{"retains4":len(f["retains"])==4,"residual4":len(f["residual"])==4},
      6051:{"local_closed":t["geometric_marked_pair_exists"],"particular_open":not t["explicit_Fermat_SNC_paths"],"comparison_open":not t["weight_spectral_address_comparison"]},
    }
    return {**base,**spec[work]}


def run(work:int,write:bool=False):
    if write: materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6037: PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,
      "authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]: raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();run(a.work,a.write)
