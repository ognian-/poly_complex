"""Bounded public DAG checker for exact branch semantics and original CDF/marker."""
from fractions import Fraction as Q
from pathlib import Path
import json,argparse,sys
sys.set_int_max_str_digits(0)
D=Path(__file__).parent
s=Path('campaign-code/theory397/integral-history/real_observer_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[]')],ns);marker=ns['marker']
def cdf(t):return 10*t**3-15*t**4+6*t**5
def rational(s):
 if type(s)is not str or len(s)>128:raise ValueError('rational-string-guard')
 try:q=Q(s)
 except Exception:raise ValueError('rational-value')
 if max(abs(q.numerator).bit_length(),q.denominator.bit_length())>256:raise ValueError('rational-height')
 return q
def inverse_cdf(y,b):
 if not 0<=y<=1:raise ValueError('CDF-probability-domain')
 if y in[0,1]:return(y,y)
 lo,hi=Q(0),Q(1)
 for _ in range(b+2):
  m=(lo+hi)/2
  if cdf(m)<y:lo=m
  elif cdf(m)>y:hi=m
  else:return(m,m)
 assert cdf(lo)<=y<=cdf(hi)and hi-lo<=Q(1,2**(b+2));return lo,hi
def check(r):
 if type(r)is not dict or set(r)!={'schema','precision_bits','nodes','output'}or r['schema']!='OriginalObserverDAG-v1':raise ValueError('schema')
 b=r['precision_bits'];nodes=r['nodes'];o=r['output']
 if type(b)is not int or not 4<=b<=64 or type(nodes)is not list or not 1<=len(nodes)<=24 or type(o)is not int or not 0<=o<len(nodes):raise ValueError('resource-guard')
 vals=[];uses=[0]*len(nodes);branches=[]
 for j,n in enumerate(nodes):
  if type(n)is not dict or type(n.get('op'))is not str:raise ValueError('node-schema')
  op=n['op']
  if op=='rational':
   if set(n)!={'op','value'}:raise ValueError('rational-node')
   x=rational(n['value']);v=(x,x)
  else:
   arity={'add':2,'sub':2,'mul':2,'div':2,'marker':1,'inverse-cdf':1,'floor-J':1}.get(op)
   if arity is None:raise ValueError('unregistered-operation')
   fields={'op','args','argument_convention'}if op=='floor-J'else{'op','args'}
   if set(n)!=fields or type(n['args'])is not list or len(n['args'])!=arity or any(type(i)is not int or not 0<=i<j for i in n['args']):raise ValueError('acyclic-addressed-arguments')
   for i in n['args']:uses[i]+=1
   aa=[vals[i]for i in n['args']];x=aa[0]
   if op in['add','sub']:y=aa[1];v=(x[0]+y[0],x[1]+y[1])if op=='add'else(x[0]-y[1],x[1]-y[0])
   elif op in['mul','div']:
    y=aa[1]
    if op=='div':
     if y[0]<=0<=y[1]:raise ValueError('division-nonzero-interval')
     y=(1/y[1],1/y[0])
    z=[a*c for a in x for c in y];v=(min(z),max(z))
   elif op=='marker':
    if not 1<=x[0]<=x[1]<=2:raise ValueError('original-marker-branch')
    v=(marker(x[0],2*b+64)[0],marker(x[1],2*b+64)[1])
   elif op=='inverse-cdf':v=(inverse_cdf(x[0],b)[0],inverse_cdf(x[1],b)[1])
   elif op=='floor-J':
    if n['argument_convention']!='(-pi,pi]':raise ValueError('principal-Arg-endpoint')
    flo,fhi=x[0].__floor__(),x[1].__floor__()
    if flo!=fhi:raise ValueError('unresolved-branch-cut')
    v=(Q(flo),Q(flo));branches.append({'node':j,'integer_value':flo,'exact_branch_cut_input':x[0]==x[1]and x[0].denominator==1})
  # Outward rounding prevents exponential rational-height amplification under sharing.
  scale=2**(b+12);v=(Q((v[0]*scale).__floor__(),scale),Q((v[1]*scale).__ceil__(),scale))if v[0]!=v[1]else v
  if max(abs(a.numerator).bit_length()+a.denominator.bit_length()for a in v)>4096:raise ValueError('output-height-budget')
  vals.append(v)
 return {'interval':[str(x)for x in vals[o]],'all_node_intervals':[[str(x)for x in v]for v in vals],'node_evaluations':len(nodes),'shared_nodes':[i for i,c in enumerate(uses)if c>1],'use_counts':uses,'branch_receipts':branches,'scope':'External exact-rational/interval semantics; public bounded checker. No native exp/log/floor/limit registration or physical-clock identification.','automatic_promotions':0}
def req(nodes,o=None):return {'schema':'OriginalObserverDAG-v1','precision_bits':20,'nodes':nodes,'output':len(nodes)-1 if o is None else o}
def selftest():
 rs=[req([{'op':'rational','value':'4/9'},{'op':'inverse-cdf','args':[0]}]),req([{'op':'rational','value':'17/13'},{'op':'marker','args':[0]},{'op':'sub','args':[1,1]}])]
 for q in['511/128','4','513/128','-4','-513/128']:rs.append(req([{'op':'rational','value':q},{'op':'floor-J','args':[0],'argument_convention':'(-pi,pi]'}]))
 valid=[{'request':r,'result':check(r)}for r in rs];bad=[]
 for r in [req([{'op':'rational','value':'1/2'},{'op':'marker','args':[0]}]),req([{'op':'rational','value':'4'},{'op':'floor-J','args':[0],'argument_convention':'[-pi,pi)'}]),req([{'op':'add','args':[0,0]}]),req([{'op':'rational','value':'0'},{'op':'div','args':[0,0]}]),dict(rs[0],precision_bits=True)]:
  try:check(r)
  except ValueError as e:bad.append({'request':r,'rejected':str(e)})
  else:raise AssertionError('hostile accepted')
 out={'schema':'Theory400SharedObserverDAG-v1','valid_changed_inputs':valid,'hostile_rejections':bad,'quintic_actual_physical_observer':'The inverse-CDF node produces an exact dyadic isolating interval for the original20/81event threshold F(t)=4/9. It composes with rational shared nodes but has no supplied original force/time conjugacy.','germ_guard':'Finite algebraic operations and local inversion preserve algebraic germs; marker x+x^x remains nonalgebraic. Floor-J crosses a prescribed discontinuous principal-log cut and is not an analytic germ there.','automatic_promotions':0};(D/'shared-observer-dag-v1.json').write_text(json.dumps(out,indent=2)+'\n');(D/'dag-valid-request-v1.json').write_text(json.dumps(rs[0],indent=2)+'\n');(D/'dag-hostile-request-v1.json').write_text(json.dumps(dict(rs[0],precision_bits=True),indent=2)+'\n');print('valid',len(valid),'hostile',len(bad))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--request');p.add_argument('--selftest',action='store_true');a=p.parse_args()
 if a.selftest:selftest()
 elif a.request:
  try:
   raw=Path(a.request).read_bytes()
   if len(raw)>16384:raise ValueError('request-byte-budget')
   def unique(pairs):
    obj={}
    for k,v in pairs:
     if k in obj:raise ValueError('duplicate-JSON-key')
     obj[k]=v
    return obj
   def nonfinite(x):raise ValueError('nonfinite-JSON')
   print(json.dumps(check(json.loads(raw,object_pairs_hook=unique,parse_constant=nonfinite))))
  except ValueError as e:print(json.dumps({'accepted':False,'reason':str(e),'automatic_promotions':0}));sys.exit(2)
 else:p.error('--request or --selftest')
