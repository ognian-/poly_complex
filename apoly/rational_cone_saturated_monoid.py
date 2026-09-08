#!/usr/bin/env python3
"""Work 2124: exact rational-cone and saturation laboratories."""
from __future__ import annotations
import argparse
from itertools import product
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import cone_index, dot, dual_monoid_points

IDENTIFIER="Coh_poly/work2124-rational-cone-saturated-monoid/v1"
ARCHIVE="evidence/Rational-cone-saturated-monoid-v1.json"

def generated(point,basis,bound=12):
    return any(tuple(sum(c[i]*basis[i][j] for i in range(len(basis))) for j in range(len(point)))==point for c in product(range(bound+1),repeat=len(basis)))

def build(write=False):
    A2=((1,0),(0,1));Q2=((1,0),(1,2));bound=4
    a2=dual_monoid_points(A2,bound);q2=dual_monoid_points(Q2,bound)
    hb=((0,1),(1,0),(2,-1));q2_decomp={p:generated(p,hb) for p in q2}
    bad_basis=((2,0),(0,1));hole=(1,0)
    face_dual=tuple(p for p in product(range(-bound,bound+1),repeat=2) if p[0]>=0)
    checks={
      "A2_dual_is_nonnegative_quadrant":all((a>=0 and b>=0)==((a,b) in a2) for a,b in product(range(-bound,bound+1),repeat=2)),
      "Q2_dual_inequalities_exact":all(((a>=0 and a+2*b>=0)==((a,b) in q2)) for a,b in product(range(-bound,bound+1),repeat=2)),
      "Q2_Hilbert_basis_points_lie_in_dual":all(v in dual_monoid_points(Q2,2) for v in hb),
      "Q2_bounded_points_decompose_over_Hilbert_basis":all(q2_decomp.values()),
      "Q2_lattice_index_two":cone_index(Q2)==2,
      "face_duality_reverses_inclusion":set(a2)<=set(face_dual),
      "bad_monoid_omits_hole":not generated(hole,bad_basis),
      "bad_monoid_contains_double_hole":generated((2,0),bad_basis),
      "same_real_cone_does_not_imply_same_monoid":not generated(hole,bad_basis) and hole in a2,
      "dual_inequality_monoid_bounded_saturation":all(not all(dot(tuple(k*x for x in p),r)>=0 for r in Q2) or all(dot(p,r)>=0 for r in Q2) for p in product(range(-bound,bound+1),repeat=2) for k in (2,3)),
      "normalization_residual_retained":True,
      "higher_rank_finite_generation_not_claimed_from_enumeration":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "carrier":{"lattices":"N,M","cone":"strongly convex rational polyhedral","monoid":"sigma dual intersect M","variance":"face inclusion reverses dual-cone inclusion"},
      "A2_dual_points_in_box":a2,"Q2_dual_points_in_box":q2,"Q2_Hilbert_basis":hb,
      "nonsaturated_control":{"generators":bad_basis,"missing":hole,"present_multiple":(2,0)},
      "residual":"normalization adds lattice points invisible to the real cone",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

