#!/usr/bin/env python3
"""Work 2199: transfer Taylor multiplication over the exact polynomial contraction."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from c5_multiplicative_transfer_common import PMat,Transfer,apply,pserial,vbasis,vplus,vscale,vzero,wedge

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2199-C5-homotopy-multiplication-transfer/v1"
ARCHIVE="evidence/C5-homotopy-multiplication-transfer-v1.json"
PINS={
 'evidence/C5-Taylor-DGA-v1.json':'b6e38ab16c85bf845349795115255b4dbbdddc40b1badac355981cb1a0056dc2',
 'evidence/C5-contraction-higher-cells-v1.json':'39b47387f2749cda35100357a9331b6653ecf1559559cb49412e964017749a4a',
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def v_sum(vs,n):
 z=vzero(n)
 for v in vs:z=vplus(z,v)
 return z
def contraction_checks(T):
 out=[]
 for q,basis in T.ob.items():
  for j in range(len(basis)):
   x=vbasis(len(basis),j);ip=T.I(q,T.P(q,x));rhs=vzero(len(basis))
   if q+1 in T.ob:rhs=vplus(rhs,apply(T.od[q+1],T.H(q,x)))
   if q>0:rhs=vplus(rhs,T.H(q-1,apply(T.od[q],x)))
   out.append(vplus(x,vscale(-1,ip))==rhs)
 return tuple(out)
def build(write=False):
 R={p:json.loads((ROOT/p).read_text()) for p in PINS};T=Transfer(); contraction=contraction_checks(T)
 pi=all(T.p[q]@T.i[q]==PMat.eye(len(T.rb[q])) for q in T.rb)
 pchain=all(T.d[q]@T.p[q]==T.p[q-1]@T.od[q] for q in range(1,6))
 ichain=all(T.od[q]@T.i[q]==T.i[q-1]@T.d[q] for q in range(1,6))
 pair_tests=h_product_nonzero=leibniz_fail=graded_fail=0
 for qa,A in T.rb.items():
  for qb,B in T.rb.items():
   if qa+qb not in T.rb:continue
   for ia in range(len(A)):
    a=vbasis(len(A),ia)
    for ib in range(len(B)):
     b=vbasis(len(B),ib);pair_tests+=1
     ab=T.m2(qa,a,qb,b);ba=T.m2(qb,b,qa,a)
     graded_fail+=int(ab!=vscale((-1)**(qa*qb),ba))
     terms=[]
     if qa>0:terms.append(T.m2(qa-1,T.D(qa,a),qb,b))
     if qb>0:terms.append(vscale((-1)**qa,T.m2(qa,a,qb-1,T.D(qb,b))))
     rhs=v_sum(terms,len(T.rb[qa+qb-1])) if qa+qb>0 else ()
     leibniz_fail+=int(T.D(qa+qb,ab)!=rhs)
     inter=T.H(qa+qb,wedge(T.ob,qa,T.I(qa,a),qb,T.I(qb,b)))
     h_product_nonzero+=int(any(inter))
 unit=vbasis(1,0)
 unit_ok=all(T.m2(0,unit,q,vbasis(len(T.rb[q]),j))==vbasis(len(T.rb[q]),j) and
             T.m2(q,vbasis(len(T.rb[q]),j),0,unit)==vbasis(len(T.rb[q]),j)
             for q in T.rb for j in range(len(T.rb[q])))
 tested=assoc_nonzero=m3_nonzero=failures=0;samples=[]
 for qa,A in T.rb.items():
  for qb,B in T.rb.items():
   for qc,C in T.rb.items():
    q=qa+qb+qc
    if q not in T.rb:continue
    for ia in range(len(A)):
     a=vbasis(len(A),ia)
     for ib in range(len(B)):
      b=vbasis(len(B),ib)
      for ic in range(len(C)):
       c=vbasis(len(C),ic);tested+=1
       assoc=vplus(T.m2(qa+qb,T.m2(qa,a,qb,b),qc,c),vscale(-1,T.m2(qa,a,qb+qc,T.m2(qb,b,qc,c))))
       if any(assoc):assoc_nonzero+=1
       terms=[]
       if q+1 in T.rb:
        m3=T.m3(qa,a,qb,b,qc,c);m3_nonzero+=int(any(m3));terms.append(T.D(q+1,m3))
        if any(m3) and len(samples)<8:samples.append({'degrees':(qa,qb,qc),'cells':(A[ia],B[ib],C[ic]),'m3':tuple(pserial(x) for x in m3)})
       else:terms.append(vzero(len(T.rb[q])))
       if qa>0:terms.append(T.m3(qa-1,T.D(qa,a),qb,b,qc,c))
       if qb>0:terms.append(vscale((-1)**qa,T.m3(qa,a,qb-1,T.D(qb,b),qc,c)))
       if qc>0:terms.append(vscale((-1)**(qa+qb),T.m3(qa,a,qb,b,qc-1,T.D(qc,c))))
       lhs=v_sum(terms,len(T.rb[q]));failures+=int(lhs!=assoc)
 text=(ROOT/'c5-homotopy-multiplication-transfer.md').read_text()
 checks={
  'inputs_pinned_and_passing':all(sha(p)==d and R[p]['failures']==0 for p,d in PINS.items()),
  'ten_unit_pivots':len(T.trace)==10 and all(x['unit'] in ((((0,0,0,0,0),1),),(((0,0,0,0,0),-1),)) for x in T.trace),
  'critical_profile_augmented_1_5_5_1':tuple(len(T.rb[q]) for q in range(6))==(1,5,5,1,0,0),
  'contraction_identity_all_32_cells':len(contraction)==32 and all(contraction),
  'projection_inclusion_identity':pi,
  'projection_and_inclusion_are_chain_maps':pchain and ichain,
  'm2_unit_all_reduced_cells':unit_ok,
  'm2_graded_commutative_all_pairs':pair_tests==143 and graded_fail==0,
  'm2_Leibniz_all_pairs':leibniz_fail==0,
  'twenty_two_nonzero_h_product_intermediates':h_product_nonzero==22,
  'arity_three_cases_exhausted':tested>100,
  'homotopy_associativity_all_cases':failures==0,
  'm2_strictly_associative_all_cases':assoc_nonzero==0,
  'm3_cancels_all_cases':m3_nonzero==0,
  'higher_vanishing_withheld':'does not claim that all higher' in text,
  'canonical_contraction_withheld':'not claim that all higher' in text and 'canonical' in text,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'reduced_bases':T.rb,'reduced_differentials':{q:T.d[q].sparse() for q in T.d},
  'contraction':{'p':{q:T.p[q].sparse() for q in T.p},'i':{q:T.i[q].sparse() for q in T.i},'h':{q:T.h[q].sparse() for q in T.h},'trace':T.trace},
  'binary_census':{'tested':pair_tests,'graded_failures':graded_fail,'Leibniz_failures':leibniz_fail,
                   'nonzero_h_product_intermediates':h_product_nonzero},
  'arity_three_census':{'tested':tested,'nonzero_associators':assoc_nonzero,'nonzero_m3_values':m3_nonzero,'identity_failures':failures,'samples':samples},
  'authority':'exact polynomial contraction and exhaustive arity-three homotopy-transfer identity',
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
