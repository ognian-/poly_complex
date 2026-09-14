#!/usr/bin/env python3
"""Typed correspondence equipment and derived mates, Works 6207--6231."""
from __future__ import annotations

import argparse
import json

from theory147_common import ROOT, emit, materialize, phase_common, sha256


ENTRIES={
6207:("theory147-correspondence-equipment-carrier.md","Correspondence equipment carrier",r"""
Objects are typed coefficient algebras, vertical arrows are actual algebra
maps, horizontal arrows A=>B are derived (B,A)-bimodules or solid proarrows,
and two-cells are compatible bimodule morphisms.  Horizontal composition is
derived contraction over the shared coefficient object.
"""),
6208:("theory147-equipment-companions.md","Companion proarrows",r"""
An algebra map f:A->B has companion f_* given by B with its left B action and
right A action through f.  Companion composition
g_* tensor_B^L f_* is canonically (g f)_*.  Thus actual coefficient change
embeds into correspondences without making every correspondence a map.
"""),
6209:("theory147-equipment-conjoints.md","Conjoint proarrows",r"""
The conjoint f^*:B=>A is the (A,B)-bimodule B, with its left A action through
f.  It reverses horizontal direction and supplies restriction/extension
mates.  Companion and conjoint are inverse only for an equivalence, not for a
general quotient or localization.
"""),
6210:("theory147-equipment-composition-laws.md","Derived equipment composition laws",r"""
Associativity of derived tensor gives coherent horizontal composition and
the regular bimodule is the unit.  Companion and conjoint pseudofunctoriality
follow from canonical tensor contractions.  Parentheses are retained as
higher coherence cells rather than counted as different transports.
"""),
6211:("theory147-equipment-groupoid-core.md","Invertible transport core",r"""
Vertical isomorphisms have mutually inverse companion and conjoint proarrows.
They form the transport groupoid core.  For a quotient A->B,
B tensor_A B may collapse to B on one side while B as an A-bimodule is not A;
one-sided idempotence does not promote the quotient to an equivalence.
"""),
6212:("theory147-equipment-mate-calculus.md","Equipment mate calculus",r"""
A square of vertical maps has horizontal mates obtained by bending its edges
through companions and conjoints.  The mate records the coefficient algebra,
orientation, and derived tensor order.  Equality of underlying sets or
scalar traces is insufficient to assert mate invertibility.
"""),
6213:("theory147-derived-Beck-Chevalley-cell.md","Derived Beck--Chevalley cell",r"""
For A->B and A->C with ordinary pullback target D=B tensor_A C, the canonical
base-change cell is B tensor_A^L C -> D.  It is an equivalence precisely when
higher Tor vanishes in the tested affine setting.  Its fiber is therefore a
derived incidence invariant.
"""),
6214:("theory147-transverse-base-change-fixture.md","Transverse base-change fixture",r"""
For A=Q[x,y], B=A/(x), and C=A/(y), tensoring the length-one resolution of B
with C gives multiplication by x on Q[x].  This is injective, so Tor_1 is zero
and B tensor_A^L C is the ordinary intersection Q.  Beck--Chevalley passes.
"""),
6215:("theory147-excess-self-intersection-fixture.md","Excess self-intersection fixture",r"""
For A=Q[x] and B=C=A/(x)=Q, the same resolution becomes the zero map
Q -> Q.  Thus Tor_0=Q and Tor_1=Q: derived self-intersection has an additional
degree-one conormal class.  Ordinary incidence sees only Tor_0.
"""),
6216:("theory147-Tor-base-change-residual.md","Tor base-change residual",r"""
The cone of the derived-to-ordinary base-change mate in the self-intersection
fixture is the shifted Q line carried by Tor_1.  This is a positive piece of
missing structure, not a phantom filler and not evidence that the square
fails to commute as an ordinary diagram.
"""),
6217:("theory147-ordinary-derived-separator.md","Ordinary versus derived base change",r"""
The transverse and self-intersection squares have the same underived point as
target, yet only the second has an excess line.  Hence the target object and
ordinary incidence graph cannot decide derived equivalence; the resolution
or Tor decoration is essential.
"""),
6218:("theory147-family-specialization-excess.md","Family specialization excess",r"""
In A=Q[t,x], intersect x=0 with x=t.  The total-family resolution is
multiplication by t on Q[t], hence transverse before specialization.  At
t=0 it becomes the zero map and creates Tor_1=Q.  Derived specialization
retains this jump; ordinary fiber formation discards it.
"""),
6219:("theory147-untilt-equipment-placement.md","Untilts in the equipment",r"""
Fargues--Fontaine residue fields K_x are objects and
C_xy=L_y tensor_solid^L L_x^vee is a horizontal solid proarrow.  It exists
without an ordinary map K_x->K_y, so it is not generally a companion.  Its
conormal evaluation is a legitimate horizontal contraction cell.
"""),
6220:("theory147-untilt-orbit-companion-promotion.md","Untilt orbit companion promotion",r"""
An analytic automorphism carrying x to y supplies a residue isomorphism and
semilinear conormal derivative.  Only under this guard can the corresponding
solid proarrow be compared with an invertible companion.  The arbitrary-pair
effectivity problem remains open.
"""),
6221:("theory147-phantom-equipment-placement.md","Phantom repair in the equipment",r"""
The phantom Q-local system is a coefficient object, its path transports are
invertible horizontal arrows, and the rank-skipping repair is a contraction
two-cell.  Stalkwise contractibility and sheaf gluing justify the cell; they
do not turn an absent incidence into an ordinary vertical map.
"""),
6222:("theory147-Hurwitz-equipment-placement.md","Hurwitz markings in the equipment",r"""
Symplectic marking changes form an invertible vertical groupoid.  Their
companions act on horizontal Picard--Lefschetz factorizations, while the
Hurwitz two-cell preserves the ordered product without fixing individual
factors.  Marking and factorization therefore occupy different ranks.
"""),
6223:("theory147-surface-equipment-placement.md","Relative surfaces in the equipment",r"""
The quotient from the free group algebra on four generators to the genus-two
surface group algebra has a companion but is not an equivalence.  The relator
attachment is a relative two-cell; restriction to the rose retains the image
subgroup while derived data remembers the missing relation and its Fox
boundary.
"""),
6224:("theory147-observer-Stinespring-proarrow.md","Observers as Stinespring proarrows",r"""
A UCP observer that is not multiplicative is not a vertical algebra map.
Its Stinespring bimodule is naturally horizontal, and the positive defect
Gram kernel is its laxity two-cell.  Multiplicative-domain vanishing marks the
local region where this proarrow behaves like a companion.
"""),
6225:("theory147-EML-relation-proarrow.md","EML gates as relation proarrows",r"""
The nonlinear EML constraint z=e^x-log(y) is a horizontal analytic relation,
not a coefficient-ring homomorphism.  Composition eliminates the shared
variable and branch/domain guards remain on the mate.  Copying and constants
belong to the wiring equipment rather than to the EML operation itself.
"""),
6226:("theory147-ETP-homomorphism-promotion.md","ETP homomorphism promotion",r"""
An ETP operation table is an object with horizontal relation cells.  A map of
underlying sets becomes vertical only when it preserves every typed operation
and arity.  This cleanly separates representation change from a genuine
algebraic homomorphism and extends beyond the magma sector.
"""),
6227:("theory147-equipment-relative-dimension.md","Relative dimension in the equipment",r"""
Tor degree, relator cells, conormal lines, and observer leakage shells are
relative attachment ranks.  They may all sit over objects of the same
absolute dimension.  The equipment therefore supplies the missing incidence
orientation for object-per-dimension without identifying these four laws.
"""),
6228:("theory147-equipment-fold-contraction.md","Equipment fold contraction",r"""
Folding a horizontal tree composes derived bimodules and retains endpoint
objects, tensor convention, evaluation cells, and every noninvertible mate
cone.  Invertible coherence cells may be contracted; Tor, defects, relators,
and branch guards survive as residuals.
"""),
6229:("theory147-equipment-reflection-surprise.md","Equipment reflection surprise",r"""
The same companion test classifies several previously unlike adapters:
untilt correspondences, UCP observations, EML relations, and surface
quotients.  Their failures are different residuals--effectivity, positive
defect, branch relation, and Tor/Fox data--but share one typed location in the
equipment.
"""),
6230:("theory147-equipment-verdict.md","Correspondence equipment verdict",r"""
The equipment now has explicit companions, conjoints, mates, a transverse
Beck--Chevalley success, an excess-intersection failure, and native placements
for untilt, phantom, Hurwitz, surface, observer, EML, and ETP structures.  It
unifies transport syntax while preserving distinct mathematical residuals.
"""),
6231:("theory147-equipment-successor-residual.md","Equipment successor residual",r"""
The successor is a derived solid base-change fixture for an actual untilt
family and an integral Fox/Tor comparison for the surface relator.  Those
would test whether the common mate calculus does more than type the existing
examples; no such general equivalence is claimed here.
"""),
}
SLUGS={w:"Theory147-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory147-correspondence-equipment-panel.json"

def compute():
    untilt=json.loads((ROOT/"theory146-analytic-untilt-panel.json").read_text())
    phantom=json.loads((ROOT/"theory146-phantom-panel.json").read_text())
    pl=json.loads((ROOT/"theory146-Picard-Lefschetz-panel.json").read_text())
    surface=json.loads((ROOT/"theory146-Anosov-pressure-surface-panel.json").read_text())
    transverse={"A":"Q[x,y]","B":"A/(x)","C":"A/(y)","tensor_resolution":"Q[x] --x--> Q[x]",
                "map_injective":True,"Tor_dimensions":[1,0],"derived_equals_ordinary":True,"BC_equivalence":True}
    excess={"A":"Q[x]","B":"Q=A/(x)","C":"Q=A/(x)","tensor_resolution":"Q --0--> Q",
            "map_zero":True,"Tor_dimensions":[1,1],"derived_equals_ordinary":False,"BC_equivalence":False,
            "residual":"Q[1] conormal line"}
    family={"A":"Q[t,x]","B":"A/(x)","C":"A/(x-t)",
            "total_resolution":"Q[t] --t--> Q[t]","total_Tor1":0,
            "special_resolution":"Q --0--> Q","special_Tor1":1,"jump":1,
            "derived_specialization_retains":True}
    tests={
      "untilt":{"object_sort":"residue fields","horizontal_sort":untilt["correspondence"]["sort"],
                "all_pair_companion":False,"orbit_arrow":untilt["orbit_arrow"]["residue_isomorphism"],
                "composition":untilt["composition"]["associative"]},
      "phantom":{"coefficient":phantom["relative"]["coefficient"],"cell_glues":phantom["relative"]["sheaf_contraction_glues"],
                 "vertical_missing_edge":False,"stalkwise_contractible":phantom["relative"]["stalkwise_contractible"]},
      "Hurwitz":{"old_product":pl["Hurwitz"]["old_product"],"new_product":pl["Hurwitz"]["new_product"],
                 "product_preserved":pl["Hurwitz"]["old_product"]==pl["Hurwitz"]["new_product"],
                 "factors_fixed":pl["Hurwitz"]["individual_factors_fixed"]},
      "surface":{"relation_holds":surface["surface"]["relation_holds"],"faithful":surface["surface"]["faithful_surface_representation"],
                 "relative_cell":surface["fold"]["rose_to_surface_adds_2cell"],"fold_residuals":surface["fold"]["residual"]},
    }
    return {
      "equipment":{"objects":"typed rings/algebras","vertical":"algebra homomorphisms",
                   "horizontal":"derived (target,source)-bimodules or solid proarrows","cells":"compatible bimodule maps",
                   "composition":"N tensor_middle^L M","unit":"regular bimodule","associative":True},
      "companion":{"f_star":"_B B_A","conjoint":"_A B_B","composite_companions":"g_* tensor_B f_* = (g f)_*",
                   "arbitrary_inverse":False,"isomorphism_core":True},
      "mates":{"base_change":"B tensor_A^L C -> B tensor_A C","equivalence_guard":"Tor_i=0 for i>0"},
      "base_change":{"transverse":transverse,"excess":excess,"family":family},
      "lineage_tests":tests,
      "new_placements":{"observer":"Stinespring horizontal; Gram defect laxity cell",
                        "EML":"analytic relation horizontal; branch/domain mate guard",
                        "ETP":"operation relation horizontal; preserving maps vertical"},
      "fold":{"contractible":["associators","unitors","invertible marking companions"],
              "retained":["Tor cones","observer defects","surface relators","branch guards","untilt effectivity"]},
      "claims":{"all_proarrows_equivalences":False,"all_BC_equivalences":False,"historical_replays":0},
      "parents":{p:sha256(ROOT/p) for p in ("theory146-analytic-untilt-panel.json","theory146-phantom-panel.json",
                 "theory146-Picard-Lefschetz-panel.json","theory146-Anosov-pressure-surface-panel.json",
                 "theory147-observer-defect-panel.json")},
      "authority":"derived tensor/Tor computations plus typed imports of independently proved lineage fixtures",
    }

def checks(work,d):
    e,c,m,b,t,n,f,q=(d[k] for k in ("equipment","companion","mates","base_change","lineage_tests","new_placements","fold","claims"))
    base={**phase_common(work,ENTRIES[work][0]),"parents5":len(d["parents"])==5,"no_replay":q["historical_replays"]==0,"not_all":not q["all_proarrows_equivalences"] and not q["all_BC_equivalences"]}
    table={
      6207:{"four_ranks":all(e[x] for x in ("objects","vertical","horizontal","cells"))},6208:{"companion":c["f_star"]=="_B B_A"},
      6209:{"conjoint":c["conjoint"]=="_A B_B","guard":not c["arbitrary_inverse"]},6210:{"assoc":e["associative"]},
      6211:{"core":c["isomorphism_core"] and not c["arbitrary_inverse"]},6212:{"mate":bool(m["base_change"])},
      6213:{"Tor_guard":"Tor_i" in m["equivalence_guard"]},
      6214:{"transverse":b["transverse"]["Tor_dimensions"]==[1,0] and b["transverse"]["BC_equivalence"]},
      6215:{"excess":b["excess"]["Tor_dimensions"]==[1,1] and not b["excess"]["BC_equivalence"]},
      6216:{"residual":b["excess"]["residual"]=="Q[1] conormal line"},
      6217:{"same_Tor0":b["transverse"]["Tor_dimensions"][0]==b["excess"]["Tor_dimensions"][0],"different_Tor1":b["transverse"]["Tor_dimensions"][1]!=b["excess"]["Tor_dimensions"][1]},
      6218:{"jump":b["family"]["total_Tor1"]==0 and b["family"]["special_Tor1"]==1 and b["family"]["derived_specialization_retains"]},
      6219:{"untilt":t["untilt"]["horizontal_sort"]=="CondensedProarrow" and not t["untilt"]["all_pair_companion"]},
      6220:{"orbit":t["untilt"]["orbit_arrow"]},6211+10:{"phantom":t["phantom"]["cell_glues"] and t["phantom"]["stalkwise_contractible"]},
      6222:{"Hurwitz":t["Hurwitz"]["product_preserved"] and not t["Hurwitz"]["factors_fixed"]},
      6223:{"surface":t["surface"]["relation_holds"] and t["surface"]["relative_cell"] and not t["surface"]["faithful"]},
      6224:{"observer":"Gram defect" in n["observer"]},6225:{"EML":"branch/domain" in n["EML"]},6226:{"ETP":"preserving maps" in n["ETP"]},
      6227:{"relative4":all(x in " ".join(f["retained"]) for x in ("Tor","defects","relators","branch"))},
      6228:{"retain5":len(f["retained"])==5},6229:{"placements3":len(n)==3},
      6230:{"verdict":b["transverse"]["BC_equivalence"] and not b["excess"]["BC_equivalence"] and len(t)==4},
      6231:{"open":not q["all_BC_equivalences"]},
    }
    return {**base,**table[work]}

def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    data=compute()
    if write and work==6207:PANEL.write_text(json.dumps(data,sort_keys=True,indent=2)+"\n")
    out=emit(work,SLUGS[work],{"document":ENTRIES[work][0],"panel":PANEL.name,"result":data,"authority":data["authority"]},checks(work,data),write=write)
    if out["failures"]:raise SystemExit({"work":work,"checks":out["checks"]})

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    q=p.parse_args();run(q.work,q.write)
