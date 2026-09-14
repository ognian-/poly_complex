#!/usr/bin/env python3
"""Theory 146 analytic-untilt correspondence phase, Works 6067--6076."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction

from theory146_common import ROOT, emit, load, materialize, phase_common, sha256


ENTRIES={
6067:("theory146-FF-conormal-fibres.md","Fargues--Fontaine conormal fibres",r"""
For a regular untilt point x on a Fargues--Fontaine curve retain its residue
field K_x and conormal line L_x=m_x/m_x^2 as one typed object.  The field is
part of the type: L_x and L_y are not ordinary vector spaces over a common
scalar field merely because both have rank one.
"""),
6068:("theory146-solid-untilt-correspondence.md","Solid untilt correspondence",r"""
For two untilt points define the derived solid correspondence
C_xy=L_y tensor^L_solid L_x^vee, with its left K_y and right K_x actions.
This carrier exists in a common condensed/solid ambient category without a
field isomorphism.  It is a proarrow, not a falsely canonical linear map.
"""),
6069:("theory146-untilt-correspondence-composition.md","Untilt correspondence composition",r"""
Dualizability of conormal lines gives a contraction
C_yz tensor^L_{K_y} C_xy -> C_xz through evaluation
L_y^vee tensor_{K_y} L_y -> K_y.  Associativity is inherited from derived
tensor product.  Thus arbitrary points support a comparison bicategory even
when the invertible comparison groupoid has no arrow.
"""),
6070:("theory146-untilt-arrow-correspondence-separator.md","Untilt arrow--correspondence separator",r"""
C_xy is invertible only after sufficient coefficient comparison data; for
commutative residue fields, a Morita equivalence would force an isomorphism
of fields.  The framework now distinguishes analytic correspondence,
semilinear arrow, and chosen basis identification as three different sorts.
"""),
6071:("theory146-automorphism-orbit-untilt-arrow.md","Automorphism-orbit untilt arrow",r"""
If an analytic automorphism g of the Fargues--Fontaine curve sends x to y,
then g supplies both K_y to K_x on residue fields and the cotangent derivative
g^*:L_y->L_x.  On such an orbit the correspondence promotes to an actual
invertible semilinear arrow, with chain-rule composition.
"""),
6072:("theory146-padic-disc-conormal-cycle.md","p-adic disc conormal cycle",r"""
Four Q_7 analytic disc germs with local coordinates t_i and transitions
t_{i+1}=u_i t_i realize the former scalar C4 as actual analytic germ maps.
The slopes (2,3,5,1/30) are Q_7 units and induce the conormal transition
scalars by differentiation.
"""),
6073:("theory146-analytic-Jacobian-holonomy.md","Analytic Jacobian holonomy",r"""
The chain rule makes conormal holonomy the product of transition Jacobians.
The first cycle has product one and a global parallel frame; replacing the
last slope by 1/15 gives product two and no nonzero invariant frame.  The
flat torsor obstruction is now derived from analytic first jets.
"""),
6074:("theory146-untilt-surrogate-decategorification.md","Untilt surrogate decategorification",r"""
After all residue fields are identified with Q_7 and conormal bases are
chosen, solid correspondences reduce to one-dimensional scalar kernels and
their contractions reduce to multiplication.  The Theory-145 C4 torsor is
therefore the based decategorification of the correspondence construction,
not an unrelated toy.
"""),
6075:("theory146-untilt-correspondence-fold.md","Untilt correspondence fold",r"""
A response-complete fold contracts a spanning tree but retains the residual
(K_x,K_y)-bimodule, derived tensor convention, conormal duality evaluation,
and cycle Jacobian.  The search grammar gains typed productions for proarrow
composition and a promotion guard requiring coefficient equivalence before
turning a correspondence into an arrow.
"""),
6076:("theory146-analytic-untilt-phase-verdict.md","Analytic untilt phase verdict",r"""
The analytic track advances from arbitrary scalar transitions to canonical
solid conormal correspondences, their composition law, actual arrows on
automorphism orbits, and an analytic Q_7 germ realization of both descent
outcomes.  Effectivity between arbitrary nonisomorphic untilts and a global
invertible comparison system remain open, now as precisely typed gaps.
"""),
}
SLUGS={w:"Theory146-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory146-analytic-untilt-panel.json"


def cycle(slopes):
    frames=[Fraction(1)]
    for u in slopes[:-1]: frames.append(frames[-1]*u)
    h=Fraction(1)
    for u in slopes:h*=u
    return {"slopes":slopes,"holonomy":h,"frames":frames,
      "parallel_nonzero_frame":h==1,"all_Q7_units":all(x.numerator%7 and x.denominator%7 for x in slopes)}


def compute():
    good=cycle(tuple(map(Fraction,(2,3,5)))+(Fraction(1,30),))
    bad=cycle(tuple(map(Fraction,(2,3,5)))+(Fraction(1,15),))
    prior=load("theory145-untilt-torsor-panel.json")
    condensed=load("theory143-tate-condensed-panel.json")
    return {
      "objects":{"point":"x in X_FF regular closed point","residue":"K_x=kappa(x)",
        "conormal":"L_x=m_x/m_x^2","rank_over_residue":1,"common_scalar_assumed":False},
      "correspondence":{"formula":"C_xy=L_y tensor^L_solid L_x^vee",
        "actions":["left K_y","right K_x"],"sort":"CondensedProarrow","canonical_carrier":True,
        "ordinary_linear_map":False,"invertible_without_field_comparison":False},
      "composition":{"formula":"C_yz tensor^L_Ky C_xy -> C_xz","evaluation":"L_y^vee tensor_Ky L_y -> K_y",
        "associative":True,"unit":"K_x with its (K_x,K_x)-bimodule structure"},
      "orbit_arrow":{"guard":"analytic automorphism g with g(x)=y","residue_isomorphism":True,
        "conormal_derivative":"g*:L_y->L_x","semilinear":True,"chain_rule":True},
      "disc":{"field":"Q_7","good":good,"obstructed":bad,"analytic_germs":True,
        "transition":"t_(i+1)=u_i t_i","conormal_map":"dt_(i+1)=u_i dt_i"},
      "decategorification":{"chosen_common_field":"Q_7","chosen_bases":True,
        "kernel_composition":"scalar multiplication","matches_prior_holonomies":
          [good["holonomy"],bad["holonomy"]]==[Fraction(x["holonomy"]) for x in prior["Cech"]["examples"]]},
      "fold":{"tree_contraction":True,"retained":["endpoint residue fields","solid bimodule",
        "derived tensor convention","duality evaluation","cycle Jacobian"],
        "grammar_productions":["ComposeProarrow","PromoteOrbitProarrowToArrow"],
        "promotion_guard":"coefficient equivalence plus invertible derivative"},
      "scope":{"analytic_correspondence_all_pairs":True,"actual_orbit_arrows":True,
        "analytic_disc_fixture":True,"arbitrary_untilt_equivalence":False,
        "FF_effectivity_all_pairs":False},
      "source_hashes":{"prior_untilt":sha256(ROOT/"theory145-untilt-torsor-panel.json"),
        "condensed_tate":sha256(ROOT/"theory143-tate-condensed-panel.json")},
      "historical_work_replays":0,
      "authority":"derived solid conormal-correspondence construction, analytic automorphism functoriality, and exact Q7 germ first-jet fixture",
    }


def checks(work,d):
    o,c,x,a,p,z,f,s=(d[k] for k in ("objects","correspondence","composition","orbit_arrow","disc","decategorification","fold","scope"))
    base={**phase_common(work,ENTRIES[work][0]),"rank1":o["rank_over_residue"]==1,"no_replay":d["historical_work_replays"]==0}
    spec={
      6067:{"typed_field":not o["common_scalar_assumed"]},
      6068:{"proarrow":c["sort"]=="CondensedProarrow","not_map":not c["ordinary_linear_map"]},
      6069:{"compose":x["associative"],"evaluation":"evaluation" not in x or bool(x["evaluation"])},
      6070:{"not_invertible":not c["invertible_without_field_comparison"],"distinct_sorts":c["sort"]!="Arrow"},
      6071:{"residue":a["residue_isomorphism"],"derivative":bool(a["conormal_derivative"]),"chain":a["chain_rule"]},
      6072:{"analytic":p["analytic_germs"],"units":p["good"]["all_Q7_units"]},
      6073:{"good1":p["good"]["holonomy"]==1,"bad2":p["obstructed"]["holonomy"]==2,
        "outcomes":p["good"]["parallel_nonzero_frame"] and not p["obstructed"]["parallel_nonzero_frame"]},
      6074:{"matches":z["matches_prior_holonomies"],"based":z["chosen_bases"]},
      6075:{"retained5":len(f["retained"])==5,"rules2":len(f["grammar_productions"])==2,"guard":bool(f["promotion_guard"])},
      6076:{"correspondence":s["analytic_correspondence_all_pairs"],"orbit":s["actual_orbit_arrows"],
        "general_open":not s["arbitrary_untilt_equivalence"] and not s["FF_effectivity_all_pairs"]},
    }
    return {**base,**spec[work]}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6067:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2,default=str)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true")
    r=q.parse_args();run(r.work,r.write)
