"""Rational elementary log/power port with explicit work and integer-size receipts."""
from fractions import Fraction as Q
from service_common_v2 import run
import re
def rational(s,Q,lo,hi):
 if type(s)is not str or len(s)>48 or re.fullmatch(r"-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?",s)is None:raise ValueError("canonical rational string required")
 q=Q(s)
 if str(q)!=s or not lo<=q<=hi or q.denominator>1000000:raise ValueError("rational outside service bounds")
 return q
import math
MAXBITS=0;OPS=0
def note(*xs):
 global MAXBITS,OPS
 OPS+=len(xs)
 for x in xs:MAXBITS=max(MAXBITS,x.numerator.bit_length(),x.denominator.bit_length())
def log_interval(x,j):
 k=0;m=x
 while m<1:m*=2;k+=1
 z=(m-1)/(m+1);eps=Q(1,2**j);N=1
 while Q(9*(k+1),4*3**(2*N+1))>eps:N+=1
 def series(q):
  value=Q(0);term=q
  for i in range(N):value+=2*term/(2*i+1);term*=q*q;note(value,term)
  tail=2*q**(2*N+1)/((2*N+1)*(1-q*q));note(tail);return value,value+tail
 lo,hi=series(z);l2,h2=series(Q(1,3));return(lo-k*h2,hi-k*l2),dict(range_reduction=k,terms_per_series=N)
def expminus(x,j):
 k=0;y=x
 while y>1:y/=2;k+=1
 N=2
 while Q(2**k,math.factorial(N+1))>Q(1,2**j):N+=1
 term=Q(1);s=Q(1)
 for n in range(1,N+1):term*=-y/n;s+=term;note(term,s)
 tail=abs(term*y/(N+1));lo=max(Q(0),s-tail);hi=min(Q(1),s+tail)
 for _ in range(k):lo*=lo;hi*=hi;note(lo,hi)
 return(lo,hi),dict(squarings=k,Taylor_terms=N)
def evaluate(z):
 global MAXBITS,OPS
 MAXBITS=0;OPS=0
 if type(z)is not dict or set(z)!={'schema','receiver','dyadic_numerator','dyadic_bits','power','precision'}or z['schema']!='Theory429ElementaryBitsRequest-v1'or z['receiver']!='actual-GEM-positive-real-log-and-power-port':raise ValueError('exact elementary GEM port required')
 p=z['dyadic_numerator'];m=z['dyadic_bits'];j=z['precision'];theta=rational(z['power'],Q,Q(1,4),Q(4))
 if any(type(v)is not int for v in[p,m,j])or not 2<=m<=32 or not 1<=p<2**m or not 4<=j<=64:raise ValueError('literal dyadic0<U<1,bits2..32,precision4..64 required')
 U=Q(p,2**m);logs,lc=log_interval(U,j+8);xlo=-theta*logs[1];xhi=-theta*logs[0];left,el=expminus(xhi,j+8);right,er=expminus(xlo,j+8);bounds=[left[0],right[1]];assert bounds[1]-bounds[0]<=Q(1,2**(j+2))
 den=2**(j+4);bounds=[Q((bounds[0]*den).__floor__(),den),Q((bounds[1]*den).__ceil__(),den)];assert bounds[1]-bounds[0]<=Q(1,2**j)
 return dict(schema='Theory429ElementaryBitsOutput-v1',status='PASS',request=z,log_enclosure=list(map(str,logs)),power_enclosure=list(map(str,bounds)),actual_log_work=lc,actual_exponential_work=[el,er],rational_operations_observed=OPS,largest_integer_bits_observed=MAXBITS,log_complexity='With input bitlengthL, k<=L and N=O(j+log(k+1)); denominator divides b^(2N+1)*product_(i<N)(2i+1), so integer lengths are O(N*(L+logN)).',power_complexity='Reduce x=theta*(-logU) to y=x/2^k<=1. Taylor error after repeated squaring is <=2^k/(N+1)!; N<=j+k+10 suffices, and2^k<=2max(1,x). Integer sizes and arithmetic operation counts are polynomial in input bitlength,precision and E=-logU.',stopped_cost='The actual reciprocal-prefix envelope is polynomial in j,E,log^+(1/E); both E and log^+(1/E) have exponential tails. All polynomial cost moments exist. Cauchy-Schwarz with the existing geometric attempt tail therefore gives finite stopped expected arithmetic cost for these log/power ports without a stopping independence assumption.',source='DLMF4.6.4 real positive atanh-log series; exponential Taylor remainder is derived directly.',remaining='This covers elementary log/power evaluation at the retained rational arguments and its source-prefix amplification, not Gamma-CDF near-boundary comparison complexity, full inverse Gamma/Beta acceptance costs, native unbounded execution or the physical recorder clock.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
