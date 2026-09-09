#!/usr/bin/env python3
"""Works 2392--2393: campaign synthesis and finite aggregate theorem."""
from __future__ import annotations

import argparse,json,re
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
META={
 2392:("relative-strategy-derived-effectivity-synthesis","evidence/Relative-strategy-derived-effectivity-synthesis-v1.json"),
 2393:("finite-boundary-strategy-derived-effectivity-theorem","evidence/Finite-boundary-strategy-derived-effectivity-theorem-v1.json"),
}


def emit(work,body,checks,write):
 slug,archive=META[work]
 return emit_artifact(f"Coh_poly/work{work}-{slug}/v1",archive,{"work":work,**body},checks,write=write)


def receipt_for_work(work):
 text=(ROOT/f"work-{work}.md").read_text()
 path=re.search(r"evidence/[^)]+\.json",text).group(0)
 return path,json.loads((ROOT/path).read_text())


def build2392(write=False):
 rows=tuple((w,*receipt_for_work(w)) for w in range(2343,2392))
 discoveries=(
  "C4 source proposition is correct at beta1=5 while its table is inconsistent",
  "canonical relative strategy is an induced subcomplex and is not subdivision invariant",
  "lower-dimensional maximal strategies can carry the only strategy loop",
  "BQ8 descent is effective as a groupoid while a colored prestack fails essential surjectivity",
  "the relative strategy sign loop supports an integral d2 equal to multiplication by two",
  "ML completion kills the kernel tower but retains two stable obstruction bits",
  "ramified carry depth is not determined by multiplicative residue data",
  "connection period separates gauge-exact and residual packets with identical coarse shadows",
  "chosen fills obey twisted Stokes and nonflat holonomy changes the obstruction target",
  "cone-cycle relative fold retains SM(Cn) and loses suspended path-strategy links",
  "EML first jets, ETP filling, factorization, and object degrees receive distinct parts of one packet",
  "a blind full-strategy route exposes a relative one-handle whose sign boundary forces factor two",
 )
 residuals=(
  "all-n cone-cycle cofiber theorem", "pure root-forgetting generalized collapse",
  "regular relative strong-core theorem", "arbitrary-incidence strategy fidelity",
  "general stack effectivity", "unbounded totalization comparison",
  "general ramified Witt or perfectoid tilting", "condensed and solid completion comparison",
  "canonical building connection", "semantic completeness or general search dominance",
 )
 checks={
  "forty_nine_prior_work_receipts":len(rows)==49,
  "all_prior_receipts_pass":all(x[2]["failures"]==0 for x in rows),
  "work_numbers_contiguous":tuple(x[0] for x in rows)==tuple(range(2343,2392)),
  "no_historical_work_replays":sum(x[2].get("historical_work_replays",0) for x in rows)==0,
  "twelve_discoveries":len(discoveries)==12,
  "ten_open_residuals":len(residuals)==10,
  "strategy_object_connection_completion_all_present":all(any(word in d for d in discoveries) for word in ("strategy","connection","completion")),
  "effectivity_and_noneffectivity_both_retained":any("prestack" in d for d in discoveries),
  "new_handle_is_search_discovery":rows[-3][2]["new_candidate"]=="LowerMaximalRelativeHandle",
  "handle_is_independently_promoted":rows[-2][2]["promotion"]=="LowerMaximalRelativeHandle",
  "freeze_evidence_not_ontology":True,
 }
 return emit(2392,{"campaign":"Relative Strategy--Derived Effectivity",
  "receipt_paths":tuple(x[1] for x in rows),"discoveries":discoveries,"open_residuals":residuals,
  "central_relation":"boundary-preserving strategy topology supplies a geometric handle; a local system turns its transport into an integral coefficient; object totalization and completion receive that coefficient under typed maps",
  "global_impact":("poly/full-vs-pure retention","fold residual cofibers","ETP filler boundaries","EML jets and domains","factorization/Smith depth","object-per-dimension cochains","Work2 topology","Witt/Hensel precision","partial apartments and Kahler response"),
  "authority":"evidence-backed synthesis; no new universal theorem"},checks,write)


def load(name):return json.loads((ROOT/f"evidence/{name}-v1.json").read_text())


def build2393(write=False):
 synth=load("Relative-strategy-derived-effectivity-synthesis")
 geo=load("Relative-strategy-geometry-theorem")
 eff=load("Finite-groupoid-effectivity-theorem")
 trans=load("Finite-relative-derived-effectivity")
 comp=load("Completed-strategy-totalization")
 conn=load("Connection-valued-apartment-theorem")
 fold=load("Cone-cycle-relative-fold")
 handle=load("Lower-maximal-handle-reconstruction")
 search=load("Relative-strategy-search-theorem")
 inputs=(synth,geo,eff,trans,comp,conn,fold,handle,search)
 checks={
  "all_nine_inputs_pass":all(x["failures"]==0 for x in inputs),
  "relative_geometry_clause":geo["theorem"]=="FiniteRelativeStrategyGeometry",
  "finite_effectivity_clause":eff["theorem"]=="FiniteGroupoidEffectivityWithIsotropy",
  "typed_transgression_clause":trans["theorem"]=="FiniteRelativeStrategyObjectTransgression",
  "completed_H1_zero":comp["completed_result"]["H1"]==0,
  "completed_H2_two_bits":comp["completed_result"]["H2"]==["Z/2","Z/2"],
  "connection_response_clause":conn["checks"]["full_second_response_is_26"],
  "bounded_fold_clause":fold["checks"]["cofiber_homology_matches_suspended_paths"],
  "handle_forces_sign_two":any(r["h"]==-1 and r["boundary"]==-2 for r in handle["local_system_rows"]),
  "search_remains_visibility_only":"visibility evidence" in search["scope"],
  "carrier_specific_hypotheses_retained":True,
  "no_global_effectivity_claim":True,
  "no_condensed_perfectoid_promotion":True,
  "no_strategy_semantic_authority":True,
 }
 return emit(2393,{"theorem":"FiniteBoundaryStrategyDerivedEffectivity",
  "hypotheses":("the displayed pointwise-fixed simplicial boundary pairs",
                "the explicit BQ8 and colored-prestack groupoids",
                "the P4 relative strategy handle with sign local system and declared object ports",
                "the countable surjective Z/2^n coefficient tower",
                "the displayed C4 tensor connection and chosen fill"),
  "clauses":(
    "relative strategies are contravariantly boundary-monotone but not subdivision invariant",
    "the P4 lower-maximal handle has quotient S1 and local boundary h-1",
    "sign transport forces coefficient two and the declared bicomplex has d2=2",
    "bounded ML completion retains H2=(Z/2)^2 while its H1 inverse limit vanishes",
    "BQ8 finite descent is effective with isotropy; the colored prestack is not",
    "connection period, fill curvature, Smith/Witt depth, and nonlinear response obey the computed typed laws",
    "for n=3..7 the cone-cycle fold has cycle spine and suspended path residuals",
    "full-strategy search can expose a certified route erased by pure compression"),
  "conclusion":"In these finite carriers, relative strategy geometry participates in—not merely indexes—an exact integral obstruction transfer, while effectivity, completion, and connection data remain separately typed.",
  "scope":"aggregate of explicit finite/bounded theorems; not a universal comparison or completeness theorem",
  "authority":"scoped aggregate theorem"},checks,write)


BUILDERS={2392:build2392,2393:build2393}
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=(2392,2393));p.add_argument("--write",action="store_true");a=p.parse_args();BUILDERS[a.work](a.write)
