#!/usr/bin/env python3
"""Work 2204: join rectangular Smith/Fitting rank strata to Tor."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import homology_ranks,matmul,rank_mod,smith_determinantal_divisors

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2204-rectangular-prime-Tor-Fitting-strata/v1"
ARCHIVE="evidence/Rectangular-prime-Tor-Fitting-strata-v1.json"
PINS={
 'evidence/Derived-base-change-Tor-residual-v1.json':'16f0e512870adb83b8f25dab4678b59d073818fb75d0b862e55dca9af3c6b6ee',
 'evidence/Derived-Fubini-spectral-laboratory-v1.json':'f78982eca658cddde6d1e27998c1f9307f042be781762060803dbc9014b42153',
 'evidence/Rectangular-exponent-response-v1.json':'3b7884c2234ddea238ab5027207f105c72f4a1f5eb6679635fd4c86d4e43fa82',
}
B=((2,0,2),(0,3,3));V=((-1,),(-1,),(1,))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def detcols(i,j):return B[0][i]*B[1][j]-B[0][j]*B[1][i]
def fibre(p):
 rb=rank_mod(B,p);rv=rank_mod(V,p);h=homology_ranks({0:2,1:3,2:1},{1:B,2:V},lambda A:rank_mod(A,p))
 return {'rank_B':rb,'rank_v':rv,'raw_kernel_B':3-rb,'homology':h}
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};fibres={p:fibre(p) for p in (2,3,5,7)};minors=tuple(detcols(i,j) for i in range(3) for j in range(i+1,3))
 text=(ROOT/'rectangular-prime-tor-fitting-strata.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'B_times_syzygy_zero':matmul(B,V)==((0,),(0,)),
  'smith_factors_one_six':smith_determinantal_divisors(B)==(1,6),
  'maximal_minors_plus_minus_six':tuple(sorted(map(abs,minors)))==(6,6,6),
  'bad_prime_rank_drop_two_three':tuple(p for p,x in fibres.items() if x['rank_B']==1)==(2,3),
  'syzygy_stays_injective':all(x['rank_v']==1 for x in fibres.values()),
  'bad_prime_H0_H1_one':all(fibres[p]['homology']=={0:1,1:1,2:0} for p in (2,3)),
  'good_prime_acyclic':all(fibres[p]['homology']=={0:0,1:0,2:0} for p in (5,7)),
  'raw_kernel_grows_by_one':all(fibres[p]['raw_kernel_B']==2 for p in (2,3)) and all(fibres[p]['raw_kernel_B']==1 for p in (5,7)),
  'extra_kernel_equals_Tor_rank':all(fibres[p]['raw_kernel_B']-1==fibres[p]['homology'][1] for p in fibres),
  'arbitrary_Tor_reconstruction_withheld':'does not by itself reconstruct arbitrary' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'resolution':{'d2':V,'d1':B,'smith':smith_determinantal_divisors(B),'maximal_minors':minors,'cokernel':'Z/6'},
  'prime_fibres':fibres,
  'theorem':'for this primitive rectangular resolution, the rank-jump excess kernel is Tor_1 and is supported on the maximal Fitting locus',
  'authority':'exact integral and finite-field rectangular resolution, Fitting, and Tor computation',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
