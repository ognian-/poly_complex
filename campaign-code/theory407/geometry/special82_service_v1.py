#!/usr/bin/env python3
"""Exact signed-cycle constructor on the explicitly marked special82 domain."""
from pathlib import Path
from fractions import Fraction
import json,sys,re,hashlib
D=Path(__file__).resolve().parent
DATA_SHA='059de0d384421925700b9c99eef8e9ddeb3ac1bf37be6e6161254996537f01b0'
def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d
def evaluate(x):
 if not isinstance(x,dict) or set(x)!={'receiver','coordinates'}:raise ValueError('exact receiver and coordinates keys required')
 if x['receiver']!='special-a1over3-normalized82':raise ValueError('wrong receiver')
 a=x['coordinates']
 if not isinstance(a,list) or len(a)!=82:raise ValueError('exactly82 coordinates required')
 v=[]
 for z in a:
  if not isinstance(z,str) or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',z) or len(z)>20:raise ValueError('exact bounded rational strings required')
  q=Fraction(z)
  if abs(q.numerator)>10**6 or q.denominator>10**6:raise ValueError('coefficient bound exceeded')
  v.append(q)
 raw=(D/'special82-products-output-v1.json').read_bytes()
 if hashlib.sha256(raw).hexdigest()!=DATA_SHA:raise ValueError('pinned mathematical catalogue changed')
 p=json.loads(raw);G=p['product82_Gram'];sq=sum(v[i]*v[j]*G[i][j]for i in range(82)for j in range(82));terms=[]
 for i,q in enumerate(v):
  if q:terms.append({'coefficient':str(q),'cycle':p['cycles'][i]})
 return {'status':'checked','receiver':x['receiver'],'signed_cycle_terms':terms,'cup_square':str(sq),'full_requested_82_coordinate_class_constructed':True,'coordinate_semantics':'20 selected explicitNSdivisors times4 axes/graphs and2factorcycles, in the pinned normalizedspecialgeometry','original134_marking':False,'remaining_CM_two_constructed':False,'integral_saturation':False,'native_composable':False,'automatic_promotions':0}
if __name__=='__main__':
 try:r=evaluate(json.load(sys.stdin,object_pairs_hook=unique,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite'))))
 except (ValueError,TypeError,KeyError,ZeroDivisionError)as e:r={'status':'rejected','error':str(e),'automatic_promotions':0}
 print(json.dumps(r,indent=2))
