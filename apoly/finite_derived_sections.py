#!/usr/bin/env python3
"""Work 2186: finite derived sections and cosheaf chains."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import cohomology_ranks, homology_ranks, matmul, rank_mod, rank_q, transpose

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2186-finite-derived-sections/v1"
ARCHIVE="evidence/Finite-derived-sections-v1.json"
PINS={
 'evidence/Nonlinear-coefficiented-descent-source-freeze-v1.json':'fd36cffe43b7a63d6e43aded5fd6977beb3547cb63dea0034d7fbab72aff7260',
 'evidence/Finite-constructible-coefficients-v1.json':'b21ae554345da10b551ab7b5da347671697daad5ff00c13b18bc6e86b9fee889',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def total(a):
 d0=((-1,1),(a,0),(0,a));d1=((-a,-1,1),)
 return {0:2,1:3,2:1},{0:d0,1:d1}
def natural_iso(A,B,p=3):
 return tuple((x,y,z) for x,y,z in itertools.product(range(1,p),repeat=3)
              if (z*A[0]-B[0]*x)%p==0 and (z*A[1]-B[1]*y)%p==0)
def build(write=False):
 receipts=[json.loads((ROOT/p).read_text()) for p in PINS]
 d0dims,d0maps=total(0);d1dims,d1maps=total(1)
 h0=cohomology_ranks(d0dims,d0maps);h1=cohomology_ranks(d1dims,d1maps)
 chain_boundaries={2:transpose(d0maps[1]),1:transpose(d0maps[0])}
 chain=homology_ranks({0:2,1:3,2:1},chain_boundaries)
 K=(1,1);S=(1,0)
 KH=cohomology_ranks({0:2,1:1},{0:((-1,1),)})
 SH=cohomology_ranks({0:2,1:1},{0:((-1,0),)})
 text=(ROOT/'finite-derived-sections.md').read_text()
 checks={
  'two_inputs_content_pinned_and_passing':all(sha(p)==d and r['failures']==0 for (p,d),r in zip(PINS.items(),receipts)),
  'signed_total_dimensions_2_3_1':tuple(d0dims.values())==(2,3,1),
  'zero_internal_total_square_zero':matmul(d0maps[1],d0maps[0])==((0,0),),
  'identity_internal_total_square_zero':matmul(d1maps[1],d1maps[0])==((0,0),),
  'identity_internal_total_acyclic':h1=={0:0,1:0,2:0},
  'zero_internal_cohomology_1_1_0':h0=={0:1,1:1,2:0},
  'cosheaf_transpose_has_same_rank_profile':chain=={0:1,1:1,2:0},
  'constant_interval_cohomology_1_0':KH=={0:1,1:0},
  'half_open_interval_cohomology_1_0':SH=={0:1,1:0},
  'constant_and_half_open_not_naturally_isomorphic':natural_iso(K,S)==(),
  'equal_derived_sections_not_diagram_equivalence':KH==SH and K!=S,
  'row_column_Euler_agree':sum((-1)**i*d0dims[i] for i in d0dims)==sum((-1)**i*h0[i] for i in h0),
  'variance_retained':'continues to distinguish' in text,
  'spectral_collapse_not_assumed':'does not assert spectral-sequence' in text and 'collapse without inspecting' in text,
  'unbounded_and_exit_realization_withheld':'not an\nunbounded' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'constant_interval_double_complex':{'a0':{'differentials':d0maps,'cohomology':h0},
                                      'a1':{'differentials':d1maps,'cohomology':h1}},
  'cosheaf_transpose_control':{'boundaries':chain_boundaries,'homology':chain},
  'same_global_cohomology_control':{'constant':K,'half_open':S,'cohomology':KH,'F3_isomorphisms':natural_iso(K,S)},
  'authority':'exact bounded finite derived-section and variance-reversed chain computations',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
