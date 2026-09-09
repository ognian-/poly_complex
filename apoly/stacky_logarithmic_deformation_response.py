#!/usr/bin/env python3
"""Work 2197: join root-stack inertia, cotangent and exceptional response."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2197-stacky-logarithmic-deformation-response/v1"
ARCHIVE="evidence/Stacky-logarithmic-deformation-response-v1.json"
PINS={
 'evidence/Exceptional-constructible-realization-v1.json':'43a219b676a41f19031cc5a9980c451c51e6542d55e57be915c6f4f67a423dce',
 'evidence/Root-stack-cotangent-inertia-v1.json':'65bae0654a1a151e80337308a5ef07018c444bc029250bb891e54cd5fa33e6d2',
 'evidence/Quotient-stack-tangent-complex-v1.json':'53ef3ae6ed0a4a818eb864b66858f438a73f3b270ac1ec2b9da04df671964575',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS}; root=R['evidence/Root-stack-cotangent-inertia-v1.json']['root_orders']['n6']
 exceptional=R['evidence/Exceptional-constructible-realization-v1.json']['realization']['homology']
 character_kernel_rank=root['split_character_count']-1
 bad=tuple(sorted(int(p) for p,v in root['mod_p'].items() if v['H0']))
 packet={'order':6,'integral_cone_torsion':root['smith'][0],'inertia':root['inertia'],
         'character_kernel_rank':character_kernel_rank,'bad_characteristic_tangent_primes':bad,
         'exceptional_H2_rank':exceptional['2'],'stack_only_H2_coefficient_rank':character_kernel_rank*exceptional['2']}
 text=(ROOT/'stacky-logarithmic-deformation-response.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'integral_torsion_six':packet['integral_cone_torsion']==6,
  'six_character_inertia':root['split_character_count']==6,
  'augmentation_kernel_rank_five':character_kernel_rank==5,
  'exceptional_H2_rank_one':packet['exceptional_H2_rank']==1,
  'stack_only_degree_two_rank_five':packet['stack_only_H2_coefficient_rank']==5,
  'bad_primes_two_three':bad==(2,3),
  'rational_normal_complex_acyclic':root['rational']['H_minus1']==root['rational']['H0']==0,
  'typed_receivers_not_collapsed':'not permission to collapse' in text,
  'broad_cohomology_equality_withheld':'No equality of K-theory' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'sixth_root_response':packet,
  'join_key':'root order/index six; receivers retain different variance and semantic type',
  'authority':'exact finite tensor-rank, Smith-support, tangent-rank and inertia-character synthesis',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
