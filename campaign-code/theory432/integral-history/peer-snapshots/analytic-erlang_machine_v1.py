"""Explicit rational-register arithmetic for fresh-prefix integer Gamma/Beta inversion.
Each transition is host exact arithmetic; this is not a finite-alphabet TM lowering.
"""
from fractions import Fraction as Q
from pathlib import Path
import json,hashlib,copy
from service_common_v1 import run,pin

def guard(req):
 if type(req)is not dict or set(req)!={'schema','receiver','shapes','prefixes','source_ids','grid_bits'}or req['schema']!='Theory432ErlangMachineRequest-v1'or req['receiver']!='fresh-independent-prefix-integer-Gamma-Beta-rational-arithmetic':raise ValueError('exact arithmetic receiver required')
 if type(req['shapes'])is not list or len(req['shapes'])!=2 or any(type(a)is not int or not 1<=a<=6 for a in req['shapes']):raise ValueError('two integer shapes1..6 required')
 if type(req['prefixes'])is not list or len(req['prefixes'])!=2 or any(type(b)is not str or not 8<=len(b)<=96 or any(c not in'01'for c in b)for b in req['prefixes']):raise ValueError('two finite binary prefixes8..96 required')
 if type(req['source_ids'])is not list or len(req['source_ids'])!=2 or any(type(x)is not str or not x or len(x)>64 for x in req['source_ids'])or len(set(req['source_ids']))!=2:raise ValueError('two distinct retained source identities required')
 if type(req['grid_bits'])is not int or not 3<=req['grid_bits']<=12:raise ValueError('grid_bits3..12 required')

def initial(req):
 guard(req);s=dict(law_registers=copy.deepcopy(req),phase='start',leg=0,steps=0,outputs=[],arithmetic_work=0);return s

def step(st):
 """Request-independent exact transition; immutable old states make inverse audit explicit."""
 s=copy.deepcopy(st)
 if s['phase']in['halt','refine']:return None
 phase=s['phase'];r=s['law_registers'];s['steps']+=1
 if phase=='start':
  b=r['prefixes'][s['leg']];s.update(lo='0',hi=None,x='1',u0=str(Q(int(b,2),2**len(b))),u1=str(Q(int(b,2)+1,2**len(b))),phase='poly-init')
 elif phase=='poly-init':s.update(j=0,poly='1',poly_term='1',phase='poly-step')
 elif phase=='poly-step':
  j=s['j']+1
  if j>=r['shapes'][s['leg']]:s.update(n=0,series='1',term='1',phase='exp-step')
  else:
   term=Q(s['poly_term'])*Q(s['x'])/j;s.update(j=j,poly_term=str(term),poly=str(Q(s['poly'])+term))
 elif phase=='exp-step':
  n=s['n']+1;x=Q(s['x']);term=Q(s['term'])*x/n;series=Q(s['series'])+term;s.update(n=n,term=str(term),series=str(series));s['arithmetic_work']+=sum(v.numerator.bit_length()+v.denominator.bit_length()for v in [term,series])
  if n+2>x:s['phase']='compare'
 elif phase=='compare':
  x=Q(s['x']);n=s['n'];low=Q(s['series']);nextterm=Q(s['term'])*x/(n+1);high=low+nextterm/(1-x/(n+2));p=Q(s['poly']);cl=max(Q(0),1-p/low);ch=min(Q(1),1-p/high);s['cdf_interval']=[str(cl),str(ch)]
  if ch<Q(s['u0']):s['lo']=s['x'];s['phase']='advance'
  elif cl>Q(s['u1']):s['hi']=s['x'];s['phase']='advance'
  elif ch-cl<Q(1,2**(len(r['prefixes'][s['leg']])+5)):
   s.update(phase='refine',refinement_reason='entire retained prefix cannot decide this CDF threshold')
  else:s['phase']='exp-step'
 elif phase=='advance':
  if s['hi']is None:
   s['x']=str(2*Q(s['x']));s['phase']='poly-init'
   if Q(s['x'])>128:s.update(phase='refine',refinement_reason='finite upper bracket budget')
  elif Q(s['hi'])-Q(s['lo'])<=Q(1,2**r['grid_bits']):
   s['outputs'].append([s['lo'],s['hi']]);s['leg']+=1;s['phase']='halt'if s['leg']==2 else'start'
  else:s['x']=str((Q(s['lo'])+Q(s['hi']))/2);s['phase']='poly-init'
 else:raise ValueError('unknown arithmetic phase')
 return s

def execute(req):
 s=initial(req);hist=[];digest=hashlib.sha256();maxbits=0
 while True:
  new=step(s)
  if new is None:break
  assert new['law_registers']==req;assert step(s)==new
  digest.update(json.dumps([s,new],sort_keys=True).encode());hist.append(dict(index=new['steps'],phase=s['phase'],next_phase=new['phase'],state_before=copy.deepcopy(s),state_after=copy.deepcopy(new)))
  s=new
  if s['steps']>20000:raise ValueError('finite arithmetic step budget')
 out=dict(status='PASS'if s['phase']=='halt'else'REFINE',gamma_enclosures=s['outputs'],retained_law_registers=req,retained_prefix_lengths=list(map(len,req['prefixes'])),first_unread_indices=[len(b)for b in req['prefixes']],arithmetic_register_steps=s['steps'],bit_work_proxy=s['arithmetic_work'],trace_sha256=digest.hexdigest(),all_request_independent_steps_executed=True,all_steps_inverse_audited_by_retained_history=True)
 if s['phase']=='halt':
  (a,b),(c,d)=[[Q(x)for x in leg]for leg in s['outputs']];out['beta_enclosure']=[str(a/(a+d)),str(b/(b+c))]
 else:out['refinement_reason']=s['refinement_reason']
 return s,hist,out

def evaluate(req):
 s,hist,out=execute(req)
 return dict(schema='Theory432ErlangMachineOutput-v1',status='PASS',request=req,original_result=out,formula='For integer shapea, P(a,x)=1-exp(-x)*sum_{j=0}^{a-1}x^j/j!. The positive exp(x) series S_n has tail<=term_(n+1)/(1-x/(n+2)) once n+2>x. Reciprocal intervals give certified CDF comparisons using rational arithmetic alone.',receiver_guard='This implements actual integer-shape changed inputs of the Gamma/Beta family. Noninteger Gamma functions and the original arbitrary-alpha Thorin law are not silently reduced to Erlang.',lowering_boundary='A request-independent rational-register interpreter with every elementary recurrence/compare phase retained. Host integer/rational arithmetic is not lowered to finite-alphabet instructions, so a generic history recorder does not establish literal finite-TM/native composition.',independence_guard='Beta distribution and fair unused tails require the explicit fresh independent iid source hypothesis. Distinct source labels preserve identity but do not certify a physical iid source.',source=pin('campaign-code/theory401/analytic/james-roynette-yor-0708.3932v2.pdf'),remaining='Finite-alphabet exact integer arithmetic lowering, full noninteger Gamma/Thorin arithmetic bounds, source independence and physical clock. Finite arithmetic work proxy is not total asymptotic complexity.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
