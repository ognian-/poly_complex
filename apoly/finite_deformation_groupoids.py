#!/usr/bin/env python3
"""Work 2189: finite action groupoids and their tangent complexes."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import cohomology_ranks, rank_mod

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2189-finite-deformation-groupoids/v1"
ARCHIVE="evidence/Finite-deformation-groupoids-v1.json"
PINS={'evidence/Exit-path-coefficient-criterion-v1.json':'7793b302aab407c5e69e11849e402b6524e56e2840c33c8b49ecc6314aff686c'}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def profile(trivial=False,p=5):
 objects=tuple(itertools.product(range(p),repeat=2)); arrows=[]
 for x,y in objects:
  for g in range(p): arrows.append(((x,y),g,(x,y) if trivial else ((x+g)%p,y)))
 orbits=[]; unseen=set(objects)
 while unseen:
  q=min(unseen); orb={a[2] for a in arrows if a[0]==q};orbits.append(tuple(sorted(orb)));unseen-=orb
 isotropy={q:sum(a[0]==q and a[2]==q for a in arrows) for q in objects}
 tangent=cohomology_ranks({0:1,1:2},{0:((0,),(0,)) if trivial else ((1,),(0,))},lambda A:rank_mod(A,p))
 return {'objects':len(objects),'arrows':len(arrows),'orbits':tuple(orbits),
         'isotropy_orders':tuple(sorted(set(isotropy.values()))),'tangent_cohomology':tangent}
def build(write=False):
 receipts=[json.loads((ROOT/p).read_text()) for p in PINS]
 free=profile(); trivial=profile(True)
 text=(ROOT/'finite-deformation-groupoids.md').read_text()
 checks={
  'input_pinned_and_passing':all(sha(p)==d and r['failures']==0 for (p,d),r in zip(PINS.items(),receipts)),
  'translation_objects_25':free['objects']==25,
  'translation_arrows_125':free['arrows']==125,
  'translation_five_orbits':len(free['orbits'])==5,
  'translation_isotropy_trivial':free['isotropy_orders']==(1,),
  'translation_tangent_0_1':free['tangent_cohomology']=={0:0,1:1},
  'trivial_action_25_orbits':len(trivial['orbits'])==25,
  'trivial_isotropy_five':trivial['isotropy_orders']==(5,),
  'trivial_tangent_1_2':trivial['tangent_cohomology']=={0:1,1:2},
  'same_object_arrow_counts_different_groupoids':free['objects']==trivial['objects'] and free['arrows']==trivial['arrows'] and free['orbits']!=trivial['orbits'],
  'formal_moduli_generality_withheld':'not a theorem that every formal' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'base':{'field':'F5','Artin_model':'dual-number tangent fibre'},
  'translation_groupoid':free,'trivial_action_control':trivial,
  'authority':'exact finite action-groupoid and tangent-complex census',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
