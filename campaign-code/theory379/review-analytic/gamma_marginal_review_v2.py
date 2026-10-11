"""General rational-shape Gamma sum, interval rejection; requires Sage MPFI.
Every accepted sample encloses the infinite-fair-bit construction. A seeded
PRNG is reproducibility, not physical randomness. Budget stop is explicit.
"""
from sage.all import RealIntervalField, QQ
from fractions import Fraction as Q
from pathlib import Path
import json,argparse,random,time,math
R=RealIntervalField(256)

def q(x):
 if isinstance(x,bool) or not isinstance(x,(str,int)) or len(str(x))>200:raise ValueError('rational input')
 v=Q(x)
 if max(abs(v.numerator).bit_length(),v.denominator.bit_length())>512:raise ValueError('rational budget')
 return v

def interval(x):x=Q(x);return R(x.numerator)/x.denominator

def ends(x):return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]

class Lazy:
 def __init__(self,rng,stats):self.rng=rng;self.stats=stats;self.n=0;self.k=0;self.refine()
 def refine(self):
  if self.n>=256:raise RuntimeError('uniform refinement budget')
  self.k=(self.k<<32)+self.rng.getrandbits(32);self.n+=32;self.stats['bits']+=32
 def value(self):return R(QQ(self.k)/2**self.n,QQ(self.k+1)/2**self.n)

def positive_uniform(rng,stats):
 u=Lazy(rng,stats)
 while u.k==0:u.refine()
 return u

def exponential(rng,stats):
 u=positive_uniform(rng,stats);return -u.value().log(),u

def component(a,rate,rng,stats,tol,attempts):
 m=a.numerator//a.denominator;f=a-m
 records=[];total=R(0)
 # Independent integer Gamma factors; refine to the requested output error.
 for _ in range(m):
  x,u=exponential(rng,stats)
  while QQ(x.absolute_diameter().exact_rational())>QQ(rate.numerator)*tol.numerator/(QQ(rate.denominator)*tol.denominator):u.refine();x=-u.value().log()
  total+=x;records.append({'type':'exponential','bits':u.n})
 if f:
  # Envelope h=x^(f-1) on (0,1), h=exp(-x) on [1,infinity).
  # Integral H=1/f+exp(-1); select first branch with 1/(1+f/e).
  first=1/(1+interval(f)*(-R(1)).exp())
  for attempt in range(1,attempts+1):
   stats['proposals']+=1;choose=Lazy(rng,stats)
   while True:
    c=choose.value()
    if c.upper()<first.lower():branch=0;break
    if c.lower()>first.upper():branch=1;break
    choose.refine()
   u=positive_uniform(rng,stats);v=Lazy(rng,stats)
   while True:
    z=u.value()
    if branch==0:
     logx=z.log()/interval(f)
     # Tiny values get a controlled positive interval, avoiding huge rational denominators.
     if logx.upper()<interval(tol*rate/4).log().lower():x=R(0,interval(tol*rate/4).upper());accept=(-x).exp()
     else:x=logx.exp();accept=(-x).exp()
    else:x=1-z.log();accept=((interval(f)-1)*x.log()).exp()
    vv=v.value()
    if vv.upper()<accept.lower():ok=True;break
    if vv.lower()>accept.upper():ok=False;break
    u.refine();v.refine()
   if not ok:continue
   while QQ(x.absolute_diameter().exact_rational())>QQ(rate.numerator)*tol.numerator/(QQ(rate.denominator)*tol.denominator):
    u.refine();z=u.value();x=(z.log()/interval(f)).exp() if branch==0 else 1-z.log()
   total+=x;records.append({'type':'fractional-envelope','fractional_shape':str(f),'branch':branch,'attempts':attempt,'uniform_bits':u.n,'acceptance_bits':v.n,'acceptance_lower_bound':'1/4'})
   break
  else:raise RuntimeError('rejection attempt budget')
 return total/interval(rate),records

def run(d):
 started=time.perf_counter()
 if not isinstance(d,dict) or d.get('schema')!='Theory379GammaMarginalInput-v1' or set(d)-{'schema','components','seed','absolute_error','max_attempts','receiver','external_error_certificate'}:raise ValueError('schema or fields')
 cs=d['components'];seed=d['seed'];attempts=d['max_attempts'];tol=q(d['absolute_error'])
 if isinstance(seed,bool) or not isinstance(seed,int) or not 0<=seed<2**64:raise ValueError('seed')
 if isinstance(attempts,bool) or not isinstance(attempts,int) or not 1<=attempts<=256:raise ValueError('attempt bound')
 if not isinstance(cs,list) or not 1<=len(cs)<=1024 or not Q(1,2**128)<=tol<=1:raise ValueError('components or tolerance budget')
 parsed=[]
 for c in cs:
  if not isinstance(c,dict) or set(c)!={'shape','rate','label'} or not isinstance(c['label'],str) or len(c['label'])>100:raise ValueError('component schema')
  a=q(c['shape']);b=q(c['rate'])
  if not Q(1,2**128)<=a<=32 or not Q(1,2**128)<=b<=2**128:raise ValueError('positive shape/rate resource range')
  parsed.append((a,b,c['label']))
 if len(set(z[2] for z in parsed))!=len(parsed):raise ValueError('retained labels must be distinct')
 if sum(math.ceil(z[0]) for z in parsed)>2048:raise ValueError('integer factor budget')
 stats={'bits':0,'proposals':0};rng=random.Random(seed);out=R(0);rows=[]
 try:
  for a,b,label in parsed:
   x,record=component(a,b,rng,stats,tol/4096,attempts);out+=x;rows.append({'label':label,'shape':str(a),'rate':str(b),'sample_interval':ends(x),'construction':record})
 except RuntimeError as e:
  return {'schema':'Theory379GammaMarginalOutput-v1','status':'budget-stop','reason':str(e),'completed_components':len(rows),'cost':stats,'automatic_promotions':0,'native_ports':0}
 if QQ(out.absolute_diameter().exact_rational())>QQ(tol.numerator)/tol.denominator:
  return {'schema':'Theory379GammaMarginalOutput-v1','status':'budget-stop','reason':'final enclosure width exceeds requested tolerance','completed_components':len(rows),'cost':stats,'automatic_promotions':0,'native_ports':0}
 # Worst-case rejection budget probability; bit-refinement budgets separately remain possible.
 return {'schema':'Theory379GammaMarginalOutput-v1','status':'checked-enclosed-sample','receiver':d.get('receiver','declared finite independent Gamma sum'),'sample_interval':ends(out),'sample_midpoint':str(out.center().exact_rational()),'certified_interval_width':str(out.absolute_diameter().exact_rational()),'width_decimal':float(out.absolute_diameter()),'requested_absolute_error':str(tol),'component_count':len(rows),'components':rows,'cost':stats,'elapsed_seconds':time.perf_counter()-started,'rejection_exhaustion_union_bound':str(len(rows)*Q(3,4)**attempts),'refinement_stop_probability_bound_claimed':False,'physical_radius_clipping':False,'finite_vs_continuous_TV':1,'probability_contract':'independent infinite fair bit streams; accepted output encloses its exact continuous construction; seeded PRNG only for reproducibility','unverified_external_error_metadata':d.get('external_error_certificate'),'external_error_metadata_validated':False,'checked_scope':'finite declared Gamma sum interval only; external receiver, external error metadata and successful-run conditional distribution are not certified','random_source':'Python random.Random(seed), deterministic reproducibility only','independence_guard':'probabilistic Gamma law requires disjoint independent fair-bit streams; repeated CLI calls with the same seed supply identical dependent values','source_native_composition':False,'native_ports':0,'automatic_promotions':0}
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
 try:o=run(json.loads(Path(args.input).read_text()))
 except (ValueError,KeyError,TypeError,ZeroDivisionError) as e:print(json.dumps({'status':'guard-rejected','reason':str(e),'automatic_promotions':0}));raise SystemExit(2)
 print(json.dumps(o,indent=2))
