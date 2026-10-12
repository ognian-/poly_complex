"""Finite prefix implementation of an independently indexed fair-bit Erlang proposal.

Input prefixes are literal arithmetic data. Their joint fair-bit law is a separate
external premise; no seed or successful fixture is evidence for that premise.
"""
from common_v1 import *
from math import factorial
def run(d):
 keys={'schema','shapes','rates','total','bits','cut_bits','min_sum','attempts','prefixes','source_semantics'}
 if not isinstance(d,dict) or set(d)!=keys or d['schema']!='Theory383ErlangRejection-v1':raise ValueError('schema')
 if d['source_semantics']!='disjoint-coordinate-product-fair-bits-external-premise':raise ValueError('independence/fair-source premise')
 if not isinstance(d['shapes'],list) or not 2<=len(d['shapes'])<=8:raise ValueError('shape count')
 shapes=[integer(v,1,16) for v in d['shapes']];A=sum(shapes);n=len(shapes)
 if A>48:raise ValueError('total shape bound')
 if not isinstance(d['rates'],list) or len(d['rates'])!=n:raise ValueError('rates count')
 rates=list(map(rational,d['rates']));g=rational(d['total']);rho=rational(d['min_sum']);bits=integer(d['bits'],16,192);cut=integer(d['cut_bits'],2,48);K=integer(d['attempts'],1,256)
 if bits<cut+8 or not all(0<b<=64 for b in rates) or not 0<g<=16 or not Q(1,2**24)<=rho<=1:raise ValueError('parameter bounds')
 rows=d['prefixes'];M=2**bits;eta=Q(1,2**cut);delta=Q(A,2**(bits-cut));pd=2*delta/rho;cs=[g*(v-min(rates)) for v in rates];D=max(cs)
 if delta>rho:raise ValueError('prefix error exceeds normalization guard')
 if not isinstance(rows,list) or len(rows)!=K:raise ValueError('attempt rows')
 for row in rows:
  if not isinstance(row,list) or len(row)!=A+1:raise ValueError('row dimensions')
  for v in row:integer(v,0,M-1)
 status='attempt-budget-stop';answer=[Q(1)]+[Q(0)]*(n-1);history=[]
 for idx,row in enumerate(rows):
  if any(Q(v,M)<eta for v in row[:-1]):history.append('gamma-prefix-stop');continue
  zs=[];pos=0
  for a in shapes:
   z=R(0)
   for v in row[pos:pos+a]:z-=R(ri(Q(v,M)).lower(),ri(Q(v+1,M)).upper()).log()
   zs.append(z);pos+=a
  s=sum(zs)
  if s.lower()<ri(rho).upper():history.append('normalization-stop');continue
  ps=[z/s for z in zs];accept=(-sum(ri(c)*p for c,p in zip(cs,ps))).exp();u=R(ri(Q(row[-1],M)).lower(),ri(Q(row[-1]+1,M)).upper())
  if u.upper()<accept.lower():
   mid=[Q(str(z.center().exact_rational())) for z in zs];sm=sum(mid);answer=[z/sm for z in mid];status='accepted';history.append('accept');break
  if u.lower()>=accept.upper():history.append('reject')
  else:history.append('unresolved-decision-stop')
 beta=R(K)*ri(A*eta+(2*rho)**A/factorial(A)+Q(1,M)+D*pd+Q(1,2**140))+(1-(-ri(D)).exp())**K
 beta=R(min(R(1).lower(),beta.lower()),min(R(1).upper(),beta.upper()))
 ferr=4*ri(g*g)*(ri(pd)+beta)
 return dict(status=status,conditional_simplex_sample=list(map(str,answer)),scaled_sample=[str(g*z) for z in answer],attempt_history=history,prefix_bits_consumed_bound=K*(A+1)*bits,coupling_bad_probability_bound=enc(beta),good_event_simplex_l1_error=str(pd),fisher_quadratic_observer_error_bound=enc(ferr),fisher_observer='g^2 Var(v.P), |v_i|<=1; unshifted partition Hessian',law_scope='positive integer shapes; arbitrary supplied positive rational unequal rates',failed_and_unresolved_events_counted=True,normalizer='rejection acceptance probability retained; no conditioning on successful prefixes',source_provenance='literal prefixes do not certify external iid fair-bit premise')
if __name__=='__main__':cli(run)
