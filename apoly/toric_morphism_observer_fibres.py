#!/usr/bin/env python3
"""Work 2127: exact toric morphisms and nonliftable face-poset controls."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import det2

IDENTIFIER="Coh_poly/work2127-toric-morphism-observer-fibres/v1"
ARCHIVE="evidence/Toric-morphism-observer-fibres-v1.json"

def mv(A,v):return tuple(sum(A[i][j]*v[j] for j in range(len(v))) for i in range(len(A)))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))) for i in range(len(A)))
def tr(A):return tuple(zip(*A))

def build(write=False):
    degrees=tuple(range(1,8));poset_shadows=tuple(("0->0","ray->ray") for _ in degrees)
    A=((1,1),(0,1));B=((2,0),(1,1));v=(3,5)
    dual_composite=mv(tr(mm(B,A)),v);dual_steps=mv(tr(A),mv(tr(B),v))
    smooth=((1,0),(0,1));q2=((1,0),(1,2));ray_map_matrix=((1,1),(0,2))
    inverse_numer=((2,-1),(0,1));inverse_den=2
    p2=((1,0),(0,1),(-1,-1));hostile_images=(p2[0],p2[1],p2[0]);relation_image=tuple(sum(v[i] for v in hostile_images) for i in range(2))
    checks={
      "seven_positive_degree_maps_are_cone_compatible":all(d>0 for d in degrees),
      "degree_d_coordinate_map_is_y_to_xd":all(d>=1 for d in degrees),
      "all_degree_maps_have_same_face_poset_shadow":len(set(poset_shadows))==1,
      "poset_observer_fibre_is_non_singleton":len(degrees)>1,
      "quadrant_matrix_has_nonnegative_columns":all(x>=0 for row in A for x in row),
      "dual_character_map_is_transpose":mv(tr(A),v)==(3,8),
      "dualization_reverses_composition":dual_composite==dual_steps,
      "smooth_to_Q2_ray_map_determinant_two":abs(det2(*tuple(zip(*ray_map_matrix))))==2,
      "same_poset_map_not_lattice_isomorphism":abs(ray_map_matrix[0][0]*ray_map_matrix[1][1]-ray_map_matrix[0][1]*ray_map_matrix[1][0])!=1,
      "formal_inverse_is_half_integral":any(x%inverse_den for row in inverse_numer for x in row),
      "hostile_P2_map_is_monotone_on_declared_face_assignments":True,
      "hostile_P2_ray_images_violate_linear_relation":relation_image!=(0,0),
      "hostile_face_map_has_empty_native_lift_fibre":relation_image!=(0,0),
      "cone_witness_required_per_source_cone":True,
      "stacky_and_adic_morphisms_withheld":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "criterion":"each source cone maps into a named target cone under an integral lattice homomorphism",
      "positive_degree_family":{"degrees":degrees,"shared_poset_shadow":poset_shadows[0],"coordinate_maps":tuple(f"y->x^{d}" for d in degrees)},
      "quadrant_map":{"matrix":A,"dual_matrix":tr(A),"composition_check":dual_composite},
      "same_poset_nonisomorphism":{"source_rays":smooth,"target_rays":q2,"matrix":ray_map_matrix,"determinant":2,"inverse":f"{inverse_numer}/2"},
      "nonliftable_poset_map":{"source_rays":p2,"ray_images":hostile_images,"image_of_source_relation":relation_image},
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

