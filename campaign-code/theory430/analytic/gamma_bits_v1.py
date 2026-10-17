"""Positive incomplete-Gamma CDF plus guarded fresh-uniform comparison tail."""
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(256)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','shape','x','precision','fresh_independent_uniform'}or z['schema']!='Theory430GammaBitsRequest-v1'or z['receiver']!='original-positive-Gamma-CDF-fresh-unread-uniform-comparison':raise ValueError('exact Gamma CDF comparison receiver required')
 a=rational(z['shape'],QQ,QQ(1)/8,8);x=rational(z['x'],QQ,QQ(1)/1024,16);m=z['precision']
 if type(m)is not int or not 8<=m<=96 or z['fresh_independent_uniform']is not True:raise ValueError('precision8..96 and an explicitly fresh independent uniform required')
 term=QQ(1);total=term;j=0;factor=R(x)**a*(-R(x)).exp()/R(a+1).gamma()
 while True:
  j+=1;term*=x/(a+j);total+=term;ratio=x/(a+j+1)
  if ratio<1:
   tail=term*ratio/(1-ratio)
   if (factor*tail).upper()<QQ(1)/2**(m+4):break
  if j>1000:raise ValueError('positive series budget exhausted')
 P=factor*R(total,total+tail-total) # symmetric conservative radiusfactor*tail
 lo=QQ(P.lower());hi=QQ(P.upper());assert lo>0 and hi<1 and hi-lo<QQ(1)/2**(m+2)
 # Prefix ambiguity: true independent U lies within one U-bin plus CDF width of threshold.
 ambiguity=QQ(4)/2**m
 return dict(schema='Theory430GammaBitsOutput-v1',status='PASS',request=z,CDF_interval=[str(lo),str(hi)],positive_series_terms=j,maximum_exact_coefficient_bits=max(term.numerator().nbits(),term.denominator().nbits(),total.numerator().nbits(),total.denominator().nbits()),series_tail_bound=str(factor*tail),fresh_uniform_prefix_ambiguity_bound=str(ambiguity),all_precision_tail='Given any retained history H and rationalpositive thresholdx measurable inH, if U is conditionally freshuniform independent ofH, then Pr(N>m|H)<=min(1,4*2^-m) when CDF width<=2^(-m). Therefore all moments of comparison precisionN are finite uniformly inH.',hostile_dependency='If the threshold is chosen from the sameU so thatP(a,x)=U, every comparison stays tied. Freshness cannot be replaced by unconditional uniform marginal or a retained dependent selector.',arithmetic_scope='Exact rational positive-series coefficients and certified specialfunction prefactor are callable. Arbitrary rational Gamma-prefactor bit complexity, unbounded randomx, complete inverseGamma/Beta sampler and physicalclock remain.',source='https://dlmf.nist.gov/8.7.E1',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
