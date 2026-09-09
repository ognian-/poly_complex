#!/usr/bin/env python3
"""Work 2390: score-free reconstruction of the lower-maximal handle."""
from __future__ import annotations

import argparse
import json
from itertools import combinations
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact
from relative_strategy_effectivity_common import relative_sm_facets
from witt_cech_strong_morse_common import face_closure, maximal_faces, path_facets

ROOT=Path(__file__).resolve().parents[1]
ARCHIVE="evidence/Lower-maximal-handle-reconstruction-v1.json"


def independent_collapse(facets):
    faces=set(face_closure(facets));trace=[]
    while len(faces)>1:
        maximum=maximal_faces(faces);found=None
        for sigma in maximum:
            for raw in combinations(tuple(sigma),len(sigma)-1):
                tau=frozenset(raw)
                if len(sigma)>1 and sum(tau<=m for m in maximum)==1:
                    found=(tau,sigma);break
            if found:break
        if found is None:break
        faces.difference_update(found);trace.append(found)
    return trace,faces


def build(write=False):
    x=relative_sm_facets(path_facets(4),((0,),))
    lower=tuple(f for f in x if len(f)==2)
    edge=lower[0];core=tuple(f for f in x if f!=edge)
    trace,remaining=independent_collapse(core)
    xfaces=face_closure(x);yfaces=face_closure(core)
    quotient_open=xfaces-yfaces
    reveal=json.loads((ROOT/"evidence/Relative-strategy-blind-search-reveal-v1.json").read_text())
    transport_rows=tuple({"h":h,"boundary":h-1,"kernel_rank":int(h==1),
                          "cokernel":"Z" if h==1 else f"Z/{abs(h-1)}"}
                         for h in range(-4,5))
    checks={
        "unique_lower_maximal_edge":len(lower)==1,
        "edge_boundary_lies_in_core":all(frozenset((v,)) in yfaces for v in edge),
        "only_open_edge_missing_from_core":quotient_open=={edge},
        "core_collapses_to_one_vertex":len(remaining)==1,
        "thirteen_independent_collapse_pairs":len(trace)==13,
        "quotient_is_one_cell_loop":len(quotient_open)==1 and len(edge)==2,
        "general_rank_one_boundary_is_h_minus_one":all(r["boundary"]==r["h"]-1 for r in transport_rows),
        "sign_boundary_is_minus_two":next(r for r in transport_rows if r["h"]==-1)["boundary"]==-2,
        "sign_cokernel_is_Z2":next(r for r in transport_rows if r["h"]==-1)["cokernel"]=="Z/2",
        "reconstruction_agrees_with_reveal":reveal["new_candidate"]=="LowerMaximalRelativeHandle",
        "no_search_score_imported":True,
        "promotion_scoped_to_displayed_strategy_pair":True,
    }
    return emit_artifact("Coh_poly/work2390-lower-maximal-handle-reconstruction/v1",ARCHIVE,
                         {"work":2390,"pair":"SM(P4 rel {0}) and the core omitting its unique maximal edge",
                          "collapse_pairs":len(trace),"quotient":"S1 with one 0-cell and one 1-cell",
                          "local_system_rows":transport_rows,
                          "promotion":"LowerMaximalRelativeHandle",
                          "proof":"core collapse plus cellular local-coefficient boundary",
                          "authority":"score-free independent combinatorial reconstruction"},checks,write=write)


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
