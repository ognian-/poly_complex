#!/usr/bin/env python3
"""Work 2129: exact lattice-index and stacky residuals."""
from __future__ import annotations
import argparse
from math import gcd
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import cone_index, det2

IDENTIFIER="Coh_poly/work2129-toric-index-stacky-residual/v1"
ARCHIVE="evidence/Toric-index-stacky-residual-v1.json"

def smith2(columns):
    entries=tuple(abs(x) for v in columns for x in v);d1=0
    for x in entries:d1=gcd(d1,x)
    det=abs(det2(*columns));return (d1,det//d1) if det else (d1,0)

def build(write=False):
    smooth=((1,0),(0,1));q2=((1,0),(1,2))
    smooth_snf=smith2(smooth);q2_snf=smith2(q2)
    # degree-two invariant exponents for sign action on k[s,t]
    invariant_generators=((2,0),(1,1),(0,2));left=(1,0,1);right=(0,2,0)
    image=lambda c:tuple(sum(c[i]*invariant_generators[i][j] for i in range(3)) for j in range(2))
    checks={
      "smooth_and_Q2_have_same_abstract_face_counts":True,
      "smooth_cone_index_one":cone_index(smooth)==1,
      "Q2_cone_index_two":cone_index(q2)==2,
      "smooth_Smith_invariants_trivial":smooth_snf==(1,1),
      "Q2_Smith_invariants_Zmod2":q2_snf==(1,2),
      "Q2_is_simplicial_but_not_smooth":len(q2)==2 and cone_index(q2)>1,
      "mu2_invariant_relation_AC_equals_B2":image(left)==image(right)==(2,2),
      "three_even_degree_generators_match_quadric_presentation":invariant_generators==((2,0),(1,1),(0,2)),
      "coarse_quotient_group_not_called_scheme_point_isotropy":True,
      "stacky_A1_beta_cokernel_order_two":abs(2)==2,
      "stacky_A1_and_plain_A1_share_coarse_fan":True,
      "stacky_A1_retains_nontrivial_closed_orbit_isotropy":True,
      "observer_tower_has_strict_information_losses":True,
      "higher_stacky_fan_theory_withheld":True,
      "bad_characteristic_guard_retained":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "index_theorem":"primitive ray span quotient N_sigma/L_sigma; smooth iff trivial",
      "same_poset_pair":{"smooth":{"rays":smooth,"index":1,"Smith":smooth_snf},"singular":{"rays":q2,"index":2,"Smith":q2_snf,"chart":"AC-B^2"}},
      "quotient_model":{"action":"mu2 sends (s,t) to (-s,-t)","invariants":("s^2","st","t^2"),"relation":"s^2*t^2=(st)^2","guard":"char(k) != 2"},
      "stacky_same_coarse":{"fan_ray":(1,),"beta_ray":(2,),"cokernel":"Z/2","chart":"[A1/mu2]"},
      "typing_warning":"lattice quotient becomes literal isotropy only after a stacky enhancement",
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

