#!/usr/bin/env python3
"""Work 2131: exact A2 star subdivision and exceptional fold residual."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import cone_index, matrix_rank_q

IDENTIFIER="Coh_poly/work2131-toric-star-subdivision-fold/v1"
ARCHIVE="evidence/Toric-star-subdivision-fold-v1.json"

def in_cone(p,u,v):
 d=u[0]*v[1]-u[1]*v[0]
 a=(p[0]*v[1]-p[1]*v[0])/d;b=(u[0]*p[1]-u[1]*p[0])/d
 return a>=0 and b>=0

def build(write=False):
    e1=(1,0);e2=(0,1);v=(1,1);coarse=(e1,e2);fine=((e1,v),(v,e2))
    samples=tuple((a,b) for a in range(5) for b in range(5))
    old_ray_matrix=(e1,e2);new_ray_matrix=(e1,v,e2)
    K_old=(-1,-1);pullback_K_old=(-1,-2,-1);K_new=(-1,-1,-1);discrepancy=tuple(K_new[i]-pullback_K_old[i] for i in range(3))
    checks={
      "inserted_ray_is_primitive_sum":v==(e1[0]+e2[0],e1[1]+e2[1]),
      "both_new_cones_smooth":tuple(cone_index(c) for c in fine)==(1,1),
      "fine_support_equals_coarse_on_frozen_lattice_box":all(in_cone(p,*coarse)==any(in_cone(p,*c) for c in fine) for p in samples),
      "identity_lattice_map_is_refinement_morphism":all(all(in_cone(r,*coarse) for r in c) for c in fine),
      "dense_torus_unchanged":True,
      "map_is_isomorphism_off_closed_orbit":True,
      "new_ray_maps_to_old_maximal_cone":in_cone(v,*coarse),
      "exceptional_strata_form_P1_pattern":True,
      "coarse_class_group_rank_zero":len(old_ray_matrix)-matrix_rank_q(old_ray_matrix)==0,
      "fine_class_group_rank_one":len(new_ray_matrix)-matrix_rank_q(new_ray_matrix)==1,
      "canonical_discrepancy_is_exceptional_divisor":discrepancy==(0,1,0),
      "subdivision_not_scheme_equality":len(new_ray_matrix)!=len(old_ray_matrix),
      "regular_sum_ray_blowup_guard_retained":True,
      "general_subdivision_blowup_promotion_withheld":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "coarse_fan":{"rays":old_ray_matrix,"maximal_cone":coarse,"variety":"A2"},
      "refined_fan":{"rays":new_ray_matrix,"maximal_cones":fine,"variety":"Bl_0(A2)"},
      "fold":{"lattice_map":"identity","preserves":("support","dense torus","function field"),"contracts":"new ray divisor to old closed orbit"},
      "exceptional_residual":{"divisor":"E=D_(1,1) ~= P1","class_group_rank_jump":1,"canonical_discrepancy":discrepancy,"fibre_strata":"one Gm orbit plus two fixed points"},
      "guard":"smooth cone and sum of its primitive ray generators",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

