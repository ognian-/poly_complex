"""Reviewed v2: fixed-bit rational Gamma envelope; bounded literal parsing.
Sage directed elementary arithmetic is refined independently of random bits.
The tool's external wall-time/resource failures are not probabilistic claims.
"""
from fractions import Fraction as Q
from sage.all import QQ, RealIntervalField
from pathlib import Path
import argparse,json,random,math,re

def q(x):
 # Reject exponent/decimal syntax and excessive representations BEFORE int or Fraction.
 if isinstance(x,bool) or not isinstance(x,(str,int)):
  raise ValueError('rational literal required')
 if isinstance(x,int):
  if abs(x).bit_length()>512:raise ValueError('rational size')
  return Q(x)
 if not 1<=len(x)<=200 or re.fullmatch(r'[+-]?[0-9]+(?:/[0-9]+)?',x) is None:
  raise ValueError('bounded integer/fraction literal required; no decimal or exponent')
 parts=x.split('/')
 for part in parts:
  if len(part.lstrip('+-').lstrip('0'))>155:raise ValueError('rational size')
 numerator=int(parts[0]);denominator=int(parts[1]) if len(parts)==2 else 1
 if denominator==0:raise ValueError('zero denominator')
 if max(abs(numerator).bit_length(),denominator.bit_length())>512:
  raise ValueError('rational size')
 return Q(numerator,denominator)

def certify(fn,target,start=256):
 p=start
 while True:
  R=RealIntervalField(p);v=fn(R)
  if v.lower()>=0 and v.upper()<=R(QQ(target.numerator)/target.denominator).lower():return Q(0),target,p
  lo=Q(str(v.lower().exact_rational()));hi=Q(str(v.upper().exact_rational()))
  if hi-lo<=target:return lo,hi,p
  p*=2

def rat(R,x):return R(QQ(x.numerator)/x.denominator)
def union_expr(fn,l,h,eps):
 # Monotonicity is supplied by caller; evaluate endpoints separately so
 # wrapping cannot masquerade as a uniform-probability failure.
 a=certify(lambda R:fn(R,rat(R,l)),eps);b=certify(lambda R:fn(R,rat(R,h)),eps)
 return min(a[0],b[0]),max(a[1],b[1]),max(a[2],b[2])

def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','components','bits','cutoff_bits','max_attempts','absolute_error','seed'} or d['schema']!='Theory380FixedBitGammaInput-v1':raise ValueError('schema')
 for k in ['bits','cutoff_bits','max_attempts','seed']:
  if isinstance(d[k],bool) or not isinstance(d[k],int):raise ValueError('integer '+k)
 B,r,K,seed=d['bits'],d['cutoff_bits'],d['max_attempts'],d['seed'];tol=q(d['absolute_error'])
 if not 64<=B<=2048 or not 1<=r<=B//2 or not 1<=K<=256 or not 0<=seed<2**64 or not Q(1,2**128)<=tol<=1:raise ValueError('resource range')
 cs=d['components']
 if not isinstance(cs,list) or not 1<=len(cs)<=1024:raise ValueError('components')
 parsed=[]
 for c in cs:
  if not isinstance(c,dict) or set(c)!={'label','shape','rate'} or not isinstance(c['label'],str) or len(c['label'])>100:raise ValueError('component schema')
  a,b=q(c['shape']),q(c['rate'])
  if not Q(1,2**128)<=a<=32 or not Q(1,2**128)<=b<=2**128:raise ValueError('shape/rate range')
  parsed.append((a,b,c['label']))
 if len({x[2] for x in parsed})!=len(parsed) or sum(math.ceil(a) for a,b,l in parsed)>2048:raise ValueError('labels/factor budget')
 h=Q(1,2**B);delta=Q(1,2**r);eps=h;maxwidth=Q(0);failure=Q(0);fractionals=0
 for a,b,label in parsed:
  m=int(a);f=a-m;maxwidth+=m*(h/delta+2*eps)/b;failure+=m*delta
  if f:
   L=max(1/f,1/delta);maxwidth+=(L*h+2*eps)/b
   # Every attempted choose,U,V triple is preallocated in the ideal coupling.
   failure+=K*(delta+2*h+eps+2*h+L*h+4*eps);fractionals+=1
 if maxwidth>tol:raise ValueError('bits do not certify requested output width')
 failure+=fractionals*Q(3,4)**K
 def upward_dyadic(x,n):return Q((x.numerator*2**n+x.denominator-1)//x.denominator,2**n)
 bound=min(Q(1),upward_dyadic(failure,256))
 published_width=upward_dyadic(maxwidth,B+256)
 if published_width>tol:published_width=maxwidth
 rng=random.Random(seed);stats={'uniforms':0,'proposals':0,'max_arithmetic_precision':0};rows=[];total=[Q(0),Q(0)]
 def uniform():
  stats['uniforms']+=1;k=rng.getrandbits(B);return Q(k,2**B),Q(k+1,2**B)
 def calc(fn,l,u):
  z=union_expr(fn,l,u,eps);stats['max_arithmetic_precision']=max(stats['max_arithmetic_precision'],z[2]);return z[:2]
 def finish(status,reason=None):
  return {'schema':'Theory380FixedBitGammaOutput-v1','status':status,'reason':reason,'sample_interval':[str(x) for x in total] if status=='checked-enclosed-sample' else None,'component_intervals':rows,'fair_bit_failure_union_bound':str(bound),'certified_max_total_width':str(published_width),'requested_absolute_error':str(tol),'cost':stats,'bits_per_uniform':B,'cutoff':str(delta),'probability_scope':'independent infinite fair bits coupled to fixed prefixes; bit ambiguity/cutoff and rejection exhaustion covered; external process timeout, arithmetic library failure and hardware errors excluded','successful_output_conditional_Gamma_claimed':False,'physical_radius_clipping':False,'random_source':'seeded Python PRNG gives reproducibility only','semantic_executable':False,'native_ports':0,'automatic_promotions':0}
 for a,b,label in parsed:
  comp=[Q(0),Q(0)];m=int(a);f=a-m
  for _ in range(m):
   l,u=uniform()
   if l<delta:return finish('budget-stop','uniform below certified cutoff')
   x=calc(lambda R,z:-z.log(),l,u)
   for j in range(2):comp[j]+=x[j]
  if f:
   threshold=certify(lambda R:1/(1+rat(R,f)*(-R(1)).exp()),eps);stats['max_arithmetic_precision']=max(stats['max_arithmetic_precision'],threshold[2])
   for k in range(K):
    stats['proposals']+=1;c0,c1=uniform();l,u=uniform();v0,v1=uniform()
    if l<delta:return finish('budget-stop','uniform below certified cutoff')
    if c1<threshold[0]:branch=0
    elif c0>threshold[1]:branch=1
    else:return finish('budget-stop','branch comparison ambiguity')
    if branch==0:
     x=calc(lambda R,z:(z.log()/rat(R,f)).exp(),l,u)
     acceptance=calc(lambda R,z:(-(z.log()/rat(R,f)).exp()).exp(),l,u)
    else:
     x=calc(lambda R,z:1-z.log(),l,u)
     acceptance=calc(lambda R,z:((rat(R,f)-1)*(1-z.log()).log()).exp(),l,u)
    if v1<acceptance[0]:
     for j in range(2):comp[j]+=x[j]
     break
    if v0>acceptance[1]:continue
    return finish('budget-stop','acceptance comparison ambiguity')
   else:return finish('budget-stop','rejection attempt budget')
  comp=[x/b for x in comp]
  for j in range(2):total[j]+=comp[j]
  rows.append({'label':label,'shape':str(a),'rate':str(b),'interval':[str(x) for x in comp]})
 assert total[1]-total[0]<=maxwidth
 return finish('checked-enclosed-sample')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
 try:o=run(json.loads(Path(args.input).read_text()))
 except (ValueError,KeyError,TypeError,ZeroDivisionError) as e:print(json.dumps({'schema':'Theory380FixedBitGammaOutput-v1','status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
 print(json.dumps(o,indent=2))
