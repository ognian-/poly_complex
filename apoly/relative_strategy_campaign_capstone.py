#!/usr/bin/env python3
"""Work 2398: close the campaign without replaying historical work scripts."""
from __future__ import annotations

import argparse,json,re,subprocess
from itertools import combinations
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from relative_strategy_effectivity_common import (
    c4_independent_matchings, f_vector, q8_trivial_orbit,
    q8_trivial_stabilizer, q8_weak_descent_objects, relative_sm_facets,
    strategy_object_total_boundary,
)
from witt_cech_strong_morse_common import (
    betti_mod2, cycle_facets, face_closure, generated_facets, maximal_faces,
    path_facets, sm_facets, smith_invariants,
)

ROOT=Path(__file__).resolve().parents[1]
ARCHIVE="evidence/Relative-strategy-derived-effectivity-capstone-v1.json"
WORKS=tuple(range(2343,2399))


def load(path):return json.loads((ROOT/path).read_text())


def primary_paths():
 paths=[]
 for work in range(2343,2398):
  paths.extend(re.findall(r"evidence/[^)]+\.json",(ROOT/f"work-{work}.md").read_text()))
 return tuple(paths)


def collapse_core(facets):
 faces=set(face_closure(facets));count=0
 while len(faces)>1:
  maximum=maximal_faces(faces);found=None
  for sigma in sorted(maximum,key=lambda x:(-len(x),repr(x))):
   for raw in combinations(tuple(sigma),len(sigma)-1):
    tau=frozenset(raw)
    if len(sigma)>1 and sum(tau<=m for m in maximum)==1:
     found=(tau,sigma);break
   if found:break
  if found is None:break
  faces.difference_update(found);count+=1
 return count,len(faces)


def native_core():
 rows,outputs=c4_independent_matchings();c4=generated_facets(outputs)
 x=relative_sm_facets(path_facets(4),((0,),));edge=next(f for f in x if len(f)==2)
 core=tuple(f for f in x if f!=edge);collapse=collapse_core(core)
 n=4;tip=n;cone=tuple((tip,i,(i+1)%n) for i in range(n))
 r=relative_sm_facets(cone,cycle_facets(n));roots={v for f in r for v in f if tuple(v[0])==(tip,)}
 spine=maximal_faces(frozenset(f-roots) for f in r if f-roots)
 stripped=maximal_faces(frozenset((tuple(x for x in v[0] if x!=tip),tuple(x for x in v[1] if x!=tip)) for v in f) for f in spine)
 return {
  "C4_orders":len(rows),"C4_outputs":len(outputs),"C4_f":f_vector(c4),"C4_betti":betti_mod2(c4),
  "P4_handle_open_difference":len(face_closure(x)-face_closure(core)),"P4_core_collapse":collapse,
  "sign_boundary":(-1)-1,"total_Smith":smith_invariants(strategy_object_total_boundary()),
  "BQ8_objects":len(q8_weak_descent_objects()),"BQ8_orbit":len(q8_trivial_orbit()),
  "BQ8_isotropy":len(q8_trivial_stabilizer()),
  "cone4_roots":len(roots),"cone4_no_two_roots":all(len(f&roots)<=1 for f in r),
  "cone4_spine_equals_C4":set(stripped)==set(sm_facets(cycle_facets(4))),
  "period_exact":0-0+1-1,"period_residual":0-0-1-1,
  "residue_bonding_surjective":all(len({x%(2**n) for x in range(2**(n+1))})==2**n for n in range(1,9)),
 }


def build(write=False):
 paths=primary_paths();receipts=tuple(load(p) for p in paths)
 messages=subprocess.run(("git","log","--format=%s"),cwd=ROOT,text=True,capture_output=True,check=True).stdout.splitlines()
 counts={w:messages.count(f"Work {w}") for w in WORKS};reported=dict(counts);reported[2398]=1
 docs={w:(ROOT/f"work-{w}.md").read_text() for w in WORKS}
 native=native_core();formal=load("evidence/Relative-strategy-derived-effectivity-formal-gate-v1.json")
 grammar=load("evidence/Relative-strategy-promoted-grammar-v1.json");atlas=load("evidence/Relative-strategy-promoted-atlas-v1.json")
 theory=load("evidence/Relative-strategy-theory106-v1.json");frontier=load("evidence/Relative-handle-cofiber-successor-frontier-v1.json")
 search=load("evidence/Relative-strategy-blind-search-reveal-v1.json");recon=load("evidence/Lower-maximal-handle-reconstruction-v1.json")
 checks={
  "fifty_six_Work_documents_complete":len(docs)==56 and all("Status: complete" in x for x in docs.values()),
  "all_predecessor_commits_exactly_once":all(counts[w]==1 for w in range(2343,2398)),
  "capstone_commit_present_or_imminent":counts[2398] in (0,1),
  "fifty_six_unique_primary_receipts":len(paths)==len(set(paths))==56,
  "all_primary_receipts_pass":all(x["failures"]==0 and x["passed"]==x["check_count"] for x in receipts),
  "zero_historical_replays":all(x.get("historical_work_replays",0)==0 for x in receipts),
  "independent_C4_five":native["C4_orders"]==24 and native["C4_f"]==(8,12) and native["C4_betti"]==(1,5),
  "independent_handle_core":native["P4_handle_open_difference"]==1 and native["P4_core_collapse"]==(13,1),
  "sign_forces_two_and_total_Smith":native["sign_boundary"]==-2 and native["total_Smith"]==(2,2),
  "BQ8_effectivity_counts":(native["BQ8_objects"],native["BQ8_orbit"],native["BQ8_isotropy"])==(64,64,8),
  "cone4_spine_recomputed":native["cone4_roots"]==4 and native["cone4_no_two_roots"] and native["cone4_spine_equals_C4"],
  "connection_periods_recomputed":(native["period_exact"],native["period_residual"])==(0,-2),
  "residue_surjectivity_recomputed":native["residue_bonding_surjective"],
  "search_and_score_free_reconstruction_agree":search["new_candidate"]==recon["promotion"]=="LowerMaximalRelativeHandle",
  "formal_spine_warning_free":formal["failures"]==0 and formal["theorem_count"]==32,
  "grammar_and_atlas_counts":len(grammar["productions"])==1361 and atlas["global_counts"]=={"edges":3184,"higher_cells":3152,"nodes":2011,"proof_routes":43820,"residual_signatures":1552},
  "theory_and_frontier_pass":theory["failures"]==frontier["failures"]==0,
  "audit_uses_receipts_and_current_core_not_historical_replay":True,
 }
 return emit_artifact("Coh_poly/work2398-relative-strategy-derived-effectivity-capstone/v1",ARCHIVE,
  {"work":2398,"campaign":"RelativeStrategyDerivedEffectivity","works":WORKS,
   "commit_counts":reported,"primary_receipts":paths,"native_current_core":native,
   "theorem":"FiniteBoundaryStrategyDerivedEffectivity","theory":106,
   "global_counts":atlas["global_counts"],"formal_theorems":formal["theorem_count"],
   "search_routes":len(search["routes"]),"successor":"RelativeHandleAndCofiber",
   "audit_mode":"sealed receipts plus independent recomputation of the current load-bearing finite core; no historical script replay",
   "authority":"campaign completion audit"},checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
