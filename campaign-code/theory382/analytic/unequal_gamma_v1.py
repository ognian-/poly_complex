"""Exact rational Taylor certificates for a fixed-total unequal-rate Gamma law."""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial
import argparse,json,re
SCHEMA='Theory382UnequalGammaInput-v1'; OUT='Theory382UnequalGammaOutput-v1'
def q(s):
 if not isinstance(s,str) or len(s)>80 or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',s):raise ValueError('bounded rational literal')
 return Q(s)
def integer(n,lo,hi):
 if type(n) is not int or not lo<=n<=hi:raise ValueError('integer resource bound')
 return n
def rising(a,n):
 r=Q(1)
 for j in range(n):r*=a+j
 return r
def moments(a,c,n):
 coeff=[Q(1)]+[Q(0)]*n
 for ai,ci in zip(a,c):
  local=[rising(ai,k)*ci**k/factorial(k) for k in range(n+1)]
  coeff=[sum(coeff[j]*local[k-j] for j in range(k+1)) for k in range(n+1)]
 A=sum(a);return [factorial(k)*coeff[k]/rising(A,k) for k in range(n+1)]
def bounds(a,c,n):
 m=moments(a,c,n+1); upper=sum((-1)**k*m[k]/factorial(k) for k in range(n+1));lower=upper-m[n+1]/factorial(n+1)
 return max(Q(0),lower),min(Q(1),upper)
def exp_bounds(x,n):
 hi=sum((-x)**k/factorial(k) for k in range(n+1));return max(Q(0),hi-x**(n+1)/factorial(n+1)),min(Q(1),hi)
def pair(v):return [str(v[0]),str(v[1])]
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','shapes','rates','total','order','proposal_intervals','uniform_interval'} or d['schema']!=SCHEMA:raise ValueError('schema')
 if not isinstance(d['shapes'],list) or not isinstance(d['rates'],list) or not 2<=len(d['shapes'])==len(d['rates'])<=4:raise ValueError('dimension')
 a=list(map(q,d['shapes']));b=list(map(q,d['rates']));g=q(d['total']);n=integer(d['order'],4,40)
 if n%2 or not all(Q(1,64)<=z<=16 for z in a+b) or not Q(1,64)<=g<=16:raise ValueError('positive domain and even order')
 c=[g*(bi-min(b)) for bi in b];D=max(c)
 if D>8:raise ValueError('tilt spread budget')
 z=bounds(a,c,n)
 if z[0]<=0:return {'schema':OUT,'status':'budget-stop-normalizer-unresolved','reason':'Taylor lower bound unresolved; increase order','normalizer':pair(z),'automatic_promotions':0}
 A=sum(a); means=[];second=[]
 for i in range(len(a)):
  aa=a.copy();aa[i]+=1;v=bounds(aa,c,n);means.append((a[i]/A*v[0]/z[1],a[i]/A*v[1]/z[0]));row=[]
  for j in range(len(a)):
   aaa=aa.copy();aaa[j]+=1;v=bounds(aaa,c,n);m=a[i]*(a[j]+(i==j))/(A*(A+1));row.append((m*v[0]/z[1],m*v[1]/z[0]))
  second.append(row)
 ps=d['proposal_intervals'];us=d['uniform_interval'];decision='no-proposal-supplied';acc=None
 if ps is not None or us is not None:
  if not isinstance(ps,list) or len(ps)!=len(a) or not isinstance(us,list) or len(us)!=2:raise ValueError('proposal and uniform intervals required together')
  pp=[]
  for v in ps:
   if not isinstance(v,list) or len(v)!=2:raise ValueError('interval schema')
   l,h=map(q,v)
   if not 0<=l<=h<=1:raise ValueError('simplex interval bounds')
   pp.append((l,h))
  if not sum(v[0] for v in pp)<=1<=sum(v[1] for v in pp):raise ValueError('simplex enclosure')
  ul,uh=map(q,us)
  if not 0<=ul<=uh<=1:raise ValueError('uniform interval')
  tl=sum(ci*v[0] for ci,v in zip(c,pp));th=sum(ci*v[1] for ci,v in zip(c,pp));acc=(exp_bounds(th,n)[0],exp_bounds(tl,n)[1])
  decision='accept' if uh<acc[0] else 'reject' if ul>acc[1] else 'refine'
 cov=[[(second[i][j][0]-means[i][1]*means[j][1],second[i][j][1]-means[i][0]*means[j][0]) for j in range(len(a))] for i in range(len(a))]
 return {'schema':OUT,'status':'checked','normalizer':pair(z),'tilt_coefficients':list(map(str,c)),'mean_fraction_intervals':list(map(pair,means)),'second_fraction_intervals':[[pair(v) for v in row] for row in second],'unshifted_log_partition_rate_hessian_intervals':[[pair((g*g*v[0],g*g*v[1])) for v in row] for row in cov],'proposal_decision':decision,'acceptance_interval':None if acc is None else pair(acc),'shifted_normalizer_derivative_guard':'Z uses b-min(b), nondifferentiable at minimum ties; reported covariance Hessian is for unshifted log partition, globally smooth.', 'distribution':'fixed-total conditional density proportional to Dirichlet(a) exp(-sum c_i p_i)','fair_bit_guard':'Decision is sound for supplied valid proposal/U enclosures. No ideal proposal, bit source or independence is certified by input literals.','automatic_promotions':0,'native_ports':0}
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);ar=ap.parse_args()
 try:
  p=Path(ar.input)
  if p.stat().st_size>100000:raise ValueError('input byte bound')
  out=run(json.loads(p.read_text(),object_pairs_hook=unique))
 except (ValueError,TypeError,KeyError,ZeroDivisionError,OverflowError,UnicodeError,OSError,RecursionError) as e:
  print(json.dumps({'schema':OUT,'status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
 print(json.dumps(out,indent=2))
