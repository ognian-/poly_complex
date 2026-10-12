"""Campaign-local typed interval primitive and shared Euler lowering; no global install."""
from common_v1 import *
import runpy
sys.path.insert(0,str(ROOT/'apoly'))
from theory261_search import ObjectRegistry,SearchEngine,Rule,InterfaceSpec,step,slot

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
def run(d):
 strict(d,'schema request checker_budget','Theory388IntervalLowering-v1');budget=integer(d['checker_budget'],1,3)
 eng=SearchEngine(ObjectRegistry([dict(id='source',type='EulerRequest388',value=d['request'])],extra_raw_types={'EulerRequest388'}),extra_rules=RULES,extra_interfaces=INTERFACES)
 goal=eng.bind('Euler-normalization388',['source'])
 out=eng.search(goal,reviewer='campaign-local proposed extension',evidence='prospective-questions-v1.json',checker_budget=budget,max_steps=3,max_nodes=12,max_candidates=2)
 # Independent current qualified evaluator is comparison evidence, not a new repair.
 r=d['request'];reference=runpy.run_path(str(ROOT/'campaign-code/theory386/review-analytic/normalization_dag_v2.py'))['run'](dict(schema='Theory386NormalizationDAG-v1',a=r['a'],b=r['b'],n=r['n'],bits=r['bits'],relative_tolerance='1/10',operation_budget=r['budget'],common_event_eta='6/25',source_law='declared-disjoint-product-bits-and-one-common-event'))
 direct=reciprocal([beta([prepare([r])['value']])['value']])['value'];l,h=map(Q,[direct['interval']['lo'],direct['interval']['hi']]);rl,rh=map(Q,reference['Dirichlet_normalization']);assert max(l,rl)<=min(h,rh)
 exact=R(B(ri(rational(r['a'])+rational(r['b']))).gamma()/(B(ri(rational(r['a']))).gamma()*B(ri(rational(r['b']))).gamma()));assert l<=Q(enc(exact)[0])<=Q(enc(exact)[1])<=h
 return dict(status=out['status'],local_typed_engine=out,lowered_value=direct,current_reference_output=reference,enclosure_overlap=True,independent_Arb_gamma_enclosed=True,law_port_supplied=False,primitive_semantics='rational dyadic outward endpoints; directed MPFI320 exp/log; exact arity/positive/nonzero guards; shared bits; explicit trace and final reciprocal',installed_native_rules=0,extension_rules=len(RULES),rounded_primitive_is_discrete=True,finite_analytic_DAG_can_implement_rounding=False)
if __name__=='__main__':cli(run)
