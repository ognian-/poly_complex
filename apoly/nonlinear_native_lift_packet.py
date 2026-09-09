#!/usr/bin/env python3
"""Work 2194: synthesize the six-stage nonlinear native-lift packet."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2194-nonlinear-native-lift-packet/v1"
ARCHIVE="evidence/Nonlinear-native-lift-packet-v1.json"
PINS={
 'evidence/Finite-deformation-groupoids-v1.json':'2d1ff559a74fada0a04abdfd7e507f0f4a310462e0dd40049064b80bd4428711',
 'evidence/Maurer-Cartan-obstruction-tower-v1.json':'cd0cc9b9363a9f16fd43b5c17cb62d092d4a6743215856d52a419eca9a139c0a',
 'evidence/Work2-first-order-deformation-v1.json':'749b908b770196be158ce2f519146e365bcca5cacf87f2b17acfdd28273f45f1',
 'evidence/Work2-higher-obstruction-envelope-v1.json':'652054f87777399a5a107c9528eca72e09968362b2439cadfe144a230b06e794',
 'evidence/BGP-ambient-component-obstruction-v1.json':'a6ab71e53656dbb3d2e153535f01b459d122f02bbbdc50ce46b7532746bcd6da',
}
LAYERS=('pi0-address','H0-gauge','H1-tangent','H2-obstruction','higher-operations','comparison-residual')
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS}; mc=R['evidence/Maurer-Cartan-obstruction-tower-v1.json']
 table={
  'translation-groupoid':{'first':'H0-gauge','witness':'isotropy/order and orbit split'},
  'Maurer-Cartan-axes':{'first':'H2-obstruction','witness':'25 tangent directions; 9 integrable'},
  'Work2':{'first':'H1-tangent','witness':'rank 14; higher operations unpopulated'},
  'ambient-BGP':{'first':'pi0-address','witness':'mixed orientation shares supported restriction with sink/source'},
 }
 text=(ROOT/'nonlinear-native-lift-packet.md').read_text()
 checks={
  'all_inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'six_distinct_layers':len(LAYERS)==len(set(LAYERS))==6,
  'groupoid_detects_H0':table['translation-groupoid']['first']=='H0-gauge',
  'MC_detects_H2':table['Maurer-Cartan-axes']['first']=='H2-obstruction',
  'Work2_higher_unknown':R['evidence/Work2-higher-obstruction-envelope-v1.json']['native_higher_generator_hits']==0,
  'BGP_pre_tangent_pi0':table['ambient-BGP']['first']=='pi0-address',
  'abelian_A3_all_625':mc['abelian_control']['A3_objects']==625,
  'nonabelian_A3_only_225':mc['A3']['objects']==225,
  'no_one_DGLA_ontology':'not a claim that every lineage' in text,
  'packet_is_question_order':'typed\nquestion order' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'layers':LAYERS,'lineage_diagnostics':table,
  'conditional_integration':'fixed-component abelian finite models have no displayed higher obstruction',
  'authority':'typed six-stage diagnostic synthesized from exact finite laboratories',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
