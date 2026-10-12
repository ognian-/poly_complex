"""Independent bounded audit; invokes candidate only through its actual Rule API."""
from pathlib import Path
import json, runpy, sys, hashlib
from fractions import Fraction as Q
from sage.all import RealBallField, QQ

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory388/analytic'))
m=runpy.run_path(str(ROOT/'campaign-code/theory389/analytic/native_interval_candidate_v1.py'))
v=m['impl']; SearchEngine=v['SearchEngine']; ObjectRegistry=v['ObjectRegistry']
request={'schema':'Theory388EulerRequest-v1','a':'3/521','b':'5/7','n':192,'bits':192,'budget':9000}
def engine(req,budget):
 e=SearchEngine(ObjectRegistry([dict(id='x',type='EulerRequest388',value=req)],extra_raw_types=m['RAW_TYPES']),extra_rules=m['RULES'],extra_interfaces=m['INTERFACES'])
 return e.search(e.bind('Euler-normalization388',['x']),reviewer='independent skeptical review',evidence='native_review_v1.py',checker_budget=budget,max_steps=3,max_nodes=12,max_candidates=2)
def brief(r):
 z=r['result'];return dict(status=r['status'],checker_calls=r['checker_calls'],arithmetic_nodes=z.get('arithmetic_nodes') if z else None,interval=z.get('interval') if z else None,partial_sorts=[x['value']['sort'] for x in r['partial_constructions'].values()])
full=engine(request,3);partial=engine(request,2)
assert full['status']=='constructed' and full['checker_calls']==3 and full['result']['arithmetic_nodes']==2334
assert partial['status']=='budget-stop' and partial['result'] is None and partial['checker_calls']==2
changed={**request,'a':'2/313','b':'7/11','n':80,'bits':128,'budget':3000}
other=engine(changed,3);assert other['result']['arithmetic_nodes']==990
B=RealBallField(384)
for r in [full,other]:
 z=r['result'];a=B(QQ(z['request']['a']));b=B(QQ(z['request']['b']));ref=(a+b).gamma()/a.gamma()/b.gamma();lo,hi=Q(z['interval']['lo']),Q(z['interval']['hi'])
 assert lo<=Q(str(ref.lower().exact_rational()))<=Q(str(ref.upper().exact_rational()))<=hi
 # Replay every arithmetic node using an independently written exact rational
 # enclosure for algebraic operations; transcendental nodes use Arb384.
 for n in z['trace']:
  op=n['op'];args=n['args'];target=n['result'];l,h=Q(target['lo']),Q(target['hi'])
  assert l<=h and (l*2**target['bits']).denominator==(h*2**target['bits']).denominator==1
  if op=='literal':a0=a1=Q(args[0])
  else:
   q=[tuple(Q(w[k]) for k in ('lo','hi')) for w in args]
   if op=='add':a0,a1=q[0][0]+q[1][0],q[0][1]+q[1][1]
   elif op=='mul':products=[x*y for x in q[0] for y in q[1]];a0,a1=min(products),max(products)
   elif op=='div':
    assert not q[1][0]<=0<=q[1][1]
    products=[x/y for x in q[0] for y in q[1]];a0,a1=min(products),max(products)
   elif op=='hull':a0,a1=min(q[0][0],q[1][0]),max(q[0][1],q[1][1])
   else:
    assert op in ('exp','log')
    lb=getattr(B(QQ(str(q[0][0]))),op)();ub=getattr(B(QQ(str(q[0][1]))),op)()
    a0=Q(str(lb.lower().exact_rational()));a1=Q(str(ub.upper().exact_rational()))
  assert l<=a0<=a1<=h
results={'base':brief(full),'changed':brief(other),'partial':brief(partial),'all_trace_nodes_independently_enclose':True}
tests={}
for label,fn in {
 'shape_zero':lambda:engine({**request,'a':'0'},3),
 'boolean_n':lambda:engine({**request,'n':True},3),
 'cost_short':lambda:engine({**request,'budget':100},3),
 'tiny_shape_grid_underflow':lambda:engine({**request,'a':'1/1000000000000000000000000000000000000000000000000000000000000000000000000'},3),
 'raw_factor_forgery':lambda:ObjectRegistry([dict(id='evil',type='SharedEulerFactors388',value={'sort':'SharedEulerFactors388'})],extra_raw_types=m['RAW_TYPES']),
 'raw_beta_forgery':lambda:ObjectRegistry([dict(id='evil',type='BetaInterval388',value={'sort':'BetaInterval388'})],extra_raw_types=m['RAW_TYPES']),
}.items():
 try:fn();tests[label]={'rejected':False}
 except Exception as e:tests[label]={'rejected':True,'exception':type(e).__name__,'reason':str(e)}
iv=lambda lo,hi,bits=192:dict(sort='OutwardRealInterval388',bits=bits,lo=lo,hi=hi)
for label,op,args in [('wrong_precision','add',[iv('1','1'),iv('1','1',128)]),('wrong_grid','add',[iv('1/3','1/3'),iv('1','1')]),('zero_divisor','div',[iv('1','1'),iv('-1','1')]),('nonpositive_log','log',[iv('0','1')]),('extra_interval_field','exp',[dict(iv('0','1'),forged=True)])]:
 try:v['primitive'](op,args,192);tests[label]={'rejected':False}
 except Exception as e:tests[label]={'rejected':True,'exception':type(e).__name__,'reason':str(e)}
assert all(z['rejected'] for z in tests.values())
# Direct invocation is deliberately outside the registry trust boundary.
fake=dict(sort='BetaInterval388',one=iv('1','1'),interval=iv('1','1'),trace=[],request={'budget':100})
forged=v['reciprocal']([fake]);assert forged['status']=='constructed'
results.update(guards=tests,direct_untrusted_intermediate_accepted=True,engine_raw_intermediate_rejected=True,automatic_promotions=0,native_registration_performed=False)
(OUT/'native-review-results-v1.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps({k:v for k,v in results.items() if k not in ('guards',)},indent=2))
