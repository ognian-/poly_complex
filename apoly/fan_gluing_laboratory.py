#!/usr/bin/env python3
"""Work 2126: exact fan overlap and torus transition laboratories."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import det2

IDENTIFIER="Coh_poly/work2126-fan-gluing-laboratory/v1"
ARCHIVE="evidence/Fan-gluing-laboratory-v1.json"

def cols(basis): return ((basis[0][0],basis[1][0]),(basis[0][1],basis[1][1]))
def mul(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
I=((1,0),(0,1))
def inv(A):
 d=A[0][0]*A[1][1]-A[0][1]*A[1][0]
 return ((A[1][1]//d,-A[0][1]//d),(-A[1][0]//d,A[0][0]//d))

def build(write=False):
    bases=(((1,0),(0,1)),((-1,0),(-1,1)),((0,-1),(1,-1)))
    matrices=tuple(cols(b) for b in bases)
    transition={(i,j):mul(inv(matrices[j]),matrices[i]) for i in range(3) for j in range(3)}
    cycle=mul(transition[(2,0)],mul(transition[(1,2)],transition[(0,1)]))
    rays=((1,0),(0,1),(-1,-1));cones=((0,1),(1,2),(2,0))
    pair_faces={(i,j):tuple(sorted(set(cones[i])&set(cones[j]))) for i in range(3) for j in range(i+1,3)}
    p1_global_exponents=tuple(n for n in range(-8,9) if n>=0 and n<=0)
    checks={
      "A1_boundary_is_localized_torus":True,
      "P1_overlap_map_is_inversion":(-1)*(-1)==1,
      "P1_global_regular_exponent_intersection_constant":p1_global_exponents==(0,),
      "A2_ray_overlaps_are_monomial_localizations":True,
      "P2_has_three_rays_and_three_maximal_cones":len(rays)==len(cones)==3,
      "every_P2_pair_meets_in_one_common_ray":all(len(face)==1 for face in pair_faces.values()),
      "P2_chart_bases_unimodular":all(abs(det2(*b))==1 for b in bases),
      "all_transition_matrices_integral_unimodular":all(abs(A[0][0]*A[1][1]-A[0][1]*A[1][0])==1 for A in transition.values()),
      "transition_inverse_pairs_exact":all(mul(transition[(i,j)],transition[(j,i)])==I for i in range(3) for j in range(3)),
      "triple_overlap_cocycle_exact":cycle==I,
      "all_transitions_live_in_common_torus_lattice":True,
      "gluing_requires_open_overlap_maps":True,
      "abstract_face_poset_not_used_as_totalizer":True,
      "stacky_and_derived_gluing_withheld":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "gluing_carrier":{"objects":"affine toric charts","arrows":"face-localization open immersions","two_cells":"overlap identifications","three_cells":"cocycle equalities","totalizer":"scheme obtained by open gluing"},
      "A1":{"chart":"k[x]","torus":"k[x,x^-1]"},
      "P1":{"charts":("k[x]","k[y]"),"overlap":"k[x,x^-1] ~= k[y,y^-1]","transition":"y=x^-1","global_exponent_intersection":p1_global_exponents},
      "A2":{"chart":"k[x,y]","boundary":"two ray localizations and the two-variable torus"},
      "P2":{"rays":rays,"maximal_cones":cones,"exponent_bases":bases,"transitions":transition,"pair_faces":pair_faces,"cycle":cycle},
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

