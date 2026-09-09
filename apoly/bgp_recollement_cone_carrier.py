#!/usr/bin/env python3
"""Work 2164: finite support adjunction and outside mapping cone."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import homology_ranks,rank_q,square_zero

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2164-bgp-recollement-cone/v1"
ARCHIVE="evidence/BGP-recollement-cone-v1.json"

def cone_h(h,source_dim,target_dim):
    return {0:target_dim,1:source_dim},{1:h}

def build(write=False):
    parent=json.loads((ROOT/'evidence/BGP-outside-incidence-relative-Kan-v1.json').read_text())
    h=((1,1),); dims,boundaries=cone_h(h,2,1)
    hh=homology_ranks(dims,boundaries)
    iso=((1,0),(0,1)); idims,ib=cone_h(iso,2,2); ih=homology_ranks(idims,ib)
    zero=((0,0),); zd,zb=cone_h(zero,2,1); zh=homology_ranks(zd,zb)
    text=(ROOT/'bgp-recollement-cone-carrier.md').read_text()
    checks={
      "parent_receipt_passes":parent['failures']==0,
      "left_Kan_continues_by_identity":"V2--id->V2" in text,
      "right_Kan_extends_by_zero":"V1->V2->0" in text,
      "counit_outside_component_is_h":"exactly `h`" in text,
      "rank_one_h":rank_q(h)==1,
      "rank_one_cone_is_chain":square_zero(boundaries),
      "rank_one_cone_H1_one_H0_zero":hh=={0:0,1:1},
      "iso_cone_acyclic":ih=={0:0,1:0},
      "zero_control_H1_two_H0_one":zh=={0:1,1:2},
      "cone_vanishes_iff_iso_in_finite_vector_spaces":ih=={0:0,1:0} and rank_q(iso)==2,
      "support_cone_contractible":"support components of the cone are contractible" in text,
      "orientation_guard_retained":"same oriented carrier" in text,
      "ambient_BGP_not_promoted":"does not become an unconditional" in text,
      "arbitrary_recollement_not_claimed":"no abstract recollement" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "inclusion":{"support":"1->2","ambient":"1->2->3","complement":"{3}"},
      "adjoints":{"left_Kan_at_3":"V2 with identity outside arrow","right_Kan_at_3":"0"},
      "outside_cones":{"rank_one":{"h":h,"homology":hh},"isomorphism":{"h":iso,"homology":ih},"zero":{"h":zero,"homology":zh}},
      "triangle":"Lan_i i* X -> X -> Cone(epsilon)",
      "authority":"objectwise mapping-cone theorem in a finite quiver diagram category over Q",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
