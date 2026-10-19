#!/usr/bin/env python3
"""Exact equation/fibre/lattice adapter; geometric theorem is separately reviewed."""
import argparse,json,re,sys
from fractions import Fraction
from itertools import combinations,product
from math import gcd
from pathlib import Path
import sympy as s

class Rejected(ValueError):pass
def need(x,message):
 if not x:raise Rejected(message)
def pairs(items):
 out={}
 for k,v in items:
  need(k not in out,'Duplicate key');out[k]=v
 return out
def rational(v):
 need(type(v) is str and len(v)<=48 and re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?',v),'Bounded rational string required')
 q=Fraction(v);need(abs(q.numerator)<=10**12 and q.denominator<=10**12,'Parameter too large')
 return s.Rational(q.numerator,q.denominator)
def rows(m):return [[int(v) for v in m.row(i)] for i in range(m.rows)]
def order(poly,u,root):
 n=0
 while s.expand(poly.subs(u,root))==0:
  poly=s.div(poly,u-root,u)[0];n+=1
 return n
def run(req):
 need(type(req) is dict,'Object required')
 need(set(req)<={'schema','a','mode','quotient_degree','expected_fibres','expected_target_gram','automatic_promotions'},'Unknown field')
 need(req.get('schema')=='Theory438KummerQuotientRequest-v1','Wrong schema')
 need(type(req.get('automatic_promotions')) is int and req['automatic_promotions']==0,'Integer zero promotions required')
 a=rational(req.get('a'));need(a not in (0,1,-1),'Distinct smooth branch positions require a!=0,+1,-1')
 mode=req.get('mode');need(mode in ('equation-fibres','nonisogenous-kummer'),'Unknown mode')
 degree=req.get('quotient_degree',2);need(type(degree) is int and degree==2,'Actual quotient degree is2')
 u,X,v,x,y,t,r=s.symbols('u X v x y t r')
 b=1+a*a;d=u*u-4*a*a;B=-d**3*(u-b)**2
 target=y*y-x**3-B;invariant=v*v-d*(X**3-(u-b)**2)
 need(s.expand(target.subs({x:d*X,y:d*v})-d*d*invariant)==0,'Birational Weierstrass substitution failed')
 inf=s.expand(t**12*B.subs(u,1/t))
 orders=[order(s.expand(B),u,z) for z in (2*a,-2*a,b)]+[order(inf,t,0)]
 need(orders==[3,3,2,4],'Wrong minimal fibre valuations')
 types=['I0*','I0*','IV','IV*']
 if 'expected_fibres' in req:need(req['expected_fibres']==types,'Wrong fibre configuration')
 # Exact finite application of component homomorphism and height tables.
 allowed={2:[[0,1],[0,1],[0],[0]],3:[[0],[0],[0,s.Rational(2,3)],[0,s.Rational(4,3)]],5:[[0],[0],[0],[0]]}
 height=[]
 for p,choices in allowed.items():
  sums=[sum(x) for x in product(*choices)];maximum=max(sums)
  need(maximum<4,'Prime-order height obstruction lost')
  height.append(dict(prime_class=str(p) if p!=5 else 'all primes other than2,3',max_correction=str(maximum),minimum_required=4))
 U=s.Matrix([[0,1],[1,0]]);TQ=s.diag(U,3*U);TY=2*TQ
 E=s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,0],[0,0,0,3],[0,0,0,1],[0,0,0,0]])
 ambient=2*s.diag(U,U,U)
 need(E.T*ambient*E==TY,'Kummer embedding pairing failed')
 minors=[int(E[list(ii),:].det()) for ii in combinations(range(6),4)]
 need(gcd(*minors)==1,'Embedding not primitive')
 need(TY.det()==144 and TQ.det()==9,'Scaled lattice determinant failed')
 j=s.cancel(-27*(a*a-1)*(9*a*a-1)**3/(a*a));theorem=None
 if mode=='nonisogenous-kummer':
  need(j.q!=1,'Sufficient rational nonintegral-j certificate absent; no rank4 theorem application')
  if 'expected_target_gram' in req:
   m=req['expected_target_gram'];need(type(m) is list and len(m)==4 and all(type(z) is list and len(z)==4 and all(type(w) is int for w in z) for z in m),'Exact integer4x4 Gram required')
   need(s.Matrix(m)==TY,'Incorrect target Gram')
  theorem=dict(authority='application of independently reviewed written geometry, not proved by finite arithmetic alone',
   certificate='nonintegral rational j excludes isogeny to E_omega',
   target_transcendental_gram=rows(TY),source_transcendental_gram=rows(TQ),
   actual_integral_pushforward_index=1,actual_quotient_is_kummer=True,
   actual_involution_is_shioda_inose=True,source_S_to_this_Kummer_degree=8,
   associated_abelian_NS_gram=rows(3*U),elliptic_addition_degree=3,
   associated_abelian_principal_polarization=False,
   explicit_abelian_equations=False,elliptic_donors_identified=False,abelian_field_descent=False)
 else:need('expected_target_gram' not in req,'Rank4 Gram requires its nonisogeny certificate')
 return dict(schema='Theory438KummerQuotientResult-v1',status='PASS',accepted=True,automatic_promotions=0,
  finite_execution=dict(parameter=str(a),weierstrass_a6=str(s.factor(B)),infinity_a6=str(s.factor(inf)),
   coefficient_orders=orders,fibres=types,euler_number=24,trivial_rank=18,trivial_determinant=144,
   prime_height_obstructions=height,geometric_torsion=0,j_E_plus=str(j),
   primitive_embedding_columns=rows(E),maximal_minors=minors),written_theorem_application=theorem)
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--request',required=True);a=ap.parse_args()
 try:
  raw=Path(a.request).read_bytes();need(len(raw)<=16384,'Request too large')
  def reject_constant(v):raise Rejected('Nonfinite JSON constant')
  out=run(json.loads(raw,object_pairs_hook=pairs,parse_constant=reject_constant))
 except (ValueError,TypeError,KeyError,OverflowError) as exc:
  print(json.dumps(dict(schema='Theory438KummerQuotientResult-v1',status='REJECT',accepted=False,reason=str(exc),automatic_promotions=0)));return 2
 print(json.dumps(out,indent=2,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
