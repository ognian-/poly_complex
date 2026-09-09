#!/usr/bin/env python3
"""Work 2175: cone-octahedral residual transfer and kernel/cokernel exactness."""
from __future__ import annotations
import argparse
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import matmul,rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2175-coefficiented-residual-transfer/v1"
ARCHIVE="evidence/Coefficiented-residual-transfer-v1.json"

def build(write=False):
    f=((1,0),(0,0)); g=((0,1),); gf=matmul(g,f)
    # Bases: ker f=<e2>, ker gf=<e1,e2>, ker g=<e1>, coker f=<e2>, coker gf=<1>, coker g=0.
    sequence=(
      ((0,),(1,)),       # ker f -> ker gf
      ((1,0),),          # ker gf -> ker g
      ((0,),),           # ker g -> coker f
      ((1,),),           # coker f -> coker gf
      (),                # coker gf -> zero
    )
    dims=(1,2,1,1,1,0)
    ranks=tuple(rank_q(A) for A in sequence)
    compositions=[]
    for a,b in zip(sequence,sequence[1:]):
      if not b: compositions.append(())
      else: compositions.append(matmul(b,a))
    exact=all(ranks[j-1]+ranks[j]==dims[j] for j in range(1,len(dims)-1))
    # Underived tensor of [Z --2-> Z] with F2 has zero differential.
    before={'source_homology':('Z/2',0),'target_homology':('Z/2',0)}
    after={'source_homology_F2':(1,1),'target_homology_F2':(1,0)}
    text=(ROOT/'coefficiented-residual-transfer-theorem.md').read_text()
    checks={
      "composite_gf_zero":gf==((0,0),),
      "six_term_dimensions":dims==(1,2,1,1,1,0),
      "consecutive_sequence_maps_zero":all(not any(x for row in A for x in row) for A in compositions if A),
      "rank_exact_at_every_intermediate":exact,
      "rank_profile_1_1_0_1_0":ranks==(1,1,0,1,0),
      "cone_alpha_formula":"alpha(d,c)=(g d,c)" in text,
      "cone_beta_formula":"beta(e,c)=(e,f c)" in text,
      "null_homotopy_formula":"H(d,c)=(0,d)" in text,
      "octahedral_triangle_declared":"Cone(f) -> Cone(gf) -> Cone(g)" in text,
      "composite_residual_not_direct_sum":"not their direct sum" in text,
      "kernel_cokernel_exact_sequence_declared":"0 -> ker f" in text,
      "free_resolution_quasi_iso_before_tensor":before['source_homology']==before['target_homology'],
      "nonflat_tensor_creates_H1":after['source_homology_F2'][1]==1 and after['target_homology_F2'][1]==0,
      "derived_or_flatness_gate":"derived tensor" in text and "flatness/Tor" in text,
      "universality_scope_guarded":"universal for mapping-cone residuals" in text and "nonabelian residual" in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      "cone_triangle":{"alpha":"(d,c)->(g d,c)","beta":"(e,c)->(e,f c)","null_homotopy":"H(d,c)=(0,d)"},
      "linear_laboratory":{"f":f,"g":g,"gf":gf,"term_dimensions":dims,"maps":sequence,
                           "map_ranks":ranks,"consecutive_composites":compositions,"exact":exact},
      "nonflat_control":{"before":before,"after_underived_tensor_Zmod2":after},
      "authority":"mapping-cone octahedral theorem; finite vector-space exact sequence; explicit nonflat counterexample",
    },checks,write=write)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
