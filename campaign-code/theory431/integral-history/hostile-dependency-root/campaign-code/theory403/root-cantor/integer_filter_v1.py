"""Denominator-free exact original Work2 filtering; qualified standalone service."""
from pathlib import Path
from fractions import Fraction as F
from math import lcm
import argparse,json,sys
ROOT=Path(__file__).resolve().parents[3]
def transition():
 L=[[F(z)for z in row]for row in json.loads((ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_bytes())['boundary_capacitance']]
 h=1/(2*max(L[i][i]for i in range(81)))
 P=[[F(i==j)-h*L[i][j]for j in range(81)]for i in range(81)]
 q=lcm(*(x.denominator for r in P for x in r));A=[[int(q*x)for x in r]for r in P]
 assert all(sum(A[i][j]for i in range(81))==q for j in range(81)) and min(x for r in A for x in r)>=0
 return A,q,h
def execute(z):
 if type(z)is not dict or set(z)!={'schema','partition','counts','history'}:raise ValueError('exact request fields required')
 if z['schema']!='Theory403IntegerFilterRequest-v1':raise ValueError('wrong schema')
 groups=z['partition'];counts=z['counts'];history=z['history']
 if type(groups)is not list or not 1<=len(groups)<=81 or any(type(g)is not list or not g for g in groups):raise ValueError('nonempty blocks required')
 if any(type(i)is not int for g in groups for i in g)or sorted(i for g in groups for i in g)!=list(range(81)):raise ValueError('partition must be exhaustive and disjoint')
 if type(counts)is not list or len(counts)!=81 or any(type(x)is not int or not 0<=x<=10**6 for x in counts)or not sum(counts):raise ValueError('81 nonnegative bounded integer counts, positive total required')
 if type(history)is not list or not 1<=len(history)<=8 or any(type(x)is not int or not 0<=x<len(groups)for x in history):raise ValueError('1..8 valid labels required')
 A,q,h=transition();v=counts[:];mass0=sum(v);traces=[]
 for t,b in enumerate(history):
  if t:v=[sum(a*x for a,x in zip(row,v))for row in A]
  v=[x if i in groups[b]else 0 for i,x in enumerate(v)]
  if not sum(v):raise ValueError('zero probability history')
  traces.append(dict(step=t,integer_mass=sum(v),maximum_bits=max(x.bit_length()for x in v)))
 mass=sum(v);nextv=[sum(a*x for a,x in zip(row,v))for row in A]
 assert sum(nextv)==q*mass
 return dict(schema='Theory403IntegerFilterResponse-v1',status='PASS',automatic_promotions=0,integer_counts=v,integer_transition_denominator=q,original_step=str(h),history_probability=str(F(mass,mass0*q**(len(history)-1))),posterior=[str(F(x,mass))for x in v],next_coarse_law=[str(F(sum(nextv[i]for i in g),q*mass))for g in groups],step_receipts=traces,native_composable=False,guards=['Exact denominator-free implementation of original81-state filtering.','Each scalar sum/product is an eligible finite-machine operand; an external Python DAG is not a single composed native tape program.','Original recorder, graded integral cup, physical force and9/81clock remain separate.'])
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  b=Path(a.input).read_bytes()
  if len(b)>16384:raise ValueError('input too large')
  out=execute(json.loads(b))
 except (ValueError,TypeError,KeyError,OSError)as e:
  print(json.dumps(dict(status='GUARD_REJECTED',error=str(e),automatic_promotions=0)));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
