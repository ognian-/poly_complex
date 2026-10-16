"""Exact rational interval observer and conditional inverse on the saturated old six lattice.
No algebraic-cycle, arbitrary98-class, or external marking admission is performed.
"""
from fractions import Fraction as Q
from pathlib import Path
from hashlib import sha256
from math import isqrt,ceil,floor
import importlib.util,json,sys
ROOT=Path(__file__).resolve().parents[3]
PINS={
 'campaign-code/theory425/root/c49_old_loop_service_v1.py':'e43908d0c3b87ec918dc210684f67c0b7c77347ba3cbb72c2462e9092943cb4b',
 'campaign-code/theory426/root/prym-period-A2-output-v4.json':'22f5ee493b14e0bb4a1452a989ca638acc469818161d98bcea7839bfadaeb32c',
 'campaign-code/theory426/root/prym-period-B54-output-v4.json':'ee5367161849627e4aadc2409b08f26cdb3cfc988c825adc0be06976f78b06c1'}
RECEIVER='actual-C49-saturated-old-six-with-two-Prym-periods'
def need(v,s):
 if not v:raise ValueError(s)
def scalar(q):return(Q(q),Q(q))
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def neg(a):return(-a[1],-a[0])
def sub(a,b):return add(a,neg(b))
def mul(a,b):
 v=[x*y for x in a for y in b];return(min(v),max(v))
def div(a,b):
 need(not b[0]<=0<=b[1],'Interval divisor contains zero');return mul(a,(1/b[1],1/b[0]))
def sq(a):return(Q(0)if a[0]<=0<=a[1]else min(a[0]**2,a[1]**2),max(a[0]**2,a[1]**2))
def cmul(a,b):return(sub(mul(a[0],b[0]),mul(a[1],b[1])),add(mul(a[0],b[1]),mul(a[1],b[0])))
def cdiv(a,b):
 n=add(sq(b[0]),sq(b[1]));v=cmul(a,(b[0],neg(b[1])));return(div(v[0],n),div(v[1],n))
def rat(t):
 need(type(t)is str and len(t)<=220,'Bounded exact rational strings required')
 q=Q(t);need(str(q)==t,'Canonical rational strings required');return q
def box(x):
 need(type(x)is list and len(x)==4,'Four rational interval endpoints required')
 a,b,c,d=map(rat,x);need(a<=b and c<=d,'Reversed interval');return((a,b),(c,d))
def unbox(x):
 grid=2**100
 return[str(t)for a in x for t in [Q(floor(a[0]*grid),grid),Q(ceil(a[1]*grid),grid)]]
scale=10**60;root=isqrt(3*scale**2);SQRT3=(Q(root,scale),Q(root+1,scale))
assert SQRT3[0]**2<3<SQRT3[1]**2
def dependencies():
 for p,h in PINS.items():need(sha256((ROOT/p).read_bytes()).hexdigest()==h,'Changed pinned geometric dependency')
 p=ROOT/next(iter(PINS));spec=importlib.util.spec_from_file_location('old6',p);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 vals=[box(json.loads((ROOT/p).read_text())['primitive_period_rational_box'])for p in list(PINS)[1:]]
 return mod,vals
def forward(coefficients,old,periods):
 a=old.fractions(coefficients)
 geo=old.evaluate(dict(schema='Theory425C49OldLoopRequest-v1',receiver='actual-C49-old-six-loop-span-in-geometric98',left=coefficients,right=[[0,1]]*6))
 values=[]
 for v,I in zip([a[:3],a[3:]],periods):
  re=scalar(v[0]-(v[1]+v[2])/2);im=mul(scalar((v[1]-v[2])/2),SQRT3)
  values.append(cmul((re,im),I))
 return dict(coefficients=coefficients,geometric98=geo['left_geometric98'],elliptic_pushforward=geo['elliptic_pushforwards'][0],period_boxes=list(map(unbox,values)),exact_period_zero_flags=[len(set(a[:3]))==1,len(set(a[3:]))==1],native_composable=False)
def run(r):
 need(type(r)is dict and r.get('schema')=='Theory426C49PeriodCoordinatesRequest-v1'and r.get('receiver')==RECEIVER,'Wrong schema or receiver')
 old,periods=dependencies();mode=r.get('mode')
 if mode=='forward':
  need(set(r)=={'schema','receiver','mode','coefficients'},'Exact forward fields required')
  result=forward(r['coefficients'],old,periods);status='CHECKED-INSTANCE'
 elif mode=='inverse':
  need(set(r)=={'schema','receiver','mode','elliptic_pushforward','period_boxes'},'Exact inverse fields required')
  push=r['elliptic_pushforward'];need(type(push)is list and len(push)==2 and all(type(n)is int and abs(n)<=18000000 for n in push),'Two bounded integral pushforward coordinates required')
  bs=r['period_boxes'];need(type(bs)is list and len(bs)==2,'Two complex period boxes required');given=list(map(box,bs));coeff=[];intervals=[]
  for s,b,I in zip(push,given,periods):
   x,y=cdiv(b,I);total=scalar(Q(s,6));c0=div(add(total,mul(scalar(2),x)),scalar(3));mean=div(sub(total,x),scalar(3));delta=div(y,SQRT3)
   for value in [c0,add(mean,delta),sub(mean,delta)]:
    twice=mul(scalar(2),value);lo,hi=ceil(twice[0]),floor(twice[1]);need(lo==hi,'No unique half-integral candidate in supplied interval')
    t=Q(lo,2);coeff.append([t.numerator,t.denominator]);intervals.append([str(x)for x in value])
  result=forward(coeff,old,periods);need(result['elliptic_pushforward']==push,'Candidate has wrong exact elliptic pushforward')
  for a,b in zip(given,map(box,result['period_boxes'])):
   need(all(max(x[0],y[0])<=min(x[1],y[1])for x,y in zip(a,b)),'Candidate period intervals disjoint')
  result.update(recovered_coefficient_intervals=intervals,existence_certified=False,conditional_statement='If supplied boxes enclose the actual two named periods of a class in this exact saturated six lattice, the returned integral98 class is that unique class. Caller bounds and original marking are not independently certified.',interval_consistency_only=True);status='UNIQUE-CONDITIONAL-CANDIDATE'
 else:raise ValueError('Forward or inverse mode required')
 return dict(schema='Theory426C49PeriodCoordinatesResponse-v1',status=status,receiver=RECEIVER,result=result,automatic_promotions=0,scope='Two actual holomorphic periods plus E0push on saturated old-six lattice only; no full98period operator or algebraic-cycle producer.')
def parse(raw):
 def pairs(xs):
  d={}
  for k,v in xs:need(k not in d,'Duplicate JSON field');d[k]=v
  return d
 need(len(raw)<=16000,'Input byte cap16000')
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in()).throw(ValueError('Nonfinite JSON')))
if __name__=='__main__':
 try:
  p=Path(sys.argv[1]);raw=p.read_bytes();out=run(parse(raw));need(p.read_bytes()==raw,'Caller changed during invocation');print(json.dumps(out,indent=2))
 except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError,OSError) as e:
  print(json.dumps(dict(status='GUARDED-REFUSAL',reason=str(e),automatic_promotions=0)));sys.exit(2)
