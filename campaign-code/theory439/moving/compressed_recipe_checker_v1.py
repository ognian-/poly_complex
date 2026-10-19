#!/usr/bin/env python3
"""Finite symbolic-family cycle recipe; geometric proof remains separate."""
from pathlib import Path
from fractions import Fraction
from itertools import product
from hashlib import sha256
from math import lcm
import json,argparse,sys
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent

def need(ok,message):
 if not ok:raise ValueError(message)
def load_json(raw):
 def pairs(p):
  out={}
  for k,v in p:
   need(k not in out,'duplicate JSON member');out[k]=v
  return out
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda x:need(False,'nonfinite JSON value'))
def verify_inputs():
 refs=load_json((HERE/'service-dependencies-v1.json').read_text())['pins']
 for ref in refs:
  b=(ROOT/ref['path']).read_bytes();need(len(b)==ref['bytes'] and sha256(b).hexdigest()==ref['sha256'],'changed dependency: '+ref['path'])
 return refs

def rational(s):
 need(type(s)is str and 0<len(s)<=30,'rational coefficients must be bounded strings')
 try:q=Fraction(s)
 except (ValueError,ZeroDivisionError):raise ValueError('invalid rational coefficient')
 need(abs(q.numerator)<=1024 and q.denominator<=1024,'rational coefficient out of range');return q

def calculate(request):
 refs=verify_inputs()
 need(type(request)is dict and set(request)=={'schema','p','q','component_delta','domain','require_integral_cycle_coefficients'},'exact request fields required')
 need(request['schema']=='Theory439CompressedMovingCycleRequest-v1','wrong request schema')
 need(request['domain']=='retained-smooth-cover-and-coordinate-translates','wrong geometric domain')
 p,q=rational(request['p']),rational(request['q']);delta=request['component_delta']
 need(type(delta)is int and 0<=delta<8,'component_delta must be a nonboolean integer0..7')
 need(type(request['require_integral_cycle_coefficients'])is bool,'integral coefficient requirement must be Boolean')
 G=[(B,D,Q,H)for B,D,Q,H in product(range(8),repeat=4)if(2*(Q+H)-B-D)%8==0]
 stabilizer=[w for w in G if w[2]%2==0 and(w[1]-w[0])%4==0 and(w[3]-w[0])%2==0]
 need(len(G)==512 and len(stabilizer)==128,'finite subgroup size changed')
 def rep(w):return min(tuple((a+b)%8 for a,b in zip(w,h))for h in stabilizer)
 collected={}
 for B,D,Q,H in G:
  for shift,num in [(0,q-p),(2,p-q),(1,-p-q),(3,p+q)]:
   if num:
    r=rep((B,D,(Q+shift)%8,H));collected[r]=collected.get(r,Fraction(0))+num/16384
 collected={w:c for w,c in collected.items()if c}
 terms=[dict(coefficient=str(c),coordinate_pullback=[0,0,Q,B,(D+delta)%8,H])for(B,D,Q,H),c in sorted(collected.items())]
 denominator=lcm(*[c.denominator for c in collected.values()])if collected else 1
 need(denominator==lcm(((q-p)/128).denominator,((q+p)/128).denominator),'compressed coefficient check failed')
 if request['require_integral_cycle_coefficients']:
  need(denominator==1,'this displayed recipe has fractional coefficients; other integral representatives are not decided')
 markings=load_json((HERE/'component-marking-output-v1.json').read_text())['components'];A=markings[delta]['original_ABCD_action'];target=[p,q,p+q,-p+q]
 transported=[sum(Fraction(A[i][j])*target[j]for j in range(4))for i in range(4)]
 lower=lcm((p/8).denominator,(q/8).denominator)
 need(denominator%lower==0,'ambient necessary denominator violated')
 verify_inputs()
 return dict(schema='Theory439CompressedMovingCycleOutput-v1',status='PASS',accepted=True,automatic_promotions=0,request=request,seed='campaign-code/theory418/root/octic/native-source-graph-output-v1.json',basis='transported J^delta(v1,v2), originalABC D comparison retained',marked_target_ABCD=list(map(str,transported)),component=dict(xi_exponent=(1+delta)%8,target_parameter_sign=(-1)**delta),terms=terms,coset_terms=len(terms),proved_stabilizer_order=128,common_coefficient_denominator=denominator,ambient_necessary_denominator=lower,displayed_recipe_integral=(denominator==1),family_guard='Characteristic zero; D,A,M,ell+1,elliptic discriminants and native graph denominator exclusions as in Theory438; actual smooth marked component or its specified coordinate translate only.',geometric_proof_required='campaign-code/theory439/moving/moving-advances-proof-v1.md',native_atlas_constructor=False,optimality_claimed=False,integral_Chow_exhaustion_claimed=False,source_dependencies=refs)

def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=Path(a.input).read_bytes();need(len(raw)<=65536,'oversized request');out=calculate(load_json(raw));code=0
 except (ValueError,TypeError,KeyError,ZeroDivisionError)as e:out=dict(schema='Theory439CompressedMovingCycleOutput-v1',status='REJECT',accepted=False,error=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2,sort_keys=True));return code
if __name__=='__main__':sys.exit(main())
