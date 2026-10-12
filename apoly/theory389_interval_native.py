"""Guarded native Euler composition; root admission is required by the current router.

The arithmetic bodies are transcribed from the reviewed Theory388 producer.
Only the raw Euler request is admitted; all intermediate certificates are
constructed by these three callbacks under the exact SearchEngine budget.
"""
from pathlib import Path
from fractions import Fraction as Q
from dataclasses import replace
from hashlib import sha256
from sage.all import RealIntervalField, QQ
from theory261_search import ObjectRegistry, SearchEngine, Rule, InterfaceSpec, step, slot, require
R=RealIntervalField(320)
ROOT=Path(__file__).resolve().parents[1]
ORIGIN='campaign-code/theory388/analytic/interval_lowering_v1.py'
ORIGIN_SHA='84b04b2181e08e99ce81f9a44af30d4a7025e1cedca03c239f3242508006515b'
COMMON='campaign-code/theory388/analytic/common_v1.py'
COMMON_SHA='9da55615d8391fabd7d8af4b4c3b0271e0d9161f35e4223334073d33411a395c'
def rational(x):
 if type(x)is not str or len(x)>300:raise ValueError('bounded rational string required')
 return Q(x)
def ri(q):return R(QQ(str(q)))
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def integer(x,a,b):
 if type(x)is not int or not a<=x<=b:raise ValueError('bounded integer')
 return x
def strict(d,keys,schema):
 if type(d)is not dict or set(d)!=set(keys.split()) or d['schema']!=schema:raise ValueError('exact schema')
def primitive(op,vs,bits):
 integer(bits,64,256);scale=2**bits
 def unpack(v):
  if set(v)!={'sort','bits','lo','hi'} or v['sort']!='OutwardRealInterval388' or v['bits']!=bits:raise ValueError('exact interval sort and common grid')
  l,h=rational(v['lo']),rational(v['hi'])
  if l>h or any((x*scale).denominator!=1 for x in [l,h]):raise ValueError('ordered dyadic endpoints')
  return R(ri(l).lower(),ri(h).upper())
 if op=='literal':
  if len(vs)!=1:raise ValueError('literal arity')
  x=ri(rational(vs[0]))
 else:
  arity={'add':2,'mul':2,'div':2,'log':1,'exp':1,'hull':2}
  if op not in arity or len(vs)!=arity[op]:raise ValueError('primitive and arity')
  a=[unpack(v)for v in vs]
  if op=='add':x=a[0]+a[1]
  elif op=='mul':x=a[0]*a[1]
  elif op=='div':
   if a[1].contains_zero():raise ValueError('divisor interval contains zero')
   x=a[0]/a[1]
  elif op=='log':
   if a[0].lower()<=0:raise ValueError('positive log interval')
   x=a[0].log()
  elif op=='exp':x=a[0].exp()
  else:x=R(min(a[0].lower(),a[1].lower()),max(a[0].upper(),a[1].upper()))
 lo,hi=map(Q,enc(x));l=Q((lo*scale).__floor__(),scale);h=Q((hi*scale).__ceil__(),scale)
 return dict(sort='OutwardRealInterval388',bits=bits,lo=str(l),hi=str(h))

def prepare(vs):
 d=vs[0];strict(d,'schema a b n bits budget','Theory388EulerRequest-v1');a,b=map(rational,[d['a'],d['b']]);n=integer(d['n'],16,512);bits=integer(d['bits'],64,256);budget=integer(d['budget'],100,50000)
 if not 0<a<=4 or not 0<b<=4 or budget<20*n+100:raise ValueError('positive shape and prospective cost guard')
 tr=[]
 def node(op,*args):
  v=primitive(op,list(args),bits);tr.append(dict(op=op,args=args,result=v));return v
 one=node('literal','1');aa=node('literal',str(a));bb=node('literal',str(b));ab=node('add',aa,bb);nn=node('literal',str(n));two=node('literal','2');factors=[];deltas=[]
 for z in [aa,bb,ab]:
  de=node('div',node('add',z,node('div',node('mul',z,z),two)),nn);deltas.append(de);p=node('div',one,z)
  for j in range(1,n+1):
   jj=node('literal',str(j));p=node('mul',p,node('div',jj,node('add',z,jj)))
  factors.append(p)
 return dict(status='constructed',value=dict(sort='SharedEulerFactors388',bits=bits,factors=factors,deltas=deltas,one=one,trace=tr,request=d))
def beta(vs):
 d=vs[0]
 if d.get('sort')!='SharedEulerFactors388':raise ValueError('executed factors required')
 tr=list(d['trace']);bits=d['bits']
 def node(op,*args):
  v=primitive(op,list(args),bits);tr.append(dict(op=op,args=args,result=v));return v
 f=d['factors'];de=d['deltas'];ratio=node('div',node('mul',f[0],f[1]),f[2]);lo=node('div',ratio,node('exp',de[2]));hi=node('mul',ratio,node('exp',node('add',de[0],de[1])));out=node('hull',lo,hi)
 return dict(status='constructed',value=dict(sort='BetaInterval388',interval=out,trace=tr,one=d['one'],request=d['request'],shared_n_power_cancelled_exactly=True))
def reciprocal(vs):
 d=vs[0]
 if d.get('sort')!='BetaInterval388':raise ValueError('executed Beta required')
 out=primitive('div',[d['one'],d['interval']],d['interval']['bits']);tr=d['trace']+[dict(op='div',args=[d['one'],d['interval']],result=out)]
 if len(tr)>d['request']['budget']:raise ValueError('actual operation budget')
 return dict(status='constructed',value=dict(sort='DirichletInterval388',interval=out,Beta=d['interval'],trace=tr,arithmetic_nodes=len(tr),request=d['request']))
RULES=(Rule('shared-Euler-factors388',('EulerRequest388',),'SharedEulerFactors388',prepare,'t388-interval-exact-guard'),Rule('shared-Euler-Beta388',('SharedEulerFactors388',),'BetaInterval388',beta,'t388-Euler-bound'),Rule('interval-final-reciprocal388',('BetaInterval388',),'DirichletInterval388',reciprocal,'t388-positive-reciprocal'))
INTERFACES=(InterfaceSpec('Euler-normalization388',('EulerRequest388',),'DirichletInterval388',(step(RULES[2].name,step(RULES[1].name,step(RULES[0].name,slot(0)))),),(r'Normalize the Euler source (.+?)\.?',)),)

RAW_TYPES=frozenset({'EulerRequest388'})
def guarded(fn):
 def receiver(values):
  try:return fn(values)
  except (ValueError,ZeroDivisionError) as exc:
   require(False,str(exc))
 return receiver
RULES=tuple(replace(rule,fn=guarded(rule.fn)) for rule in RULES)
def source_pins():
 pins={ORIGIN:ORIGIN_SHA,COMMON:COMMON_SHA}
 for path,expected in pins.items():
  require(sha256((ROOT/path).read_bytes()).hexdigest()==expected,'changed reviewed arithmetic source')
 pins['apoly/theory389_interval_native.py']=sha256(Path(__file__).read_bytes()).hexdigest()
 return pins

def engine(given):
 require(type(given)is list and all(type(x)is dict and x.get('type') in RAW_TYPES for x in given),'Euler native component accepts raw EulerRequest388 objects only')
 return SearchEngine(ObjectRegistry(given,extra_raw_types=RAW_TYPES),extra_rules=RULES,extra_interfaces=INTERFACES,pins=source_pins())
