"""Strict independently labelled three-Gamma dependence contract."""
import json,sys
from fractions import Fraction as F

def run(d):
 if set(d)!={'schema','a','b','c','streams','declare_independent','input_law'} or d['schema']!='Theory391SharedGamma-v1':raise ValueError('strict schema/fields')
 if not all(isinstance(d[k],str)for k in ['a','b','c']):raise ValueError('rational string shapes required')
 a,b,c=[F(d[k])for k in ['a','b','c']]
 if not 0<a<=10 or not 1<b<=10 or not 1<c<=10:raise ValueError('finite first cross moment needs a>0,b>1,c>1')
 if d['streams']!={'X':['A','B'],'Y':['A','C']} or type(d['declare_independent'])is not bool or d['input_law']!='independent-unit-rate-Gamma-A-B-C':raise ValueError('exact law and shared stream labels required')
 cov=a/((b-1)*(c-1))
 if d['declare_independent']:raise ValueError('shared numerator gives strictly positive covariance; independent-output claim rejected')
 return dict(status='checked-shared-Gamma-ratio-law',means=[str(a/(b-1)),str(a/(c-1))],cross_moment=str(a*(a+1)/((b-1)*(c-1))),covariance=str(cov),marginals=['BetaPrime(a,b)','BetaPrime(a,c)'],dependence='shared A retained',marginal_second_moments_finite=[b>2,c>2],cross_covariance_does_not_assert_finite_L2=True,native_composition=False,physical_access_supplied=False,automatic_promotions=0)
def load(p):
 def pairs(xs):
  d={}
  for k,v in xs:
   if k in d:raise ValueError('duplicate key')
   d[k]=v
  return d
 return json.load(open(p),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('nonfinite JSON')))
if __name__=='__main__':
 try:print(json.dumps(run(load(sys.argv[1])),indent=2))
 except Exception as e:print(json.dumps(dict(status='rejected',error=str(e),automatic_promotions=0)));sys.exit(2)
