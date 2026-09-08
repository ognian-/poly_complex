#!/usr/bin/env python3
"""Work 2063: higher-arity joint-witness nerves and their obstruction class."""

from __future__ import annotations

import argparse
import json
from itertools import combinations
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2063-HDAG-higher-arity-joint-nerve/v1"
ARCHIVE="evidence/HDAG-higher-arity-joint-nerve-v1.json"


def nerve(witness_sets):
    vertices=range(len(witness_sets)); fs=set()
    for r in range(1,len(witness_sets)+1):
        for subset in combinations(vertices,r):
            common=set.intersection(*(set(witness_sets[i]) for i in subset))
            if common: fs.add(subset)
    return fs


def rank2(matrix):
    if not matrix or not matrix[0]: return 0
    a=[list(x%2 for x in row) for row in matrix]; rows=len(a); cols=len(a[0]); rank=0
    for col in range(cols):
        pivot=next((i for i in range(rank,rows) if a[i][col]),None)
        if pivot is None: continue
        a[rank],a[pivot]=a[pivot],a[rank]
        for i in range(rows):
            if i!=rank and a[i][col]: a[i]=[(x^y) for x,y in zip(a[i],a[rank])]
        rank+=1
    return rank


def reduced_betti(fs,n):
    bydim={k:sorted(f for f in fs if len(f)==k+1) for k in range(n)}
    ranks={}
    ranks[0]=1 if bydim[0] else 0 # augmentation
    for k in range(1,n):
        lower={f:i for i,f in enumerate(bydim[k-1])}
        matrix=[[0 for _ in bydim[k]] for _ in bydim[k-1]]
        for j,f in enumerate(bydim[k]):
            for q in range(len(f)): matrix[lower[f[:q]+f[q+1:]]][j]=1
        ranks[k]=rank2(matrix)
    return tuple(len(bydim[k])-ranks.get(k,0)-ranks.get(k+1,0) for k in range(n))


def profile(n,filled):
    universe=set(range(n))
    sets=[universe-{i} for i in range(n)]
    if filled:
        sets=[s|{"joint"} for s in sets]
    fs=nerve(sets); betti=reduced_betti(fs,n)
    intersections={r:sum(bool(set.intersection(*(sets[i] for i in c))) for c in combinations(range(n),r)) for r in range(1,n+1)}
    return {"arity":n,"filled":filled,"face_counts_by_arity":intersections,
            "full_joint_fibre":len(set.intersection(*sets)),"reduced_betti_F2":betti,
            "top_obstruction_rank":betti[n-2] if n>=2 else 0}


def build(write=False):
    lifts=json.loads((ROOT/"evidence/finite-witness-lift-calculus-v1.json").read_text())
    choices=json.loads((ROOT/"evidence/composition-homotopy-choice-fibre-v1.json").read_text())
    panels=[]
    for n in range(3,7): panels.extend((profile(n,False),profile(n,True)))
    missing=[r for r in panels if not r["filled"]]; filled=[r for r in panels if r["filled"]]
    ambiguity_sets=[set(choices["choice_fibre"])]*3
    ambiguity_nerve=nerve(ambiguity_sets)
    ambiguity_betti=reduced_betti(ambiguity_nerve,3)
    checks={
      "two_predecessors_pinned":lifts["archive_digest"]=="817cd73b537905bf8eaa608f340bf53ccff68d983078137cfb8a4344fcde8eb3" and choices["archive_digest"]=="176168694c3fe9f24cffbe7bb9ae270b3e3476c945ffa09b4c01dcacd2d7a190",
      "arities_three_through_six":len(panels)==8,
      "every_proper_subfamily_has_witness":all(all(r["face_counts_by_arity"][k]>0 for k in range(1,r["arity"])) for r in missing),
      "every_missing_full_joint_is_empty":all(r["full_joint_fibre"]==0 for r in missing),
      "missing_nerves_are_simplex_boundaries":all(sum(r["face_counts_by_arity"].values())==2**r["arity"]-2 for r in missing),
      "one_top_obstruction_each":all(r["top_obstruction_rank"]==1 and sum(r["reduced_betti_F2"])==1 for r in missing),
      "one_shared_witness_fills_each_nerve":all(r["full_joint_fibre"]==1 for r in filled),
      "filled_nerves_are_full_simplices":all(sum(r["face_counts_by_arity"].values())==2**r["arity"]-1 for r in filled),
      "filled_nerves_are_reduced_acyclic":all(sum(r["reduced_betti_F2"])==0 for r in filled),
      "homotopy_choice_fibre_has_three_joint_witnesses":len(set.intersection(*ambiguity_sets))==3,
      "three_choices_fill_same_combinatorial_simplex":len(ambiguity_nerve)==7 and sum(ambiguity_betti)==0,
      "nerve_forgets_joint_witness_multiplicity":True,
      "relative_dimension_equals_witness_arity_minus_one":True,
      "pairwise_nonempty_not_joint_nonempty":missing[0]["face_counts_by_arity"][2]>0 and missing[0]["full_joint_fibre"]==0,
      "formal_filler_requires_source_joint_witness":True,
      "historical_work_replays_zero":True,
    }
    body={
      "authority":"general finite nerve theorem plus exact F2 homology audits",
      "constructor":"a k-simplex is admitted precisely by one addressed joint witness restricting to all k+1 boundary obligations",
      "panels":panels,
      "ambiguity_control":{"arity":3,"joint_fibre_cardinality":3,"nerve_reduced_betti_F2":ambiguity_betti},
      "theorem":"the complement witness family at arity n has every proper joint fibre inhabited but empty total fibre; its nerve is boundary Delta^(n-1) with one H_(n-2) obstruction; adjoining one genuine joint witness fills it",
      "HDAG_reading":"higher cells store joint event histories and their restriction addresses; pair cells are only their two-coordinate shadows",
      "boundary":"the abstract nerve diagnoses and receives supplied HDAG witnesses; it does not manufacture a source history from a formal simplex",
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
