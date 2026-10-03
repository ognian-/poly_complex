"""Exact finite response/moment guards; not a stochastic CLT certificate."""
import hashlib
import itertools
import json
from fractions import Fraction as F
from pathlib import Path
from math import sinh

def mul(a,b):
 return [[sum((a[i][k]*b[k][j] for k in range(len(b))),F(0))
          for j in range(len(b[0]))] for i in range(len(a))]
def transpose(a):
 return [list(x) for x in zip(*a)]
def inv2(a):
 d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
 assert d!=0
 return [[a[1][1]/d,-a[0][1]/d],[-a[1][0]/d,a[0][0]/d]]
def scale(a,s):
 return [[s*x for x in row] for row in a]
H=[[F(2),F(0)],[F(0),F(4)]]
Sigma=[[F(3),F(1)],[F(1),F(2)]]
A=[[F(1),F(1)],[F(0),F(2)]]
Hi,Ai=inv2(H),inv2(A)
C=scale(mul(mul(Hi,Sigma),Hi),F(4))
Hp=mul(mul(transpose(Ai),H),Ai)
Sp=mul(mul(transpose(Ai),scale(Sigma,F(4))),Ai)
new=mul(mul(inv2(Hp),Sp),inv2(Hp))
transport=mul(mul(A,C),transpose(A))
assert new==transport
wrong=mul(mul(Hi,Sigma),Hi)
assert scale(wrong,F(4))==C and wrong!=C
singular=[[F(1),F(1)],[F(1),F(1)]]
assert singular[0][0]*singular[1][1]-singular[0][1]*singular[1][0]==0

# Independent random factors, exact finite enumeration of their product mean.
factors=[(F(1,5),F(9,10)),(F(4),F(1,10))]
q=sum((l*p for l,p in factors),F(0))
s2=sum((l*l*p for l,p in factors),F(0))
assert q<1 and s2>1
product_tests=0
for n in range(1,6):
 mean=F(0)
 for outcomes in itertools.product(factors,repeat=n):
  weight=F(1)
  product=F(1)
  for l,p in outcomes:
   weight*=p
   product*=l
  mean+=weight*product
 assert mean==q**n
 product_tests+=1
# Reuse one random factor: E L² != (E L)².
assert s2!=q*q
# Affine nonnegative perpetuity X= L X'+1 has finite first mean1/(1-q).
# IF a finite second moment V existed, independence would impose
# (1-E L²)V=2 E L E X+1; left<=0, right>0, contradiction.
mean_x=1/(1-q)
rhs=2*q*mean_x+1
assert 1-s2<0 and rhs>0

rates=[]
for p in [F(1,4),F(1,2),F(3,4),F(1)]:
 exponent=p+F(1,2)
 rates.append({"alpha_power":str(p),"weighted_power":str(exponent),
               "p_series_summable":exponent>1})
assert rates[0]["p_series_summable"] is False
assert rates[1]["p_series_summable"] is False
assert rates[2]["p_series_summable"] is True
for qfix in [F(1,4),F(1,2),F(3,4)]:
 partial=sum((qfix**n for n in range(1,21)),F(0))
 assert partial<qfix/(1-qfix)
# Labelled numerical sanity only: finite-radius negative-curvature exp
# growth already increases; no finite global upper bound is inferred.
assert sinh(4)/4>sinh(2)/2>1

j={
 "schema":"SeptemberFiniteGuardControls-v1","phase":"PhaseGD",
 "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
 "covariance_transport":[[str(x) for x in row] for row in transport],
 "factor_four_hostile_passed":True,"singular_hessian_rejected":True,
 "independent_product_mean_checks":product_tests,
 "average_L":str(q),"average_L_squared":str(s2),
 "correlated_reuse_hostile_passed":True,
 "conditional_second_moment_contradiction_rhs":str(rhs),
 "polynomial_rate_guards":rates,"geometric_rate_checks":3,
 "negative_curvature_global_bound_numerical_sanity":True,
 "automatic_promotions":0,"native_checker_calls":0,
 "scope":"Exact rational covariance/chart transport and finite product arithmetic, a displayed conditional affine second-moment contradiction, elementary p-series gates and labelled curvature-growth sanity. No Frechet CLT, geometric comparison or source theorem independently certified."
}
print(json.dumps(j,indent=2))

