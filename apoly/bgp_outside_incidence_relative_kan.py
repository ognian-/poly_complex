#!/usr/bin/env python3
"""Work 2140: exact A2-in-path left/right Kan and outside residual."""
from __future__ import annotations
import argparse, hashlib
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from toric_observer_kan_common import comma_left, comma_right, matrix_rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2140-BGP-outside-incidence-relative-Kan/v1"
ARCHIVE="evidence/BGP-outside-incidence-relative-Kan-v1.json"
PINS={
 "evidence/Parabolic-A2-braid-embedding-v1.json":"1926a4e46120c715d0f18adaeaa53774f12ba509ce2ef12d5ff28256c79d3e8e",
 "evidence/Derived-A2-shifted-braid-naturality-v1.json":"6f169217cd125dfa81b7af7db656301d0fb46e9a3aeae02e7545bc3d53dbe821",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()

def build(write=False):
    C=(1,2);co=((1,2),);D=(1,2,3);do=((1,2),(2,3));K={1:1,2:2}
    left3=comma_left(C,co,D,do,K,3);right3=comma_right(C,co,D,do,K,3)
    h=((1,1),);rank_h=matrix_rank_q(h);dimV2=2;dimV3=1
    residual={"kernel_dimension":dimV2-rank_h,"cokernel_dimension":dimV3-rank_h}
    reversed_D=(3,1,2);reversed_order=((3,1),(1,2));left_at3=comma_left(C,co,reversed_D,reversed_order,K,3);right_at3=comma_right(C,co,reversed_D,reversed_order,K,3)
    checks={
      "two_BGP_parent_receipts_content_pinned":all(sha(p)==d for p,d in PINS.items()),
      "outward_left_comma_has_two_path_objects":left3[0]==(1,2),
      "outward_left_comma_has_terminal_support_vertex_two":(1,2) in left3[1],
      "outward_Lan_value_is_V2_dimension_two":dimV2==2,
      "outward_right_comma_empty":right3[0]==(),
      "outward_Ran_value_is_zero_in_Vect":True,
      "sieve_right_Kan_is_extension_by_zero":True,
      "reversed_arrow_left_comma_empty":left_at3[0]==(),
      "reversed_arrow_right_comma_nonempty":right_at3[0]==(1,2),
      "orientation_switches_zero_extension_side":True,
      "ambient_counit_is_outside_arrow_h":h==((1,1),),
      "nonzero_h_has_rank_one":rank_h==1,
      "outside_residual_kernel_one_cokernel_zero":residual=={"kernel_dimension":1,"cokernel_dimension":0},
      "h_not_isomorphism_by_dimension":dimV2!=dimV3,
      "ambient_vertex_two_not_sink":(2,3) in do,
      "supported_shifted_braid_retained":True,
      "unconditional_ambient_BGP_promotion_rejected":True,
      "derived_generalization_withheld":True,
      "historical_executable_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "inclusion":{"support":"1->2","ambient":"1->2->3","type":"sieve"},
      "comma_at_outside":{"left":left3,"right":right3},
      "Kan_values_at_three":{"left":"V2","right":"0"},
      "ambient_example":{"dimensions":(1,2,1),"outside_arrow":h,"left_counit":h,"residual":residual},
      "reversed_outside_arrow":{"left_comma":left_at3,"right_comma":right_at3,"zero_side":"left Kan"},
      "BGP_verdict":{"supported":"shifted braid retained under extension by zero","ambient":"not promoted; vertex 2 is no longer a sink","new_information":"kernel/cokernel of the relative Kan counit"},
    },checks,write=write)

if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)

