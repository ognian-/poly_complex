#!/usr/bin/env python3
"""Exact target periods in the reviewed-candidate moving V1 lattice."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
from math import lcm
import argparse,json,sys
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
def need(ok,msg):
 if not ok:raise ValueError(msg)
def frac(value):
 need(type(value)is str and 0<len(value)<=30,'bounded rational string required')
 try:r=Fraction(value)
 except (ValueError,ZeroDivisionError):raise ValueError('invalid rational target')
 need(abs(r.numerator)<=1024 and r.denominator<=1024,'target outside declared bound')
 return r
def calculate(req):
 need(type(req)is dict and set(req)=={'schema','receiver','p','q','require_integral'},'exact request fields required')
 need(req['schema']=='Theory438MovingIntegralRequest-v1','wrong schema')
 need(req['receiver']=='retained-smooth-marked-k1','wrong receiver or singular/other branch')
 need(type(req['require_integral'])is bool,'integrality requirement must be boolean')
 p,q=frac(req['p']),frac(req['q'])
 for ref in json.loads((HERE/'period-service-pins-v1.json').read_text()):
  raw=(ROOT/ref['path']).read_bytes();need(len(raw)==ref['bytes'] and sha256(raw).hexdigest()==ref['sha256'],'changed period/proof dependency')
 data=json.loads((HERE/'plane-period-output-v1.json').read_text())
 periods=[p*Fraction(a)+q*Fraction(b)for a,b in zip(*data['V1_periods'])]
 integral=all(a.denominator==1 for a in periods)
 need(integral==((p/8).denominator==1 and (q/8).denominator==1),'full-period/lattice disagreement')
 if req['require_integral']:need(integral,'target has a nonintegral actual Pham period')
 return dict(schema='Theory438MovingIntegralOutput-v1',status='PASS',accepted=True,automatic_promotions=0,target=dict(p=str(p),q=str(q)),actual_periods=list(map(str,periods)),ambient_integral=integral,coordinates_in_integral_basis=[str(p/8),str(q/8)],integral_basis=['8v1','8v2'],Gram=[[6144,0],[0,6144]],common_cycle_coefficient_denominator_must_be_multiple_of=lcm((p/8).denominator,(q/8).denominator),coefficients_in_E_rhoE=[str((q-p)/16),str(-(p+q)/16)],fixed_pair_index_in_integral_plane=2,integral_moving_Chow_realization_claimed=False,native_atlas_constructor=False,authority='Exact evaluation of pinned actual period matrix; geometric sufficiency uses the independently reviewed-candidate source proof, root admission required')
def main():
 parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);args=parser.parse_args()
 try:out=calculate(json.loads(Path(args.input).read_text()));code=0
 except (ValueError,TypeError,KeyError)as exc:out=dict(schema='Theory438MovingIntegralOutput-v1',status='REJECT',accepted=False,error=str(exc),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2,sort_keys=True));return code
if __name__=='__main__':sys.exit(main())
