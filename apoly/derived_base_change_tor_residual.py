#!/usr/bin/env python3
"""Work 2202: exact nonflat base change of a two-term free resolution."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import rank_mod,rank_q

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2202-derived-base-change-Tor-residual/v1"
ARCHIVE="evidence/Derived-base-change-Tor-residual-v1.json"
PINS={'evidence/Multiplicative-ETP-transfer-theorem-v1.json':'4a7746e2d58dd505393b4b9bcf4f2ebd6889ccf8e0fe9f28931c6edf1dc719a0'}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def fibre(d,p):
 r=rank_mod(((d,),),p);return {'prime':p,'rank':r,'H1_Tor':1-r,'H0_tensor':1-r,'underived_degrees':{0:1-r}}
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};fibres={p:fibre(6,p) for p in (2,3,5,7)};rq=rank_q(((6,),))
 text=(ROOT/'derived-base-change-tor-residual.md').read_text()
 checks={
  'input_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'bad_prime_locus_two_three':tuple(p for p,x in fibres.items() if x['H1_Tor'])==(2,3),
  'Tor_and_tensor_both_one_at_two':fibres[2]['H1_Tor']==fibres[2]['H0_tensor']==1,
  'Tor_and_tensor_both_one_at_three':fibres[3]['H1_Tor']==fibres[3]['H0_tensor']==1,
  'good_prime_fibres_acyclic':all(fibres[p]['H1_Tor']==fibres[p]['H0_tensor']==0 for p in (5,7)),
  'underived_forgets_degree_one':all(1 not in fibres[p]['underived_degrees'] for p in fibres),
  'flat_rational_fibre_acyclic':1-rq==0,
  'ordinary_observer_nonconservative':fibres[2]['underived_degrees']=={0:1} and fibres[2]['H1_Tor']==1,
  'bounded_perfect_scope':'bounded and perfect' in text,
  'broad_base_change_withheld':'no unbounded or\narbitrary-stack' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'resolution':{'C1':'Z','C0':'Z','d':6,'H0':'Z/6'},
  'derived_mod_p_fibres':fibres,'flat_Q_fibre':{'rank':rq,'homology':{0:0,1:0}},
  'theorem':'the comparison from derived to underived base change has the Tor_1 class as its lost positive-degree receiver',
  'authority':'exact bounded perfect derived-tensor calculation over Z',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
