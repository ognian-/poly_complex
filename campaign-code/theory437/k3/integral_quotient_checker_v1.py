#!/usr/bin/env python3
"""Finite actual-model binding for the Theory437 cyclic-four lattice theorem."""
import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from math import gcd
from pathlib import Path
import re
import sys
import sympy as s
from source_gluing_v1 import run as gluing

class Rejected(ValueError): pass

def need(test,message):
 if not test:raise Rejected(message)

def unique_pairs(pairs):
 out={}
 for k,v in pairs:
  need(k not in out,'Duplicate JSON key');out[k]=v
 return out

def rational(v):
 need(type(v) is str and len(v)<=48 and re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?',v),'Expected bounded rational string')
 q=Fraction(v);need(abs(q.numerator)<=10**12 and q.denominator<=10**12,'Rational coefficient too large')
 return s.Rational(q.numerator,q.denominator)

def run(req):
 need(type(req) is dict,'Request must be object')
 need(set(req)<={'schema','a','mode','generator_power','include_ambient_gluing','expected_source_gram','automatic_promotions'},'Unknown field')
 need(req.get('schema')=='Theory437K3IntegralQuotientRequest-v1','Wrong schema')
 need(type(req.get('automatic_promotions')) is int and req['automatic_promotions']==0,'automatic_promotions must be integer zero')
 a=rational(req.get('a'));need(a not in (0,1,-1),'Smooth branch locus requires a !=0,+1,-1')
 mode=req.get('mode');need(mode in ('fixed-resolution','nonisogenous-lattice'),'Unknown mode')
 k=req.get('generator_power',1);need(type(k) is int and k in (1,3),'Generator must have order four')
 include=req.get('include_ambient_gluing',True);need(type(include) is bool,'Gluing switch must be boolean')
 t,z,u,V=s.symbols('t z u V');F=V**2-t*z*(t*t-z*z)*(t*t-a*a*z*z)+u**6
 g={t:(-1)**k*t,z:z,u:s.I**k*u,V:(-s.I)**k*V}
 need(s.expand(F.subs(g,simultaneous=True)-(-1)**k*F)==0,'Equation automorphism failure')
 need(s.simplify((-1)**k*s.I**k/(-s.I)**k)==1,'Holomorphic two-form not invariant')
 fixed=[(0,1,0,0),(1,0,0,0),(0,0,1,s.I),(0,0,1,-s.I)]
 extra=[(1,1,0,0),(-1,1,0,0),(a,1,0,0),(-a,1,0,0)]
 def transform(p,j):return ((-1)**j*p[0],p[1],s.I**j*p[2],(-s.I)**j*p[3])
 def proportional(p,q):
  for index in range(3):
   if p[index]!=0:
    lam=s.simplify(q[index]/p[index]);return all(s.simplify(q[i]-lam**(3 if i==3 else 1)*p[i])==0 for i in range(4))
  return False
 for p in fixed+extra:
  need(s.expand(F.subs(dict(zip((t,z,u,V),p))))==0,'Fixed point not on actual surface')
  need(any(s.diff(F,v).subs(dict(zip((t,z,u,V),p)))!=0 for v in (t,z,u,V)),'Fixed point not smooth')
 for p in fixed:need(proportional(p,transform(p,k)),'Claimed order-four fixed point fails weighted fixedness')
 for p in extra:
  need(proportional(p,transform(p,2)) and not proportional(p,transform(p,k)),'Residual stabilizer is not exactly order two')
 need(proportional(extra[1],transform(extra[0],k)) and proportional(extra[3],transform(extra[2],k)),'Residual orbit pairing failed')
 packet=gluing(omit_gluing=not include)
 need(packet['full_image_equals_invariant_lattice'],'Ambient H2 gluing omitted: source pullback image has index64, not1')
 j=s.cancel(-27*(a*a-1)*(9*a*a-1)**3/(a*a))
 finite={
  'parameter':str(a),'generator_power':k,'fixed_points':[[str(v) for v in p] for p in fixed],
  'order_two_only_points':[[str(v) for v in p] for p in extra],
  'local_eigenvalues_order_four':[[str(s.I**k),str((-s.I)**k)],[str((-s.I)**k),str(s.I**k)]]*2,
  'quotient_singularities':{'A3':4,'A1':2},'primitive_exceptional_determinant':64,
  'primitive_exceptional_smith':packet['exceptional_smith'],
  'pullback_full_integral_image_equals_invariants':True,
  'incomplete_source_index_without_ambient_gluing':packet['image_index_without_y_gluing'],
  'j_E_plus':str(j),'source_gluing_execution':packet,
 }
 theorem=None
 if mode=='nonisogenous-lattice':
  need(j.q!=1,'Nonintegral rational j certificate absent: CM/isogeny analysis required separately')
  U=s.Matrix([[0,1],[1,0]]);Q=s.diag(U,3*U);S=4*Q
  proposed=req.get('expected_source_gram')
  if proposed is not None:
   need(type(proposed) is list and len(proposed)==4 and all(type(row) is list and len(row)==4 and all(type(x) is int and abs(x)<=10**6 for x in row) for row in proposed),'Expected Gram must be bounded4x4 integer matrix')
   need(s.Matrix(proposed)==S,'Supplied Gram differs from this theorem canonical lattice basis')
  ambient=s.diag(U,U,U)
  embedding=s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,3],[0,0,0,1],[0,0,0,0]])
  need(embedding.T*ambient*embedding==Q,'Quotient primitive embedding pairing failure')
  minors=[int(embedding[list(rows),:].det()) for rows in combinations(range(6),4)]
  need(gcd(*minors)==1,'Quotient embedding not primitive')
  complement=s.Matrix([[0,0],[0,0],[1,0],[0,0],[0,1],[-3,0]])
  need(embedding.T*ambient*complement==s.zeros(4,2),'Claimed complement not orthogonal')
  need(complement.T*ambient*complement==-3*U,'Wrong quotient complement Gram')
  theorem={
   'authority':'application of separately reviewed written geometric and integral lattice theorem; finite checker alone does not prove it',
   'guard_certificate':'rational nonintegral j excludes CM and isogeny to E_omega',
   'T_Q_gram':[[int(x) for x in Q.row(i)] for i in range(4)],
   'T_S_gram':[[int(x) for x in S.row(i)] for i in range(4)],
   'pullback_transcendental_index':1,'determinant_T_S':2304,
   'T_S_discriminant_factors':[4,4,12,12],
   'half_T_S_discriminant_factors':[2,2,6,6],
   'S_abelian_kummer_obstruction':{'discriminant_2_length':4,'available_complement_rank':2},
   'S_shioda_inose_obstruction':{'discriminant_2_length':4,'available_complement_rank':2},
   'Q_primitive_embedding_columns':[[int(x) for x in embedding.row(i)] for i in range(6)],
   'Q_embedding_maximal_minors':minors,'Q_abelian_NS_gram':[[0,3],[3,0]],
   'Q_shioda_inose':'existence from Morrison; no explicit involution or abelian equations produced',
   'S_to_associated_Kummer_degree':8,
  }
 else:need('expected_source_gram' not in req,'A Gram theorem requires the nonisogenous-lattice guard')
 return dict(schema='Theory437K3IntegralQuotientResult-v1',status='PASS',accepted=True,
  finite_execution=finite,written_theorem_application=theorem,automatic_promotions=0)

def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--request',required=True);args=parser.parse_args()
 try:
  raw=Path(args.request).read_bytes();need(len(raw)<=16384,'Request too large')
  req=json.loads(raw,object_pairs_hook=unique_pairs);out=run(req)
 except (Rejected,ValueError,TypeError,KeyError) as exc:
  print(json.dumps(dict(schema='Theory437K3IntegralQuotientResult-v1',status='REJECT',accepted=False,reason=str(exc),automatic_promotions=0),indent=2));return 2
 print(json.dumps(out,indent=2,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
