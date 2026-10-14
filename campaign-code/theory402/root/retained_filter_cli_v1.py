"""Strict separately callable conditional-fibre checker on the actual Work2 L."""
from pathlib import Path
from fractions import Fraction as Q
import argparse,json,re,sys
D=Path(__file__).parent;R=D.parents[2]
def rational(x):
 if type(x)is int:
  if abs(x)>10**12:raise ValueError('integer exceeds declared bound')
  return Q(x)
 if type(x)is str and len(x)<=48 and re.fullmatch(r'-?[0-9]+(?:/[1-9][0-9]*)?',x):return Q(x)
 raise ValueError('literal bounded rational required')
def execute(z):
 if type(z)is not dict or set(z)!={'schema','partition','initial','history'}:raise ValueError('exact request fields required')
 if z['schema']!='Theory402Work2RetainedFilterRequest-v1':raise ValueError('wrong schema')
 gs=z['partition'];rho=z['initial'];hist=z['history']
 if type(gs)is not list or not 1<=len(gs)<=81 or any(type(g)is not list or not g for g in gs):raise ValueError('nonempty partition blocks required')
 if any(type(i)is not int for g in gs for i in g)or sorted(i for g in gs for i in g)!=list(range(81)):raise ValueError('disjoint exhaustive81-coordinate partition required')
 if type(rho)is not list or len(rho)!=81:raise ValueError('81 initial probabilities required')
 q=list(map(rational,rho))
 if min(q)<0 or sum(q)!=1:raise ValueError('normalized positive initial law required')
 if type(hist)is not list or not 1<=len(hist)<=64 or any(type(k)is not int or not 0<=k<len(gs)for k in hist):raise ValueError('1..64 valid observed block labels required')
 m=json.loads((R/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_bytes())
 L=[list(map(Q,row))for row in m['boundary_capacitance']];h=1/(2*max(L[i][i]for i in range(81)))
 def step(v):return [v[i]-h*sum(L[i][j]*v[j]for j in range(81))for i in range(81)]
 probability=Q(1)
 for t,k in enumerate(hist):
  if t:q=step(q)
  q=[v if i in gs[k]else Q(0)for i,v in enumerate(q)];mass=sum(q)
  if mass==0:raise ValueError('observed history has probability zero')
  probability*=mass;q=[v/mass for v in q]
 nxt=step(q);coarse=[sum(nxt[i]for i in g)for g in gs]
 assert min(q)>=0 and sum(q)==1 and min(coarse)>=0 and sum(coarse)==1
 return dict(schema='Theory402Work2RetainedFilterResponse-v1',status='PASS',automatic_promotions=0,
  receiver='original81-dimensional Work2 L; positive probability simplex',step=str(h),history_probability=str(probability),
  posterior=list(map(str,q)),next_coarse_law=list(map(str,coarse)),native_composable=False,
  guards=['Exact finite conditional law only; full history is retained in the posterior.',
   'No independent physical noise, integral chain map, original clock or native port is inferred.'])
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=Path(a.input).read_bytes()
  if len(raw)>16384:raise ValueError('input exceeds16384 bytes')
  z=json.loads(raw);out=execute(z)
 except (ValueError,TypeError,KeyError,OSError,ZeroDivisionError)as e:
  print(json.dumps(dict(schema='Theory402Work2RetainedFilterResponse-v1',status='GUARD-REJECTED',error=str(e),automatic_promotions=0)));return2=2
  return return2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
