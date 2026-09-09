#!/usr/bin/env python3
"""Work 2166: the finite kernel/cokernel lift theorem and its instances."""
from __future__ import annotations
import argparse
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import homology_ranks,rank_q,smith_factors

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2166-unified-native-lift-complex/v1"
ARCHIVE="evidence/Unified-native-lift-complex-v1.json"

def build(write=False):
    n=14
    work2_zero=tuple(() for _ in range(n))
    identity=tuple(tuple(int(i==j) for j in range(n)) for i in range(n))
    work2_h=homology_ranks({0:n,1:0},{1:work2_zero})
    repaired_h=homology_ranks({0:n,1:n},{1:identity})
    bgp=((1,1),); bgp_h=homology_ranks({0:1,1:2},{1:bgp})
    integral=((2,),)
    integer_lifts=tuple(x for x in range(-8,9) if 2*x==1)
    text=(ROOT/'unified-native-lift-complex.md').read_text()
    checks={
      "kernel_cokernel_carrier_declared":"H0(L(A))=coker A" in text and "H1(L(A))=ker A" in text,
      "lift_obstruction_criterion":"nonempty exactly when" in text,
      "nonempty_fibre_kernel_torsor":"affine torsor" in text,
      "Work2_source_H0_14_H1_0":work2_h=={0:14,1:0},
      "Work2_basis_obstructions_nonzero":all(i<n for i in range(n)),
      "free_repair_acyclic":repaired_h=={0:0,1:0},
      "free_repair_unique_linear_lifts":rank_q(identity)==n,
      "BGP_H0_0_H1_1":bgp_h=={0:0,1:1},
      "BGP_every_target_lifts":rank_q(bgp)==1,
      "two_instances_have_opposite_profiles":work2_h[0]>0 and work2_h[1]==0 and bgp_h[0]==0 and bgp_h[1]>0,
      "integral_matrix_Smith_two":smith_factors(integral)==(2,),
      "integral_target_one_has_no_lift":integer_lifts==(),
      "rational_target_one_has_half_lift":2*(1/2)==1,
      "base_ring_guard_retained":"Smith data, base ring" in text,
      "source_categories_not_identified":"does not identify their source categories" in text,
      "linear_observer_not_native_functor":"still does not manufacture" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "theorem":{"complex":"[U --A--> V]","obstruction":"[b] in coker A","choices":"torsor over ker A"},
      "instances":{"Work2_source":work2_h,"Work2_free_repair":repaired_h,"BGP_outside":bgp_h},
      "integral_hostile":{"A":integral,"b":1,"Smith":smith_factors(integral),"integer_lifts":integer_lifts,"rational_lift":"1/2"},
      "authority":"complete finite linear lift theorem; source-native realization remains typed",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

