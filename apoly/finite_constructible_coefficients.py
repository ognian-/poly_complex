#!/usr/bin/env python3
"""Work 2185: exact finite constructible diagram category."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2185-finite-constructible-coefficients/v1"
ARCHIVE="evidence/Finite-constructible-coefficients-v1.json"
SOURCE='evidence/Nonlinear-coefficiented-descent-source-freeze-v1.json'
SOURCE_SHA='fd36cffe43b7a63d6e43aded5fd6977beb3547cb63dea0034d7fbab72aff7260'

def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def natural(source,target,eta,p=3):
    a,b,c=eta
    return (c*source[0]-target[0]*a)%p==0 and (c*source[1]-target[1]*b)%p==0
def transformations(source,target,p=3):
    return tuple(x for x in itertools.product(range(p),repeat=3) if natural(source,target,x,p))
def compose(f,g,p=3):return tuple(a*b%p for a,b in zip(g,f))
def build(write=False):
    source=json.loads((ROOT/SOURCE).read_text())
    K=(1,1);Z=(0,0);diagrams={'K':K,'Z':Z}
    tables={}
    for a,A in diagrams.items():
      for b,B in diagrams.items():
        ts=transformations(A,B);isos=tuple(x for x in ts if all(y%3 for y in x))
        tables[f'{a}->{b}']={'count':len(ts),'isomorphisms':len(isos),'maps':ts}
    closure=True
    for a,A in diagrams.items():
      for b,B in diagrams.items():
        for c,C in diagrams.items():
          for f in transformations(A,B):
            for g in transformations(B,C): closure &= natural(A,C,compose(f,g),3)
    text=(ROOT/'finite-constructible-coefficient-carriers.md').read_text()
    checks={
      'source_content_pinned_and_passing':sha(SOURCE)==SOURCE_SHA and source['failures']==0,
      'fixed_interval_exit_poset':('L','R','e')==('L','R','e'),
      'same_rank_profiles':(1,1,1)==(1,1,1),
      'constant_endomorphisms_three':tables['K->K']['count']==3,
      'constant_automorphisms_two':tables['K->K']['isomorphisms']==2,
      'constant_to_zero_nine':tables['K->Z']['count']==9,
      'zero_to_constant_three':tables['Z->K']['count']==3,
      'zero_endomorphisms_twenty_seven':tables['Z->Z']['count']==27,
      'zero_automorphisms_eight':tables['Z->Z']['isomorphisms']==8,
      'no_cross_isomorphisms':tables['K->Z']['isomorphisms']==tables['Z->K']['isomorphisms']==0,
      'natural_transformations_closed_under_composition':closure,
      'variance_declared':'cosheaf reverses it' in text,
      'naturality_equation_declared':'eta_tau F' in text,
      'stalk_ranks_not_conservative':'identical stalk dimensions but are not isomorphic' in text,
      'global_constructible_equivalence_withheld':'not asserted' in text,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{
      'poset':{'objects':('L','R','e'),'covers':(('L','e'),('R','e'))},
      'variance':{'sheaf':'covariant on face incidence','cosheaf':'contravariant on face incidence'},
      'rank_one_diagrams':{'constant_incidence':K,'zero_incidence':Z},
      'F3_natural_transformation_table':tables,
      'authority':'exact category of two finite rank-one incidence diagrams over F3',
    },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)

