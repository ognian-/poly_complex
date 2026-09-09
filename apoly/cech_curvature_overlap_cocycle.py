#!/usr/bin/env python3
"""Work 2272: Cech cocycle law for relative edge-current/curvature data."""
from __future__ import annotations

import argparse

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work2272-cech-curvature-overlap-cocycle/v1"
ARCHIVE = "evidence/Cech-curvature-overlap-cocycle-v1.json"

EDGES = ((0,1),(0,2),(1,2),(1,3),(2,3))


def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def add(*rows): return tuple(sum(values) for values in zip(*rows))
def div(row):
    out=[0,0,0,0]
    for coefficient,(a,b) in zip(row,EDGES): out[a]-=coefficient; out[b]+=coefficient
    return tuple(out)


def build(write: bool = False):
    local = ((0,1,-1,0,0), (1,1,0,-1,0), (2,0,1,-1,-2))
    d01,d12,d20 = sub(local[1],local[0]),sub(local[2],local[1]),sub(local[0],local[2])
    curvature = tuple(div(row) for row in local)
    hostile20 = tuple(x+(1 if i==0 else 0) for i,x in enumerate(d20))
    checks = {
        "edge_current_Cech_cocycle": add(d01,d12,d20) == (0,0,0,0,0),
        "curvature_transition_is_divergence": all(sub(curvature[j],curvature[i]) == div(sub(local[j],local[i])) for i in range(3) for j in range(3)),
        "curvature_Cech_cocycle": add(sub(curvature[1],curvature[0]),sub(curvature[2],curvature[1]),sub(curvature[0],curvature[2])) == (0,0,0,0),
        "total_curvature_zero_each_chart": all(sum(row) == 0 for row in curvature),
        "nontrivial_overlap_data": any(d01) and any(d12) and any(d20),
        "hostile_transition_breaks_cocycle": add(d01,d12,hostile20) != (0,0,0,0,0),
        "divergence_detects_hostile_defect": div(add(d01,d12,hostile20)) != (0,0,0,0),
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "theorem": "FiniteCechCurvatureTransgressionCocycle",
        "local_edge_currents": local,
        "overlap_transitions": (d01,d12,d20),
        "curvature_vectors": curvature,
        "law": "delta_01+delta_12+delta_20=0 and boundary commutes with delta",
        "scope": "three local current charts on one five-edge relation patch",
        "historical_work_replays": 0,
        "authority": "exact integral cochain calculation",
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)

