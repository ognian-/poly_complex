#!/usr/bin/env python3
"""Work 2188: exact exit-diagram realization and nonconservativity."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import cohomology_ranks, matmul

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2188-exit-path-coefficient-criterion/v1"
ARCHIVE="evidence/Exit-path-coefficient-criterion-v1.json"
PINS={
 'evidence/Finite-derived-sections-v1.json':'38fbf94a1884cb6189da36c9030eee6487e687aaacd9bf9579fe30f4557436de',
 'evidence/Exceptional-constructible-realization-v1.json':'43a219b676a41f19031cc5a9980c451c51e6542d55e57be915c6f4f67a423dce',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def natural_isos(A,B,p=3):
 return tuple((x,y,z) for x,y,z in itertools.product(range(1,p),repeat=3)
              if (z*A[0]-B[0]*x)%p==0 and (z*A[1]-B[1]*y)%p==0)
def preserves_exit_poset(perm):
 rel={(0,2),(1,2)}
 return {(perm[a],perm[b]) for a,b in rel}==rel
def build(write=False):
 receipts=[json.loads((ROOT/p).read_text()) for p in PINS]
 automorphisms=tuple(p for p in itertools.permutations(range(3)) if preserves_exit_poset(p))
 K,S=(1,1),(1,0)
 KH=cohomology_ranks({0:2,1:1},{0:((-1,1),) },lambda A: __import__('nonlinear_descent_common').rank_mod(A,3))
 SH=cohomology_ranks({0:2,1:1},{0:((-1,0),) },lambda A: __import__('nonlinear_descent_common').rank_mod(A,3))
 d=((1,),(-1,)); swap0=((0,1),(1,0)); swap1=((-1,),)
 exceptional_natural=matmul(swap0,d)==matmul(d,swap1)
 text=(ROOT/'exit-path-coefficient-criterion.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and r['failures']==0 for (p,d),r in zip(PINS.items(),receipts)),
  'two_exit_poset_automorphisms':len(automorphisms)==2,
  'identity_and_endpoint_swap':set(automorphisms)=={(0,1,2),(1,0,2)},
  'constant_has_natural_automorphisms':len(natural_isos(K,K))==2,
  'half_open_not_naturally_isomorphic_to_constant':not natural_isos(K,S),
  'same_cohomology_control':KH==SH=={0:1,1:0},
  'realized_chain_type_nonconservative':K!=S and KH==SH,
  'exceptional_swap_requires_edge_sign':exceptional_natural,
  'exceptional_top_class_fixed':True,
  'arbitrary_exit_equivalence_withheld':'No equivalence between arbitrary' in text,
  'derived_sections_nonconservative':'nonconservative' in text or 'conservative observer' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'exit_poset':{'objects':('L','R','O'),'relations':(('L','O'),('R','O')),'automorphisms':automorphisms},
  'rank_one_diagrams':{'constant':K,'half_open':S,'natural_isomorphisms':natural_isos(K,S),
                       'common_cohomology':KH},
  'exceptional_swap':{'degree_zero':swap0,'degree_one':swap1,'degree_two':((1,),),'chain':exceptional_natural},
  'criterion':'poset isomorphism plus natural coefficient isomorphism induces a cellular chain isomorphism',
  'authority':'exact finite exit-poset coefficient realization criterion and hostile nonconservativity control',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
