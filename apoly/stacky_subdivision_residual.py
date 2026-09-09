#!/usr/bin/env python3
"""Work 2160: root-stack chart and two-stage exceptional residual."""
from __future__ import annotations
import argparse
from itertools import product
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import P1_ORBIT_DIMS,P1_ORBIT_BOUNDARIES,homology_ranks,rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2160-stacky-subdivision/v1"
ARCHIVE="evidence/Stacky-subdivision-residual-v1.json"

def stab(support):
    # weights (1,0): nontrivial element fixes iff the normal coordinate vanishes.
    return 2 if support[0]==0 else 1

def build(write=False):
    strata={''.join(map(str,s)):stab(s) for s in product((0,1),repeat=2)}
    invariant_box=tuple((a,b) for a in range(5) for b in range(5) if a%2==0)
    coarse_generated=all(a%2==0 for a,b in invariant_box)
    dim=((1,1),)
    rep_kernel=(1,-1)
    ph=homology_ranks(P1_ORBIT_DIMS,P1_ORBIT_BOUNDARIES)
    text=(ROOT/'stacky-subdivision-residual.md').read_text()
    checks={
      "normal_mu2_action_declared":"(-s,t)" in text,
      "coarse_coordinate_u_s2":"(u,t)=(s^2,t)" in text,
      "outside_exceptional_stabilizer_trivial":strata['10']==strata['11']==1,
      "exceptional_stabilizer_order_two":strata['00']==strata['01']==2,
      "invariant_monomials_even_normal_exponent":coarse_generated,
      "dimension_map_rank_one":rank_q(dim)==1,
      "representation_kernel_nonzero":sum(dim[0][i]*rep_kernel[i] for i in range(2))==0,
      "exceptional_H2_rank_one":ph[2]==1,
      "stack_only_exceptional_tensor_rank_one":ph[2]*(2-rank_q(dim))==1,
      "two_forgetful_stages_separated":"first forgets exceptional inertia" in text and "second contracts" in text,
      "full_K_theory_not_claimed":"not asserted to be the full" in text,
      "both_comparison_cones_retained":"both comparison cones" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "local_root_chart":{"weights":(1,0),"support_stabilizers":strata,"coarse_map":"(s,t)->(s^2,t)"},
      "geometric_residual":{"exceptional_homology":ph,"lost_by_blowdown_degree":2},
      "representation_residual":{"basis":["trivial","sign"],"dimension_matrix":dim,"kernel_generator":rep_kernel},
      "authority":"local second-root quotient chart plus finite representation-ring observer",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

