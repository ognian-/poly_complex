"""Certified exact stationary Gamma-fraction correlation, including the hitting regime."""
from pathlib import Path
from fractions import Fraction as Q
from sage.all import RealIntervalField,QQ
import argparse,json,runpy,hashlib
HERE=Path(__file__).resolve().parent
# Local bounded grammar is a dependency, not a stochastic sampler.
parser=runpy.run_path(str(HERE/'unequal_gamma_v1.py'));q=parser['q'];unique=parser['unique'];integer=parser['integer']
R=RealIntervalField(160);SCHEMA='Theory382RadialCorrelationInput-v1';OUT='Theory382RadialCorrelationOutput-v1'
def ri(q):return R(QQ(q.numerator)/q.denominator)
def enc(x):return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','shape','rate','time','terms'} or d['schema']!=SCHEMA:raise ValueError('schema')
 A,b,t=map(q,(d['shape'],d['rate'],d['time']));n=integer(d['terms'],8,4096)
 if not Q(1,64)<=A<=32 or not Q(1,64)<=b<=32 or not 0<=t<=64 or t and not Q(1,1024)<=b*t<=64:raise ValueError('positive domain / clock budget')
 if t==0:F=R(1);tail=R(0);closed=R(1)
 else:
  r=(-ri(b*t)).exp();term=ri(A/(A+1))*r;S=R(0)
  for k in range(n):
   S+=term;term*=r*ri(Q(k+1)/(A+k+2))
  tail=term/(1-r);F=R(S.lower(),min(R(1).upper(),(S+tail).upper()));e=(ri(b*t)).exp()-1;closed=None
  if A==1:closed=1-e*((1+e)/e).log()
  elif A==2:closed=1-2*e+2*e**2*((1+e)/e).log()
  if closed is not None and F.intersection(closed) is None:raise ValueError('internal closed-form mismatch')
 return {'schema':OUT,'status':'checked','normalized_correlation':enc(F),'positive_series_tail_bound':enc(tail),'closed_form_check':None if closed is None else enc(closed),'zero_boundary':'accessible' if A<1 else 'inaccessible','first_right_derivative':'negative-infinity' if A<=1 else str(-A*b/(A-1)),'second_spectral_moment':'infinity' if A<=2 else str(A*A*b*b/((A-1)*(A-2))),'process_guard':'Stationary original independent Gamma diffusions. Fractions are read at positive deterministic times; no continuous angular extension through total zero is asserted.','formula':'A integral_0^1 v^A/(v+exp(rate*time)-1) dv','native_ports':0,'automatic_promotions':0}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);ar=ap.parse_args()
 try:
  p=Path(ar.input)
  if p.stat().st_size>100000:raise ValueError('input byte bound')
  out=run(json.loads(p.read_text(),object_pairs_hook=unique))
 except (ValueError,TypeError,KeyError,ZeroDivisionError,OverflowError,UnicodeError,OSError,RecursionError) as e:
  print(json.dumps({'schema':OUT,'status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
 print(json.dumps(out,indent=2))
