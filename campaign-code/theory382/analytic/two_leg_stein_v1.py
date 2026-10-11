"""Original-law centered Laplace features on two separately supplied sample legs."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
from sage.all import RealIntervalField,QQ
import argparse,json,runpy
P=Path(__file__).resolve().parent;ROOT=P.parents[2]
parser=runpy.run_path(str(P/'unequal_gamma_v1.py'));q=parser['q'];unique=parser['unique'];integer=parser['integer']
DEPENDENCY='campaign-code/theory381/analytic/original_damped_stein_v1.py'
EXPECTED='1671d3f678a204822c532147f0ef39e6ec7f880958c9d791c145c4a9bcce7273'
b=(ROOT/DEPENDENCY).read_bytes()
if sha256(b).hexdigest()!=EXPECTED:raise RuntimeError('pinned quadrature dependency changed')
jet=runpy.run_path(str(ROOT/DEPENDENCY))['jet'];R=RealIntervalField(160)
SCHEMA='Theory382TwoLegSteinInput-v1';OUT='Theory382TwoLegSteinOutput-v1'
def ri(x):return R(QQ(x.numerator)/x.denominator)
def enc(x):return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','clock','observers','left_samples','right_samples','subdivisions','cutoff_bits'} or d['schema']!=SCHEMA:raise ValueError('schema')
 u=q(d['clock']);n=integer(d['subdivisions'],8,128);cut=integer(d['cutoff_bits'],8,32)
 if not Q(1,64)<=u<=16:raise ValueError('clock')
 def seq(v,lo,hi,m):
  if not isinstance(v,list) or not 1<=len(v)<=m:raise ValueError('list count')
  z=list(map(q,v))
  if not all(lo<=x<=hi for x in z):raise ValueError('value domain')
  return z
 cs=seq(d['observers'],Q(1,64),64,6);xs=seq(d['left_samples'],0,1024,64);ys=seq(d['right_samples'],0,1024,64)
 if len(set(cs))!=len(cs):raise ValueError('distinct observers')
 ks=[jet(c,u,n,cut)[1] for c in cs]
 def features(z):return [[(ri(x)-k)*(-ri(c*x)).exp() for c,k in zip(cs,ks)] for x in z]
 hx,hy=features(xs),features(ys);left=[sum(row[i] for row in hx)/len(xs) for i in range(len(cs))];right=[sum(row[i] for row in hy)/len(ys) for i in range(len(cs))]
 cross=sum(a*b for a,b in zip(left,right));diag=sum(sum(v*v for v in row) for row in hx)/len(xs)
 return {'schema':OUT,'status':'checked','left_mean_features':list(map(enc,left)),'right_mean_features':list(map(enc,right)),'two_leg_cross_statistic':enc(cross),'same_sample_diagonal_average':enc(diag),'interpretation':'E cross = sum_c(E_nu h_c)^2 only for two independent identically distributed sample legs; true-law expectation is zero. Literal arrays cannot certify independence. Finite signed statistic may be negative.','characteristic_guard':'Only the continuum (or an analytic uniqueness set) of positive damping parameters identifies the law. A finite feature list does not.','native_ports':0,'automatic_promotions':0}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);ar=ap.parse_args()
 try:
  p=Path(ar.input)
  if p.stat().st_size>100000:raise ValueError('input byte bound')
  out=run(json.loads(p.read_text(),object_pairs_hook=unique))
 except (ValueError,TypeError,KeyError,ZeroDivisionError,OverflowError,UnicodeError,OSError,RecursionError) as e:
  print(json.dumps({'schema':OUT,'status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
 print(json.dumps(out,indent=2))
