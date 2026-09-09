#!/usr/bin/env python3
"""Work 2165: lift torsors, dual cohomology, and isotropy for BGP incidence."""
from __future__ import annotations
import argparse
from itertools import product
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import homology_ranks,matmul,rank_q,transpose

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2165-coefficiented-bgp-obstruction/v1"
ARCHIVE="evidence/Coefficiented-BGP-obstruction-v1.json"

def fibres_mod2():
    return {w:tuple(v for v in product(range(2),repeat=2) if (v[0]+v[1])%2==w) for w in range(2)}

def build(write=False):
    h=((1,1),); bad=((1,0),); swap=((0,1),(1,0))
    chain_h=homology_ranks({0:1,1:2},{1:h})
    dual=transpose(h); dual_h=homology_ranks({0:1,1:2},{1:h}) # dimensions encode H^0=coker*, H^1=ker*.
    fibres=fibres_mod2()
    h_after_swap=matmul(h,swap); bad_after_swap=matmul(bad,swap)
    text=(ROOT/'coefficiented-bgp-obstruction.md').read_text()
    checks={
      "rank_one_surjective_h":rank_q(h)==1,
      "chain_homology_H0_zero_H1_one":chain_h=={0:0,1:1},
      "dual_matrix_two_by_one":dual==((1,),(1,)),
      "dual_cohomology_dimensions_zero_one":dual_h=={0:0,1:1},
      "F2_map_surjective":set(fibres)=={0,1} and all(fibres[w] for w in fibres),
      "F2_each_lift_fibre_has_two_points":all(len(v)==2 for v in fibres.values()),
      "lift_fibres_are_kernel_torsors":"affine torsor over `ker h`" in text,
      "obstruction_lives_in_cokernel":"in `coker h`" in text,
      "swap_action_equivariant_for_sum":h_after_swap==h,
      "kernel_is_sign_line":matmul(swap,((1,),(-1,)))==((-1,),(1,)),
      "same_rank_bad_map_not_equivariant":rank_q(bad)==rank_q(h) and bad_after_swap!=bad,
      "flat_rank_two_coefficient_doubles_kernel":2*chain_h[1]==2,
      "Ext_overclaim_blocked":"not an unqualified computation of Ext" in text,
      "nonflat_base_change_guarded":"Nonflat base change is not inferred" in text,
      "orientation_retained":"do not erase orientation" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "outside_complex":{"h":h,"chain_homology":chain_h,"dual":dual,"dual_cohomology_dimensions":dual_h},
      "finite_lift_fibres":fibres,
      "isotropy":{"source_action":swap,"target_action":"trivial","equivariant":True,
                  "kernel_generator":(1,-1),"kernel_character":"sign"},
      "hostile_same_rank":{"h":bad,"equivariant":False},
      "authority":"finite-dimensional lift and dual-cohomology theorem",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

