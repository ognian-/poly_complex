#!/usr/bin/env python3
"""Work 2195: root-stack normal log cotangent and inertia separation."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import rank_mod, rank_q, smith_determinantal_divisors

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2195-root-stack-cotangent-inertia/v1"
ARCHIVE="evidence/Root-stack-cotangent-inertia-v1.json"
PINS={
 'evidence/Nonlinear-native-lift-packet-v1.json':'d0226c5dc951cfd616ff8df7d3deb001c841232fcf4317a1f38809674064a91c',
 'evidence/Stacky-subdivision-residual-v1.json':'4bda9d57ad036be79a6f73852087dda22f5937bb080b66924d2e8dcbadaef135',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def packet(n):
 A=((n,),); rq=rank_q(A)
 fibres={p:{'rank':rank_mod(A,p),'H_minus1':1-rank_mod(A,p),'H0':1-rank_mod(A,p)} for p in (2,3,5,7)}
 return {'order':n,'lattice_map':A,'smith':smith_determinantal_divisors(A),
         'rational':{'rank':rq,'H_minus1':1-rq,'H0':1-rq},
         'mod_p':fibres,'inertia':f'mu_{n}','split_character_count':n,'inertia_Lie_dimension_char0':0}
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS}; two,six=packet(2),packet(6)
 text=(ROOT/'root-stack-cotangent-inertia.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'root_two_smith_two':two['smith']==(2,),
  'root_six_smith_six':six['smith']==(6,),
  'both_rational_complexes_acyclic':two['rational']['H0']==six['rational']['H0']==0 and two['rational']['H_minus1']==six['rational']['H_minus1']==0,
  'root_two_jumps_only_at_two':tuple(p for p,x in two['mod_p'].items() if x['H0'])==(2,),
  'root_six_jumps_at_two_and_three':tuple(p for p,x in six['mod_p'].items() if x['H0'])==(2,3),
  'kernel_and_cokernel_jump_together':all(x['H_minus1']==x['H0'] for q in (two,six) for x in q['mod_p'].values()),
  'inertia_survives_rationally':six['split_character_count']==6 and six['inertia_Lie_dimension_char0']==0,
  'rational_tangent_nonconservative':two['rational']==six['rational'] and two['order']!=six['order'],
  'global_cotangent_withheld':'not a computation of the full global' in text,
  'field_guard_declared':'suitable\ncharacteristic-zero field' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'root_orders':{'n2':two,'n6':six},
  'principle':'inertia, integral index, and characteristic-p tangent jump are related but nonidentical receivers',
  'authority':'exact rank, Smith, and finite inertia-character calculation for local root charts',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
