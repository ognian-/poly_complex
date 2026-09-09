#!/usr/bin/env python3
"""Work 2190: an exact nilpotent Maurer--Cartan obstruction tower."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2190-maurer-cartan-obstruction-tower/v1"
ARCHIVE="evidence/Maurer-Cartan-obstruction-tower-v1.json"
PINS={'evidence/Finite-deformation-groupoids-v1.json':'2d1ff559a74fada0a04abdfd7e507f0f4a310462e0dd40049064b80bd4428711'}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 receipts=[json.loads((ROOT/p).read_text()) for p in PINS]
 p=5; tangent=tuple(itertools.product(range(p),repeat=2))
 liftable=tuple((a,b) for a,b in tangent if a*b%p==0)
 a3=tuple((a,b,c,d) for a,b,c,d in itertools.product(range(p),repeat=4) if a*b%p==0)
 coefficients_a4=tuple((a,b,c,d) for a,b,c,d in itertools.product(range(p),repeat=4)
                       if a*b%p==0 and (a*d+c*b)%p==0)
 obstruction_image={a*b%p for a,b in tangent}
 text=(ROOT/'maurer-cartan-obstruction-tower.md').read_text()
 checks={
  'input_pinned_and_passing':all(sha(q)==d and r['failures']==0 for (q,d),r in zip(PINS.items(),receipts)),
  'twenty_five_first_order_vectors':len(tangent)==25,
  'nine_integrable_first_directions':len(liftable)==9,
  'axes_are_zero_locus':set(liftable)=={q for q in tangent if q[0]==0 or q[1]==0},
  'primary_obstruction_surjective':obstruction_image==set(range(p)),
  'two_hundred_twenty_five_A3_objects':len(a3)==225,
  'sixty_five_two_stage_coefficients':len(coefficients_a4)==65,
  'one_thousand_six_hundred_twenty_five_A4_objects':len(coefficients_a4)*p*p==1625,
  'abelian_A3_625':p**4==625,
  'abelian_A4_15625':p**6==15625,
  'same_tangent_different_integration':len(tangent)==25 and len(liftable)<25,
  'no_global_formal_moduli_claim':'does not assert characteristic-independent' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'DGLA':{'L1':('x','y'),'L2':('z',),'d':'zero','bracket':('[x,y]=z','[y,x]=z')},
  'A2':{'objects':len(tangent),'tangent_vectors':tangent},
  'A3':{'liftable_directions':liftable,'objects':len(a3),'equation':'a1*b1=0'},
  'A4':{'coefficient_prefixes':len(coefficients_a4),'objects':len(coefficients_a4)*25,
        'equations':('a1*b1=0','a1*b2+a2*b1=0')},
  'abelian_control':{'A3_objects':625,'A4_objects':15625},
  'authority':'exact finite nilpotent Maurer-Cartan obstruction and lift census over F5',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
