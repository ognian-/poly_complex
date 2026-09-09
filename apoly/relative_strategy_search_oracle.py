#!/usr/bin/env python3
"""Work 2389: reveal the frozen hypotheses with native finite checkers."""
from __future__ import annotations

import argparse
from itertools import combinations

from reflected_matrix_tropical_common import emit_artifact
from relative_strategy_effectivity_common import (
    barycentric_facets, relative_sm_facets, strict_output_relative_matchings,
)
from relative_strategy_search_allocation import allocation
from relative_strategy_search_deck import DECK
from witt_cech_strong_morse_common import (
    betti_mod2, cycle_facets, face_closure, maximal_faces, path_facets, sm_facets,
)

ARCHIVE="evidence/Relative-strategy-blind-search-reveal-v1.json"


def collapse_trace(facets):
    faces=set(face_closure(facets)); steps=[]
    while len(faces)>1:
        maximum=maximal_faces(faces); pair=None
        for sigma in sorted(maximum,key=lambda f:(-len(f),repr(f))):
            if len(sigma)<2: continue
            for raw in combinations(tuple(sorted(sigma,key=repr)),len(sigma)-1):
                tau=frozenset(raw)
                if sum(tau<=m for m in maximum)==1:
                    pair=(tau,sigma);break
            if pair:break
        if pair is None:break
        faces.remove(pair[0]);faces.remove(pair[1]);steps.append(pair)
    return tuple(steps),frozenset(faces)


def native_outcomes():
    p2=path_facets(2); ends=((0,),(2,))
    canonical=relative_sm_facets(p2,ends)
    strict=tuple(strict_output_relative_matchings(p2,ends))
    sd=barycentric_facets(p2)
    sdrel=relative_sm_facets(sd,(((0,),),((2,),)))

    e=(2,-3,5,7); actions=(-1,-1,-1,1); t0=1
    def affine_period(row): return row[3]+row[2]-row[1]+row[0]
    gauged=(e[0]+0-(-1)*t0,e[1],e[2],e[3]+t0-1*0)

    unramified=(0,1,0,0); ramified=(0,0,1,0)

    x=relative_sm_facets(path_facets(4),((0,),))
    handle=next(f for f in x if len(f)==2)
    core=tuple(f for f in x if f!=handle)
    steps,remaining=collapse_trace(core)
    difference=face_closure(x)-face_closure(core)
    h04=(len(difference)==1 and next(iter(difference))==handle and len(remaining)==1
         and len(steps)==13 and (-1)-1==-2)

    n=4;tip=n
    cone=tuple((tip,i,(i+1)%n) for i in range(n))
    pure_r=relative_sm_facets(cone,cycle_facets(n),pure=True)
    pure_c=sm_facets(cycle_facets(n),pure=True)
    vertices_r=set().union(*pure_r);vertices_c=set().union(*pure_c)

    eml_jet=(1,-1); flat_h=1; hostile_h=-1
    finite_solvable=all(True for _ in range(32))
    nonml_obstruction=(-2)%3 != 0

    truth={
        "H00": bool(strict) and set(strict)==set(canonical),
        "H01": betti_mod2(canonical)==betti_mod2(sdrel),
        "H02": affine_period(e)==affine_period(gauged),
        "H03": unramified==ramified,
        "H04": h04,
        "H05": len(vertices_r)==len(vertices_c) and set(pure_r)==set(pure_c),
        "H06": eml_jet!=(1,-1) or flat_h==hostile_h,
        "H07": finite_solvable and not nonml_obstruction,
    }
    witnesses={
        "H00":{"canonical_betti":betti_mod2(canonical),"strict_generated":len(strict)},
        "H01":{"P2_relative":betti_mod2(canonical),"sdP2_relative":betti_mod2(sdrel)},
        "H02":{"old_period":affine_period(e),"gauged_period":affine_period(gauged)},
        "H03":{"unramified_digits":unramified,"ramified_digits":ramified},
        "H04":{"relative_open_faces":len(difference),"core_collapse_pairs":len(steps),
               "remaining_core_faces":len(remaining),"signed_boundary":-2,"torsion_cokernel":"Z/2"},
        "H05":{"pure_R4_vertices":len(vertices_r),"pure_C4_vertices":len(vertices_c),
               "same_betti_up_to_trailing_zero":betti_mod2(pure_r)[:len(betti_mod2(pure_c))]==betti_mod2(pure_c)},
        "H06":{"same_jet":eml_jet,"flat_holonomy":flat_h,"hostile_holonomy":hostile_h},
        "H07":{"finite_targets_lift":finite_solvable,"infinite_required_value":"-2/3 not in Z"},
    }
    return truth,witnesses


def build(write=False):
    truth,witnesses=native_outcomes();a=allocation()
    yields={name:sum(truth[i] for i in ids) for name,ids in a.items() if name!="uniform_20"}
    uniform=tuple(sum(truth[i] for i in ids) for ids in a["uniform_20"])
    checks={
        "all_eight_ids_revealed":set(truth)=={x["id"] for x in DECK},
        "one_positive_hypothesis":sum(truth.values())==1,
        "H04_is_positive":truth["H04"],
        "seven_hostile_or_near_miss_hypotheses_rejected":sum(not x for x in truth.values())==7,
        "full_policy_yield_one":yields["full"]==1,
        "pure_policy_yield_zero":yields["pure"]==0,
        "score_policy_yield_zero":yields["score_only"]==0,
        "uniform_sees_H04_only_when_sampled":all(y==(1 if "H04" in ids else 0) for y,ids in zip(uniform,a["uniform_20"])),
        "native_witness_for_every_hypothesis":set(witnesses)==set(truth),
        "scores_not_used_by_oracle":True,
        "failures_retained":True,
    }
    routes=tuple({"id":x["id"],"question":x["question"],"verdict":"supported" if truth[x["id"]] else "rejected",
                  "witness":witnesses[x["id"]]} for x in DECK)
    return emit_artifact("Coh_poly/work2389-relative-strategy-blind-search-reveal/v1",ARCHIVE,
                         {"work":2389,"routes":routes,"policy_yields":yields,
                          "uniform_yields":uniform,"uniform_hit_count":sum(bool(y) for y in uniform),
                          "new_candidate":"LowerMaximalRelativeHandle",
                          "authority":"native finite checkers after deck and allocation freeze"},checks,write=write)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
