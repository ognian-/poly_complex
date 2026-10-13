"""Exact torsion-extension checker for a declared marked complex abelian surface.
Invocation: python puncture_one_motive_service_v1.py request.json
Coordinates are rational multiples of the FOUR ordered integral periods.
No inferred physical/state map; output concerns the literal punctured receiver.
"""
import json,sys,math
from fractions import Fraction

def reject_constant(x):raise ValueError('nonfinite JSON')
def unique_pairs(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('duplicate key')
  d[k]=v
 return d

def frac(x):
 if not isinstance(x,str)or len(x)>24:raise ValueError('rational strings required')
 a=Fraction(x)
 if abs(a.numerator)>10000 or a.denominator>120:raise ValueError('rational bound')
 return a%1

def check(q):
 if not isinstance(q,dict)or set(q)!={'schema','receiver','points','invert_primes'}:raise ValueError('exact keys required')
 if q['schema']!='Theory400PunctureOneMotiveRequest-v1' or q['receiver']!='marked-complex-abelian-surface-period-basis4':raise ValueError('receiver/schema guard')
 pts=q['points'];ps=q['invert_primes']
 if not isinstance(pts,list)or not 2<=len(pts)<=256:raise ValueError('point bound2..256')
 if not isinstance(ps,list)or len(ps)>5 or any(type(p)is not int or p not in[2,3,5,7,11]for p in ps)or ps!=sorted(set(ps)):raise ValueError('inverted primes guard')
 norm=[]
 for p in pts:
  if not isinstance(p,list)or len(p)!=4:raise ValueError('four coordinates required')
  norm.append(tuple(map(frac,p)))
 if len(set(norm))!=len(norm):raise ValueError('colliding marked points')
 differences=[tuple((x-y)%1 for x,y in zip(p,norm[0]))for p in norm[1:]]
 orders=[math.lcm(*(a.denominator for a in p))for p in differences];exponent=math.lcm(*orders);left=exponent
 for p in ps:
  while left%p==0:left//=p
 return {'schema':'Theory400PunctureOneMotiveResult-v1','status':'checked','automatic_promotions':0,'native_ports':0,'weight3_rank':4,'weight4_rank':len(norm)-1,'ordered_residue_relation':'sum epsilon_p=0','difference_orders':orders,'extension_exponent':exponent,'remaining_exponent_after_localization':left,'split_after_localization':left==1,'authority':'Exact torsion order of the declared one-motive Abel map; written Poincare-Lefschetz/MHS adapter required.','claims_original_physical_cup_or_state_map':False,'claims_characteristic3_nearby_cycles':False}

if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('one requestfile required')
  raw=open(sys.argv[1],'rb').read(65537)
  if len(raw)>65536:raise ValueError('request too large')
  req=json.loads(raw,object_pairs_hook=unique_pairs,parse_constant=reject_constant);out=check(req)
 except(Exception)as e:out={'status':'rejected','error':str(e),'automatic_promotions':0,'native_ports':0}
 print(json.dumps(out,sort_keys=True))
 sys.exit(0 if out['status']=='checked' else 2)
