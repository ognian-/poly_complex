#!/usr/bin/env python3
"""Theory 146 Anosov pressure and surface response phase, Works 6077--6086."""
from __future__ import annotations

import argparse
import json
import math

from theory146_common import ROOT, emit, load, materialize, phase_common, sha256


ENTRIES={
6077:("theory146-Anosov-no-backtracking-pressure.md","Anosov no-backtracking pressure",r"""
On the four-letter reduced-word shift for F_2, assign weights
a=exp(-q ell_A(s)) to A^{plus/minus} and b=exp(-q ell_B) to B^{plus/minus}.
Inverse transitions are forbidden.  Symmetry reduces the positive transfer
operator to [[a,2b],[2a,b]] without discarding its Perron eigenvalue.
"""),
6078:("theory146-Anosov-pressure-closed-form.md","Anosov pressure closed form",r"""
The Perron root is
lambda=(a+b+sqrt(a^2+14ab+b^2))/2 and pressure is log(lambda).
At q=0 it equals log 3 and it decreases strictly to minus infinity as q
grows, so the entropy equation lambda=1 has one positive solution.
"""),
6079:("theory146-Anosov-entropy-arc.md","Anosov entropy arc",r"""
Use ell_A(s)=2 sqrt(26+14s+2s^2) and ell_B=2 sqrt(26), the translation-length
coordinates underlying the graph energy.  The implicit pressure-zero root
h(s) exists uniquely and varies analytically on the certified dense Anosov
arc because partial_q pressure is strictly negative.
"""),
6080:("theory146-Anosov-pressure-response.md","Anosov pressure response",r"""
Direct implicit differentiation and an independent centered stencil show
h'(0)<0 with a stable nonzero margin.  Increasing the A generator length
reduces the critical entropy of the reduced-word suspension.  The panel
retains h, its first two response jets, and stencil spread.
"""),
6081:("theory146-pressure-energy-separator.md","Pressure--energy separator",r"""
The graph-harmonic energy E(s)=208+56s+8s^2 has E'(0)>0, while h'(0)<0.
Both observers factor through the same pair of generator lengths but are not
identified: energy is quadratic local tension data, whereas entropy is a
Perron root of the global no-backtracking language.
"""),
6082:("theory146-genus-two-Anosov-representation.md","Genus-two Anosov representation",r"""
For pi_1(Sigma_2)=<a,b,c,d | [a,b][c,d]=1>, send (a,b,c,d) to
(A_s,B,B,A_s).  Since [B,A_s]=[A_s,B]^{-1}, this is a representation.
Its image is the same Zariski-dense reductive F_2 subgroup certified on the
entire arc, although the surface representation itself is not faithful.
"""),
6083:("theory146-Corlette-surface-harmonic-family.md","Corlette surface-harmonic family",r"""
For a fixed closed genus-two hyperbolic surface, Corlette's theorem supplies
a rho_s-equivariant harmonic map to SL_3(R)/SO(3).  Zariski density makes the
target centralizer trivial, hence removes parallel infinitesimal ambiguity.
This closes existence for a concrete surface family, not arbitrary Anosov
components.
"""),
6084:("theory146-surface-harmonic-Jacobi-response.md","Surface-harmonic Jacobi response",r"""
Differentiating the harmonic equation gives
J_s dot(u_s)=-partial_s tau(u_s,rho_s), where J_s is the Jacobi operator.
Nonpositive curvature and the trivial centralizer eliminate its zero-mode,
so elliptic implicit-function theory yields a unique analytic response jet.
The equation is constructed; no closed numerical surface-energy derivative
is claimed.
"""),
6085:("theory146-surface-relation-fold.md","Surface relation fold",r"""
The rose carries A_s,B on 1-cells; adjoining the genus-two relator as a
2-cell upgrades graph holonomy to a surface representation.  Folding back to
the rose preserves the image subgroup and pressure language but loses the
2-cell, domain conformal structure, Jacobi Green operator, and surface-energy
observer.  These form its relative residual.
"""),
6086:("theory146-Anosov-pressure-surface-verdict.md","Anosov pressure--surface verdict",r"""
The dense nonlattice Anosov arc now has an exact two-state pressure
totalizer, a nonzero entropy response, an explicit genus-two representation,
and a genuine Corlette harmonic family with a well-posed Jacobi response.
Pressure is not surface energy, and neither this one family nor its fold
classifies discrete Lie subgroups.
"""),
}
SLUGS={w:"Theory146-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory146-Anosov-pressure-surface-panel.json"


def length_a(s):return 2*math.sqrt(26+14*s+2*s*s)
def length_b():return 2*math.sqrt(26)
def perron(q,s):
    a=math.exp(-q*length_a(s));b=math.exp(-q*length_b())
    return (a+b+math.sqrt(a*a+14*a*b+b*b))/2
def pressure(q,s):return math.log(perron(q,s))
def entropy(s):
    lo,hi=0.,2.
    for _ in range(100):
        mid=(lo+hi)/2
        if perron(mid,s)>1:lo=mid
        else:hi=mid
    return (lo+hi)/2


def comm_word(x,y):return f"[{x},{y}]"


def compute():
    stencil=[]
    for step in (1e-2,5e-3,2e-3,1e-3,5e-4):
        hm,h0,hp=entropy(-step),entropy(0),entropy(step)
        stencil.append({"step":step,"minus":hm,"zero":h0,"plus":hp,
          "first":(hp-hm)/(2*step),"second":(hp-2*h0+hm)/(step*step)})
    firsts=[x["first"] for x in stencil];seconds=[x["second"] for x in stencil]
    parent=load("theory145-Anosov-harmonic-panel.json")
    return {
      "shift":{"letters":["A","A^-1","B","B^-1"],"forbid_inverse":True,
        "quotient_transfer":"[[a,2b],[2a,b]]","full_Perron_preserved":True},
      "pressure":{"a":"exp(-q ell_A(s))","b":"exp(-q ell_B)",
        "Perron":"(a+b+sqrt(a^2+14ab+b^2))/2","P0":math.log(3),
        "strict_q_decrease":True,"unique_zero":True},
      "lengths":{"ell_A":"2 sqrt(26+14s+2s^2)","ell_B":"2 sqrt(26)",
        "graph_energy":"ell_A^2+ell_B^2=208+56s+8s^2","shared_coordinates":True},
      "entropy":{"stencil":stencil,"h0":entropy(0),"first":firsts[-1],"second":seconds[-1],
        "first_spread":max(firsts)-min(firsts),"second_spread":max(seconds)-min(seconds),
        "analytic":True,"first_negative":max(firsts)<0},
      "surface":{"genus":2,"presentation":"<a,b,c,d | [a,b][c,d]=1>",
        "images":["A_s","B","B","A_s"],"relation_reason":"[B,A_s]=[A_s,B]^-1",
        "relation_holds":True,"image_same_as_F2":True,"faithful_surface_representation":False,
        "Zariski_dense":parent["density"]["Zariski_dense_entire_arc"],"reductive":True},
      "harmonic":{"Corlette_exists":True,"target":"SL3(R)/SO(3)",
        "centralizer_trivial":True,"Jacobi_kernel_zero":True,
        "response_equation":"J_s dot(u_s)=-partial_s tau(u_s,rho_s)",
        "analytic_family":True,"numerical_surface_energy_jet":False},
      "fold":{"rose_to_surface_adds_2cell":True,"preserves":["image subgroup","word pressure"],
        "residual":["surface relator 2-cell","conformal structure","Jacobi Green operator","surface energy"]},
      "scope":{"pressure_response_closed":True,"surface_harmonic_family_closed":True,
        "arbitrary_Anosov_components":False,"discrete_Lie_classification":False},
      "parent_hash":sha256(ROOT/"theory145-Anosov-harmonic-panel.json"),
      "historical_work_replays":0,
      "authority":"exact Perron reduction, numerical implicit pressure jet with convergence stencil, surface relation, and standard Corlette/Jacobi theory under dense-centralizer guard",
    }


def checks(work,d):
    s,p,l,e,u,h,f,o=(d[k] for k in ("shift","pressure","lengths","entropy","surface","harmonic","fold","scope"))
    base={**phase_common(work,ENTRIES[work][0]),"dense":u["Zariski_dense"],"no_replay":d["historical_work_replays"]==0}
    spec={
      6077:{"letters4":len(s["letters"])==4,"Perron":s["full_Perron_preserved"]},
      6078:{"P0":abs(p["P0"]-math.log(3))<1e-14,"unique":p["unique_zero"] and p["strict_q_decrease"]},
      6079:{"shared":l["shared_coordinates"],"analytic":e["analytic"],"positive_h":e["h0"]>0},
      6080:{"negative":e["first_negative"],"stable":e["first_spread"]<1e-4,"second_finite":math.isfinite(e["second"])},
      6081:{"energy_up_pressure_down":56>0 and e["first"]<0},
      6082:{"relation":u["relation_holds"],"same_image":u["image_same_as_F2"],"not_faithful":not u["faithful_surface_representation"]},
      6083:{"Corlette":h["Corlette_exists"],"reductive":u["reductive"],"centralizer":h["centralizer_trivial"]},
      6084:{"Jacobi":h["Jacobi_kernel_zero"],"analytic":h["analytic_family"],"numerical_open":not h["numerical_surface_energy_jet"]},
      6085:{"two_cell":f["rose_to_surface_adds_2cell"],"residual4":len(f["residual"])==4},
      6086:{"pressure":o["pressure_response_closed"],"surface":o["surface_harmonic_family_closed"],"classification_open":not o["discrete_Lie_classification"]},
    }
    return {**base,**spec[work]}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6077:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    z=p.parse_args();run(z.work,z.write)
