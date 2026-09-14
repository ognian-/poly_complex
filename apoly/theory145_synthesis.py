#!/usr/bin/env python3
"""Typed roadmap integration and Theory 145 synthesis, Works 5900--5901."""
from __future__ import annotations

import argparse
import json
import re

from theory145_assurance import chain, prospective
from theory145_atlas import OPEN, PROMOTIONS
from theory145_common import ROOT, emit, flat, load, materialize, phase_common
from theory145_formal import compute as formal_compute


ENTRIES={
 5900:("theory145-typed-roadmap-integration.md","Theory 145 typed-complex and roadmap integration",r"""
The cumulative typed-complex map and global-relation roadmap now record the
closed-but-exact higher-Chow relation, 98-component support residual,
genuinely coupled Kähler tube, marked root coefficient groupoid, reconstructed
circle spectral triple, finite flat untilt torsor, and dense harmonic Anosov
arc.  Group-valued spanning-tree normal form and associated-torsor descent
join these without erasing their coefficient groups.  All six global stopping
cuts and the dependent-port search deficiency remain explicit.
"""),
 5901:("theory-145.md","Theory 145 synthesis theorem",r"""
Theory 145 executes the six-frontier construction campaign proposed by
Theory 144 and adds two reusable unification laws.

On the smooth sextic double locus, the rational functions
f=F7|Y/x1^7 and g=x2/x3 define a four-term tame-symbol relation whose
codimension-two Gersten boundary cancels exactly.  It is a genuine non-plane
closed relation carrier, but it is also the boundary of the global symbol
{f,g}; consequently its higher-Chow class, Deligne regulator, and nearby
pairing vanish.  The normal-line torsor makes the cap scalar upstairs while
its deck character obstructs scalar descent.  Picard rank one proves a
common-factor regulator no-go.  A separate Fermat Fourier calculation gives
a 343-entry cyclotomic tensor with zero marginals but nonzero supportwise
quadratic response: the fold shadow vanishes while 1,176 entries survive in
two packets.  Its 98 incidence components identify the next required object,
an independent-symbol graph-response homotopy.

For categorical Kähler geometry, an actual rank-two A2 complex with
off-diagonal differential has no common orthogonal splitting.  Its finite
superconnection response is analytic and branch-safe.  A sign-flip unitary
makes the coupling response even, hence its first coupling jet vanishes.
Combining the separated strict dissipation floor with a compact Hessian bound
proves mass decrease on an open tube of genuinely coupled rank-two complexes
and on finite coupling graphs.  The actual Hessian, noncompact coercivity,
large coupling, arbitrary complexes, and global Question 5.18 remain open.

The sextic's torsion-free rank-520 alternating lattice admits a marked
symplectic plane.  Its two Picard--Lefschetz transvections give an integral
B3 representation; the full twist acts by -I and prevents integral Weyl
descent.  Modulo two, the transvections become involutions and generate
GL2(F2), canonically isomorphic to W(A2).  Thus marked integral braid and
marked mod-two root coefficient functors exist.  The symplectic marking
torsor and its action groupoid are the unmarked receiver; explicit geometric
vanishing paths and a canonical unmarked integral functor remain open.

The spectral frontier closes for the explicit circle triple
(C[z,z^-1],L2(S1),-i d/dtheta): its Sobolev domain, compact resolvent,
spectral dimension one, and bounded commutators are proved.  Nested Fourier
Galerkin sections have exact Newton reconstructions and norm-resolvent,
zeta, and heat convergence.  Hard cutoff retains commutator naturality but
has a norm-one product seam; cyclic closure repairs multiplication while its
commutator grows as 2N.  The coherent tower, inclusions, algebra action, and
Feshbach residual reconstruct the unbounded circle model.  Finite spectra
alone and this commutative example do not prove general Connes reconstruction.

For varying untilts, conormal lines become comparable only after declared
realization in a common coefficient category.  Their isomorphisms form a
Gm-torsor.  On a four-chart comparison nerve a parallel frame exists exactly
when loop holonomy is one; exact rational examples realize holonomy one and
two.  Valuation puts the obstruction in the unique harmonic edge channel of
C4, and tensoring with the rank-520 finite-free lattice, condensation, and
p-completion preserve it.  This proves a finite flat descent mechanism and
its response-complete fold, not analytic comparison or effectivity among
arbitrary Fargues--Fontaine untilts.

For the explicit SL3 deformation, the logarithmic generator directions give
eight Lie words whose determinant is an exact degree-18 polynomial.  Its
Sturm chain has no root on a rational interval containing the full Schottky
arc, so every member is Zariski dense.  Uniform ping--pong makes the images
faithful free and projective-Anosov; property (T) makes all of them
nonlattices.  Their inverse-pair Cayley orbit maps are graph-harmonic, while
the normalized energy 208+56s+8s^2, mixed boundary flags, adjoint spectrum,
and density minor give independent nonconstant responses.  Surface harmonic
comparison and classification remain open.

The new global law says that a flat group-valued connection on a connected
finite graph gauges to identity on a spanning tree and retains b1 chord
holonomies modulo simultaneous conjugacy.  Associated invariant tensors
descend; frames generally do not; equivariant tensors remain bundle-valued.
This simultaneously organizes EML winding, Picard--Lefschetz marking,
untilt periods, and Anosov rose folds.  A symmetry-filtered response law
separately explains why a vanishing first jet routes search to a Hessian.

Four perturbed search observers and a twelve-schema, two-to-five-input
grammar retain strict, relaxed, negative, and mixed-carrier candidates.  Three
candidates are independently promoted; flat typing's false covers expose the
need for dependent ports.  A read-free program reconstructs 55 finite checks,
and Lean verifies 64 warning-free finite theorems and scope separators.  The
append-only grammar has 5,155 productions; the global atlas has 5,876 nodes,
7,083 edges, 4,400 higher cells, 139,119 retained routes, and 2,051 residual
signatures.  Classic Hodge, global categorical Kähler, unmarked integral root
descent, general Connes reconstruction, analytic untilt effectivity, and
discrete-Lie classification remain explicit frontiers.
"""),
}
SLUGS={5900:"Theory145-typed-roadmap-integration",5901:"Theory145-synthesis-theorem"}
PANEL=ROOT/"theory145-typed-roadmap-panel.json";CAPSTONE=ROOT/"theory145-capstone.json"
INVENTORY=ROOT/"theory145-campaign-inventory.json";CLOSEOUT=ROOT/"theory145-prospective-closeout.jsonl"


def integration():
    atlas=load("theory145-atlas-integration-panel.json");assurance=load("theory145-assurance-panel.json");reflect=load("theory145-reflection-integration-panel.json")
    typed=flat("typed-complex.md");road=flat("global-relation-complex-roadmap.md")
    return {"typed_status":"through Theory 145" in typed,"typed_section":"## Theory 145 --" in typed,
      "roadmap_status":"through Theory 145" in road,"roadmap_section":"## Theory 145 --" in road,
      "typed_holonomy":"gauge-trivialized on a spanning tree" in typed,"roadmap_six_targets":"six coordinated construction targets" in road,
      "atlas_counts":atlas["atlas"]["global_counts"],"grammar":atlas["grammar"]["target"],
      "links":len(reflect["links"]),"open_rules":len(OPEN),"assured":not assurance["independent"]["failures"] and assurance["formal"]["warning_free"],
      "global_claims":{"classic_Hodge":False,"global_Kahler":False,"unmarked_root":False,"general_Connes":False,"analytic_untilt":False,"Lie_classification":False},
      "historical_replays":0}


def inventory():
    scripts=sorted(p.name for p in (ROOT/"apoly").glob("theory145_*.py"));panels=sorted(p.name for p in ROOT.glob("theory145-*-panel.json"))
    return {"range":[5752,5901],"planned_works":150,"scripts":scripts,"script_count":len(scripts),"panels":panels,"panel_count":len(panels),
      "documents":sum((ROOT/f"work-{w}.md").exists() for w in range(5752,5902)),"prior_receipts":chain(5900),"historical_replays":0}


def capstone():
    inv=inventory();atlas=load("theory145-atlas-integration-panel.json");assurance=load("theory145-assurance-panel.json");formal=formal_compute();close=prospective("close")
    return {"theory":145,"range":[5752,5901],"planned_works":150,"documents":inv["documents"],"scripts":inv["script_count"],"panels":inv["panel_count"],
      "prior_receipts":inv["prior_receipts"],"grammar":atlas["grammar"]["target"],"atlas_counts":atlas["atlas"]["global_counts"],
      "atlas_delta":atlas["atlas"]["new_counts"],"native_promotions":len(PROMOTIONS),"open_frontiers":len(OPEN),
      "assurance":assurance,"formal":{"theorems":formal["theorem_count"],"warning_free":formal["warning_free"],"returncode":formal["returncode"]},
      "commitments":{"count":len(close),"all_open":all(x["opened"] for x in close)},
      "scoped_advances":["closed relation carrier with exactness separator","genuinely coupled Kahler tube","marked PL root coefficient",
                         "reconstructed unbounded circle triple","finite flat untilt descent torsor","dense nonlattice harmonic Anosov arc",
                         "group-valued fold normal form","associated-torsor descent"],
      "global_claims":{"classic_Hodge":False,"global_Kahler":False,"unmarked_integral_root":False,"general_Connes":False,"analytic_untilt":False,"Lie_classification":False},
      "historical_replays":0}


def checks(work,d):
    target={"edges":7083,"higher_cells":4400,"nodes":5876,"proof_routes":139119,"residual_signatures":2051}
    if work==5900:return {"typed_status":d["typed_status"],"typed_section":d["typed_section"],"roadmap_status":d["roadmap_status"],"roadmap_section":d["roadmap_section"],
      "holonomy":d["typed_holonomy"],"six_targets":d["roadmap_six_targets"],"atlas":d["atlas_counts"]==target,"grammar5155":d["grammar"]==5155,
      "links18":d["links"]==18,"open12":d["open_rules"]==12,"assured":d["assured"],"no_globals":not any(d["global_claims"].values()),"no_replay":d["historical_replays"]==0}
    return {"works150":d["planned_works"]==d["documents"]==150,"scripts15":d["scripts"]==15,"panels14":d["panels"]==14,
      "prior149":d["prior_receipts"]["count"]==149 and d["prior_receipts"]["all_exact"],"grammar5155":d["grammar"]==5155,
      "atlas":d["atlas_counts"]==target,"delta":d["atlas_delta"]=={"edges":250,"higher_cells":36,"nodes":250,"proof_routes":627,"residual_signatures":12},
      "promotions57":d["native_promotions"]==57,"open12":d["open_frontiers"]==12,"formal64":d["formal"]=={"theorems":64,"warning_free":True,"returncode":0},
      "commitments60":d["commitments"]=={"count":60,"all_open":True},"advances8":len(d["scoped_advances"])==8,
      "no_globals":not any(d["global_claims"].values()),"no_replay":d["historical_replays"]==0}


def run(work:int,write:bool=False):
    if write:materialize(work,ENTRIES,SLUGS)
    if work==5900:d=integration();path=PANEL
    else:d=capstone();path=CAPSTONE
    if write:
        path.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
        if work==5901:
            INVENTORY.write_text(json.dumps(inventory(),sort_keys=True,indent=2)+"\n")
            CLOSEOUT.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in prospective("close")))
    body={"document":ENTRIES[work][0],"result_file":path.name,"result":d,"authority":"receipt-backed scoped synthesis with all global stopping cuts retained"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true")
    a=p.parse_args();run(a.work,a.write)
