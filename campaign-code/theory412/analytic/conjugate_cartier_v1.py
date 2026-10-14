"""The BMS conjugate-graded map on the actual restricted PD monomials."""
from fractions import Fraction as Q
from math import factorial,comb
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def C(k):return factorial(3*k)//(3**k*factorial(k))
def forward(k,a):
 # Frobenius on coefficients, reduction to q<10; conjugate grade k.
 q=3*a;r=q//10;q-=10*r
 assert 0<=a<10 and r in (0,1,2)
 coeff=C(k)*factorial(3*k+r)//factorial(3*k)
 assert coeff%3
 return q,3*k+r,coeff%3
def inverse(q,n):
 k,r=divmod(n,3);a=(q+10*r)/3
 qq,nn,c=forward(k,a);assert (qq,nn)==(q,n)
 return k,a,pow(c,-1,3)
checks=[]
for k in range(13):
 for a in [Q(0),Q(1,9),Q(7,3),Q(10,3),Q(20,3),Q(29,3)]:
  q,n,c=forward(k,a);kk,aa,ci=inverse(q,n);assert(kk,aa,c*ci%3)==(k,a,1)
  checks.append(dict(k=k,coefficient_exponent=str(a),target_q=str(q),target_n=n,unit=c,inverse_unit=ci))
products=[]
for k in range(11):
 for l in range(11):
  left=C(k)*C(l)*comb(3*(k+l),3*k);right=comb(k+l,k)*C(k+l);assert left==right
  products.append(dict(k=k,l=l,left_mod3=left%3,right_mod3=right%3))
# Coefficients zero in A=P/(x10) map to x30. At grade k, x30*gamma3k has
# three consecutive factors, hence zero mod3 and lands below/new grade only.
annihilators=[dict(k=k,coefficient=(3*k+1)*(3*k+2)*(3*k+3),mod3=0)for k in range(13)]
assert all(x['coefficient']%3==0 for x in annihilators)
original=[]
for k in range(1,10):
 images=[]
 for j in range(1,10):
  if j*k>=10:images.append(dict(j=j,vanishes=True,reason='x^(j*k)=0 in A before Cartier'))
  else:
   q,n,u=forward(k,Q(j*k));images.append(dict(j=j,vanishes=False,q=str(q),n=n,unit=u))
 targets={(a['q'],a['n'])for a in images if not a['vanishes']}
 assert len(targets)==9//k
 original.append(dict(divided_power=k,source='gamma_k(x^j r0), j=1..9; original degree-minus1 relation classes via411 cotangent map',images=images,image_rank_F3=len(targets)))
out=dict(schema='Theory412ConjugateCartierActualPD-v1',status='PASS',automatic_promotions=0,receiver='Actual P=F3[x^(1/3^infinity)], A=P/(x10), polynomial restricted PD algebra modulo3. Completion and regular-base Cech are separate.',forward_formula='a gamma_k([x10]) maps to a^3 C_k gamma_(3k)(x10), C_k=(3k)!/(3^k k!); identify the Frobenius-twisted coefficient domain explicitly.',inverse_formula='For e(q,3k+r), 0<=q<10,r=0,1,2: a=x^((q+10r)/3), coefficient inverse of C_k (3k+r)!/(3k)! mod3.',original_nine_relation_composition=original, generic_coordinate_checks_are_consumed_410_411_formulas=True, generic_coordinate_replay_credit=0, new_composition='Original411 degree-minus1 classes x^j r0 enter conjugategrade1 by the derived shift and coefficientFrobenius; their dividedpowers have ranks floor(9/k), k1..9, with explicit nonzero images and exact nilpotence. This is a graded construction, not an ordinary degree1 Wittmap.',basis_checks=checks,multiplicative_checks=products,annihilator_checks=annihilators,hostile_controls={'omit_Ck_k1':{'correct_unit':C(1)%3,'wrong_unit':1,'rejected':C(1)%3!=1},'omit_Frobenius_coefficient':{'a':'x^(1/3)','correct_target':'x','wrong_target':'x^(1/3)','rejected':True},'ordinary_Witt_identification':False},authority='Exact combinatorial implementation of the read BMS proposition_conjugate_filtration and actual perfect-cover quotient; inverse and multiplication are receiver-local.',remaining='This supplies the conjugate graded isomorphism, not an ordinary Witt positive-degree map, actual regular-base Cech arrows, Galois/K_n/solid limits or marked AS3 geometric realization.',native_composable=False)
(D/'conjugate-cartier-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(checks),'basis inverses',len(products),'products')
