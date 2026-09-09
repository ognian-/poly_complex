#!/usr/bin/env python3
"""Work 2156: mapping-cone residual of the exceptional comparison."""
from __future__ import annotations
import argparse
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import (
 V_BOUNDARIES,P1_ORBIT_BOUNDARIES,homology_ranks,square_zero,
)

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2156-coefficiented-residual-packet/v1"
ARCHIVE="evidence/Coefficiented-residual-packet-v1.json"

def build(write=False):
    q0=((0,0),(1,0),(0,1)); q1=((1,),(-1,))
    cone={
      3:((0,),),
      2:((1,),(-1,),(-1,),(1,)),
      1:tuple(tuple(row) for row in (
          (-1,-1,0,0),
          (1,0,1,0),
          (0,1,0,1),
      )),
    }
    dims={0:3,1:4,2:1,3:1}
    hc=homology_ranks(dims,cone)
    text=(ROOT/'coefficiented-residual-packet.md').read_text()
    checks={
      "six_packet_coordinates_declared":all(x in text for x in ("address", "coefficient diagram", "isotropy action", "H(N)", "H(C)", "Cone(q)")),
      "cone_dimensions_three_four_one_one":dims=={0:3,1:4,2:1,3:1},
      "cone_square_zero":square_zero(cone),
      "cone_only_H3":hc=={0:0,1:0,2:0,3:1},
      "lost_H2_is_suspended":hc[3]==1,
      "comparison_not_quasi_isomorphism":any(hc.values()),
      "acyclic_cone_criterion_frozen":"Cone(q)" in text and "quasi-isomorphism" in text and "only if" in text,
      "quasi_iso_not_homotopy_witness":"does not upgrade" in text,
      "claim_implications_one_way":"one-way" in text,
      "stalk_rank_below_tower":"stalk ranks lie below" in text,
      "append_only_interface":"append-only interface" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "packet_schema":["address","coefficient_diagram","isotropy_action","bare_homology","coefficiented_homology","comparison_cone"],
      "exceptional_comparison":{"q0":q0,"q1":q1,"cone_dims":dims,"cone_boundaries":cone,"cone_homology":hc},
      "zero_criterion":"bounded finite complexes over a field: Cone(q) acyclic iff q quasi-isomorphism",
      "authority":"finite rational mapping-cone residual",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
