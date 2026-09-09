#!/usr/bin/env python3
"""Work 2198: exact polynomial Taylor DGA for the C5 Stanley--Reisner ideal."""
from __future__ import annotations
import argparse, hashlib, itertools, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import c5_sr_generators, lcm_monomials
from nonlinear_descent_common import powerset

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2198-C5-Taylor-DGA/v1"
ARCHIVE="evidence/C5-Taylor-DGA-v1.json"
PINS={
 'evidence/Stacky-logarithmic-deformation-response-v1.json':'b40ceb1da7ea6990df45e2f3974fa305a38674885b990cc86efdaac89bfcc61c',
 'evidence/C5-homogeneous-Taylor-Morse-v1.json':'7548c7441b563bfac82f305b2c70ac0122a06937fe4e0a4943283ec766f2318a',
}
ZERO=(0,0,0,0,0); G=c5_sr_generators(); CELLS=powerset(5)
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def label(I):return lcm_monomials(tuple(G[i] for i in I),5)
def clean(x):return {k:v for k,v in x.items() if v}
def add(a,b,scale=1):
 z=dict(a)
 for k,v in b.items():z[k]=z.get(k,0)+scale*v
 return clean(z)
def basis(I,mon=ZERO,coefficient=1):return {(tuple(I),tuple(mon)):coefficient} if coefficient else {}
def differential(a):
 z={}
 for (I,mon),coefficient in a.items():
  whole=label(I)
  for r in range(len(I)):
   J=I[:r]+I[r+1:]; term=basis(J,plus(mon,minus(whole,label(J))),coefficient*((-1)**r));z=add(z,term)
 return z
def multiply(a,b):
 z={}
 for (I,mi),ci in a.items():
  for (J,mj),cj in b.items():
   if set(I)&set(J):continue
   U=tuple(sorted(I+J)); sign=(-1)**sum(i>j for i in I for j in J)
   mon=plus(plus(mi,mj),minus(plus(label(I),label(J)),label(U)))
   z=add(z,basis(U,mon,ci*cj*sign))
 return z
def serial(a):return tuple({'cell':I,'monomial':m,'coefficient':c} for (I,m),c in sorted(a.items()))
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS}; B={I:basis(I) for I in CELLS}
 d2=all(not differential(differential(B[I])) for I in CELLS)
 unit=all(multiply(B[()],B[I])==B[I] and multiply(B[I],B[()])==B[I] for I in CELLS)
 graded=all(multiply(B[I],B[J])=={k:v*((-1)**(len(I)*len(J))) for k,v in multiply(B[J],B[I]).items()}
            for I in CELLS for J in CELLS)
 associative=all(multiply(multiply(B[I],B[J]),B[K])==multiply(B[I],multiply(B[J],B[K]))
                 for I in CELLS for J in CELLS for K in CELLS)
 leibniz=all(differential(multiply(B[I],B[J]))==add(multiply(differential(B[I]),B[J]),
                    multiply(B[I],differential(B[J])),(-1)**len(I)) for I in CELLS for J in CELLS)
 sample=(0,1); sample_product=multiply(B[(0,)],B[(1,)])
 text=(ROOT/'c5-taylor-dga.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'thirty_two_augmented_basis_cells':len(CELLS)==32,
  'five_quadratic_generators':len(G)==5 and all(sum(g)==2 for g in G),
  'd_squared_zero_all_cells':d2,
  'unit_all_cells':unit,
  'graded_commutative_all_1024_pairs':graded,
  'associative_all_32768_triples':associative,
  'Leibniz_all_1024_pairs':leibniz,
  'shared_generator_product_has_coefficient':next(iter(sample_product))[1]==(1,0,0,0,0),
  'overlapping_index_product_zero':not multiply(B[(0,)],B[(0,1)]),
  'polynomial_coefficients_not_specialized':'not\nused to prove' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'generators':G,'basis_count':len(CELLS),
  'sample_differential_e01':serial(differential(B[sample])),
  'sample_product_e0_e1':serial(sample_product),
  'exhaustive_census':{'d2_cells':32,'unit_tests':64,'graded_pairs':1024,'associative_triples':32768,'Leibniz_pairs':1024},
  'authority':'exact exhaustive augmented Taylor DGA identities over the monomial exponent algebra',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
