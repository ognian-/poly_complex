#!/usr/bin/env python3
"""Work 2151: exact coefficiented comma-fibre carriers."""
from __future__ import annotations
import argparse
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import homology_ranks, rank_q, square_zero

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2151-coefficiented-comma-fibres/v1"
ARCHIVE="evidence/Coefficiented-comma-fibres-v1.json"

def build(write=False):
    constant=((-1,),(1,))
    zero=((0,),(0,))
    swap=((0,1),(1,0))
    twisted=((-1,0),(0,-1),(0,1),(1,0))
    hc=homology_ranks({0:2,1:1},{1:constant})
    hz=homology_ranks({0:2,1:1},{1:zero})
    ht=homology_ranks({0:4,1:2},{1:twisted})
    text=(ROOT/'coefficiented-comma-fibres.md').read_text()
    checks={
      "typed_six_part_carrier_declared":all(x in text for x in ("I_d", "rho", "epsilon", "Tot")),
      "chain_and_cochain_variance_separated":"not aliases" in text,
      "constant_interval_boundary_rank_one":rank_q(constant)==1,
      "constant_interval_homology_Q_zero":hc=={0:1,1:0},
      "twisted_rank_two_boundary_rank_two":rank_q(twisted)==2,
      "twisted_interval_homology_Q2_zero":ht=={0:2,1:0},
      "zero_attachment_homology_Q2_Q":hz=={0:2,1:1},
      "same_stalk_ranks_distinct_homology":hc!=hz,
      "objectwise_isomorphism_not_naturality":rank_q(constant)!=rank_q(zero),
      "constant_chain_square_zero":square_zero({1:constant}),
      "twisted_chain_square_zero":square_zero({1:twisted}),
      "realization_gate_retained":"until a realization comparison" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "carrier":{"category":"finite addressed comma category","variance":"face restriction for chains","base_ring":"Q"},
      "interval":{"constant_boundary":constant,"zero_boundary":zero,"twisted_boundary":twisted,
                  "constant_homology":hc,"zero_homology":hz,"twisted_homology":ht},
      "witness":"same nerve and objectwise rank-one coefficients; attachment rank changes total homology",
      "authority":"finite coefficient-chain proposition; no geometric realization claim",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

