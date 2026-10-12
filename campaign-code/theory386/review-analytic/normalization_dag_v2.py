"""Review v2: include the final Dirichlet reciprocal in the counted rounded DAG.

Sealed primary v1 is preserved. Input/output v1 schemas remain compatible;
the additive revision fields identify this repaired implementation.
"""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'analytic'))
from common_v1 import *
import hashlib

def run(d):
 keys={'schema','a','b','n','bits','relative_tolerance','operation_budget','common_event_eta','source_law'}
 if not isinstance(d,dict) or set(d)!=keys or d['schema']!='Theory386NormalizationDAG-v1':raise ValueError('schema')
 a,b,tol,eta=[rational(d[k]) for k in ['a','b','relative_tolerance','common_event_eta']];n=integer(d['n'],16,4096);bits=integer(d['bits'],64,512);budget=integer(d['operation_budget'],100,100000)
 if not 0<a<=8 or not 0<b<=8 or not 0<tol<1 or not 0<eta<1 or d['source_law']!='declared-disjoint-product-bits-and-one-common-event':raise ValueError('positive Gamma/common law interface')
 if budget<30*n+100:raise ValueError('predeclared operation budget too small')
 scale=2**bits;trace=[]
 def rnd(v):
  v=R(v);lo=Q(str(v.lower().exact_rational()));hi=Q(str(v.upper().exact_rational()));l=Q((lo*scale).__floor__(),scale);h=Q((hi*scale).__ceil__(),scale);return R(ri(l).lower(),ri(h).upper())
 def node(op,*vs):
  if op=='literal':v=ri(vs[0])
  elif op=='add':v=vs[0]+vs[1]
  elif op=='mul':v=vs[0]*vs[1]
  elif op=='div':
   if vs[1].contains_zero():raise ValueError('DAG divisor enclosure meets zero')
   v=vs[0]/vs[1]
  elif op=='log':
   if vs[0].lower()<=0:raise ValueError('DAG positive log domain')
   v=vs[0].log()
  elif op=='exp':v=vs[0].exp()
  else:raise ValueError('node operation')
  out=rnd(v);trace.append([op,enc(out)]);return out
 one=node('literal',1);aa=node('literal',a);bb=node('literal',b);ab=node('add',aa,bb);nn=node('literal',n);ln=node('log',nn)
 def delta(z):return node('div',node('add',z,node('div',node('mul',z,z),node('literal',2))),nn)
 deltas=[delta(z) for z in [aa,bb,ab]]
 factors=[]
 for z in [aa,bb,ab]:
  p=node('div',one,z)
  for j in range(1,n+1):jj=node('literal',j);p=node('mul',p,node('div',jj,node('add',z,jj)))
  factors.append(p)
 gammas=[]
 for z,p,de in zip([aa,bb,ab],factors,deltas):
  center=node('mul',p,node('exp',node('mul',z,ln)));gammas.append(R(center.lower(),node('mul',center,node('exp',de)).upper()))
 # Shared n^a n^b/n^(a+b) cancels symbolically BEFORE approximate operations.
 rat=node('div',node('mul',factors[0],factors[1]),factors[2]);low=node('div',rat,node('exp',deltas[2]));high=node('mul',rat,node('exp',node('add',deltas[0],deltas[1])));beta=R(low.lower(),high.upper());width=(beta.upper()-beta.lower())/beta.lower()
 dirichlet=node('div',one,beta)
 if len(trace)>budget:raise ValueError('actual operation budget exceeded')
 return dict(status='tolerance-met' if width<=ri(tol).lower() else 'budget-stop-valid-enclosures',Beta=enc(beta),Gamma=[enc(x) for x in gammas],Dirichlet_normalization=enc(dirichlet),final_reciprocal_counted_and_grid_rounded=True,implementation_revision=2,relative_width=enc(R(width)),tolerance=str(tol),arithmetic_nodes=len(trace),operation_budget=budget,all_nodes_outward_rounded=True,rounding_grid_bits=bits,node_trace_sha256=hashlib.sha256(json.dumps(trace,separators=(',',':')).encode()).hexdigest(),node_trace=trace,shared_n_power_cancelled_exactly=True,tie_input=a==b,common_event_mass=str(eta),common_event_kept_once=True,sampler_law_does_not_compute_normalizer=True,native_operation_lowering=False,algebraic_period_or_Hodge_cycle=False)
if __name__=='__main__':cli(run)
