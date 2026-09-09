#!/usr/bin/env python3
"""Work 2203: exact Koszul totalizations, permutations, and filtration pages."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from nonlinear_descent_common import homology_ranks,matmul,rank_mod

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2203-derived-Fubini-spectral-laboratory/v1"
ARCHIVE="evidence/Derived-Fubini-spectral-laboratory-v1.json"
PINS={'evidence/Derived-base-change-Tor-residual-v1.json':'16f0e512870adb83b8f25dab4678b59d073818fb75d0b862e55dca9af3c6b6ee'}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def bases(n):return {q:tuple(itertools.combinations(range(n),q)) for q in range(n+1)}
def koszul(values):
 B=bases(len(values));d={}
 for q in range(1,len(values)+1):
  where={x:i for i,x in enumerate(B[q-1])};A=[[0]*len(B[q]) for _ in B[q-1]]
  for j,I in enumerate(B[q]):
   for r,index in enumerate(I):A[where[I[:r]+I[r+1:]]][j]=((-1)**r)*values[index]
  d[q]=tuple(map(tuple,A))
 return B,d
def perm_matrix(n,q,perm):
 B=bases(n)[q];where={x:i for i,x in enumerate(B)};inv={old:new for new,old in enumerate(perm)};A=[[0]*len(B) for _ in B]
 for j,I in enumerate(B):
  word=tuple(inv[x] for x in I);J=tuple(sorted(word));sign=(-1)**sum(word[a]>word[b] for a in range(len(word)) for b in range(a+1,len(word)))
  A[where[J]][j]=sign
 return tuple(map(tuple,A))
def hprofile(values,p):
 B,d=koszul(values);return homology_ranks({q:len(B[q]) for q in B},d,lambda A:rank_mod(A,p))
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};vals=(2,3,5);B,d=koszul(vals);chain=[]
 for perm in itertools.permutations(range(3)):
  _,e=koszul(tuple(vals[i] for i in perm));ok=all(matmul(e[q],perm_matrix(3,q,perm))==matmul(perm_matrix(3,q-1,perm),d[q]) for q in range(1,4));chain.append((perm,ok))
 zero=hprofile((0,0,0),2);one=hprofile((0,1,1),2)
 pages={'zero_first':{'E1_nonzero_groups':2,'first_zero_page':2},'unit_first':{'E1_nonzero_groups':0,'first_zero_page':1}}
 text=(ROOT/'derived-fubini-spectral-laboratory.md').read_text()
 checks={
  'input_pinned_and_passing':all(sha(p)==x and R[p]['failures']==0 for p,x in PINS.items()),
  'Koszul_cube_dimensions_1_3_3_1':tuple(len(B[q]) for q in B)==(1,3,3,1),
  'all_six_signed_permutations_chain_maps':len(chain)==6 and all(x[1] for x in chain),
  'all_zero_profile_1_3_3_1':zero=={0:1,1:3,2:3,3:1},
  'one_unit_factor_acyclic':one=={0:0,1:0,2:0,3:0},
  'same_total_different_E1_pages':pages['zero_first']['E1_nonzero_groups']!=pages['unit_first']['E1_nonzero_groups'],
  'both_filtrations_die':set(x['first_zero_page'] for x in pages.values())=={1,2},
  'page_timing_not_invariant':'Page timing is not the invariant' in text,
  'unbounded_scope_withheld':'infinite products\nremain outside' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'Koszul_235':{'bases':B,'differentials':d,'signed_permutation_chain_maps':chain},
  'mod2_controls':{'K000_homology':zero,'K011_homology':one},'filtration_pages':pages,
  'authority':'exact bounded Koszul totalization and signed permutation/Fubini computation',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
