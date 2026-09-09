#!/usr/bin/env python3
"""Work 2171: rectangular monomial response and support-stratum packets."""
from __future__ import annotations
import argparse
from itertools import combinations
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import rank_q,smith_factors

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2171-rectangular-exponent-response/v1"
ARCHIVE="evidence/Rectangular-exponent-response-v1.json"
A=((1,0,1),(0,1,1)); B=((2,0,2),(0,3,3))

def supports(n): return tuple(S for k in range(n+1) for S in combinations(range(n),k))
def stratum_packet(M,S):
    active=tuple(i for i,row in enumerate(M) if {j for j,x in enumerate(row) if x}<=set(S))
    restricted=tuple(tuple(M[i][j] for j in S) for i in active)
    r=rank_q(restricted)
    return {'support':S,'active_outputs':active,'matrix':restricted,'rank':r,
            'free_kernel_rank':len(S)-r,'free_target_cokernel_rank':len(active)-r,
            'smith':smith_factors(restricted)}

def build(write=False):
    pa=tuple(stratum_packet(A,S) for S in supports(3)); pb=tuple(stratum_packet(B,S) for S in supports(3))
    byA={x['support']:x for x in pa}; byB={x['support']:x for x in pb}
    kernel=(-1,-1,1)
    text=(ROOT/'rectangular-exponent-response.md').read_text()
    checks={
      "A_rank_two":rank_q(A)==2,
      "A_Smith_one_one":smith_factors(A)==(1,1),
      "B_rank_two":rank_q(B)==2,
      "B_Smith_one_six":smith_factors(B)==(1,6),
      "shared_integral_kernel_generator":all(sum(M[i][j]*kernel[j] for j in range(3))==0 for M in (A,B) for i in range(2)),
      "dense_free_kernel_rank_one":byA[(0,1,2)]['free_kernel_rank']==byB[(0,1,2)]['free_kernel_rank']==1,
      "A_complex_kernel_connected":all(s==1 for s in smith_factors(A)),
      "B_component_order_six":smith_factors(B)[-1]==6,
      "xz_boundary_factors_one_two":byA[(0,2)]['smith']==(1,) and byB[(0,2)]['smith']==(2,),
      "yz_boundary_factors_one_three":byA[(1,2)]['smith']==(1,) and byB[(1,2)]['smith']==(3,),
      "stratum_without_z_has_no_active_output":byA[(0,1)]['active_outputs']==(),
      "all_eight_support_strata_recorded":len(pa)==len(pb)==8,
      "general_kernel_cokernel_formula_declared":"Z^(m-r)" in text and "(C*)^(n-r)" in text,
      "dense_packet_nonconservative_on_boundary":"does not determine the whole boundary response" in text,
      "ordinary_Jacobian_deferred":"ordinary boundary Jacobians" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "general_formula":{"lattice_kernel_rank":"n-r","lattice_cokernel":"Z^(m-r)+torsion(Smith)",
                         "complex_kernel":"(C*)^(n-r) times finite Smith group"},
      "A":{"matrix":A,"rank":rank_q(A),"smith":smith_factors(A),"kernel_generator":kernel,"strata":pa},
      "B":{"matrix":B,"rank":rank_q(B),"smith":smith_factors(B),"kernel_generator":kernel,"strata":pb},
      "authority":"integer Smith theory and support-wise monomial torus restrictions",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

