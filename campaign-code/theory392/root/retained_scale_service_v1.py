"""Explicit bounded current-input checkers; no implicit geometric realization."""
import argparse,json,re
from pathlib import Path
from sage.all import QQ
from periodic_scale_gluing_v1 import run as periodic
from cylinder_jones_tower_v1 import run as tower

def need(ok,msg):
 if not ok:raise ValueError(msg)
def pairs(rows):
 out={}
 for k,v in rows:
  need(k not in out,'duplicate JSON key');out[k]=v
 return out
def rational(x):
 need(type(x)is str and len(x)<=80 and re.fullmatch(r'-?\d+(?:/\d+)?',x) is not None,'literal bounded rational string')
 q=QQ(x);need(q.numerator().nbits()<=128 and q.denominator().nbits()<=128,'128bit rational bound');return q
def execute(z):
 need(type(z)is dict,'JSON object')
 if z.get('schema')=='Theory392PeriodicScaleInput-v1':
  need(set(z)=={'schema','axes','origin'},'exact periodic input fields');a=z['axes'];o=z['origin']
  need(type(a)is list and 1<=len(a)<=3 and all(type(v)is int for v in a) and a==sorted(set(a)) and all(0<=v<4 for v in a),'1..3 distinct increasing actual axes')
  need(type(o)is list and len(o)==4 and all(type(v)is int and 0<=v<3 for v in o),'four literal origin coordinates0..2')
  r=periodic(a,o);return dict(schema='Theory392PeriodicScaleResult-v1',status='checked',result=r,automatic_promotions=0,native_composable=False,guards=['Actual finite periodic addressed subcomplex; no full85/95 geometric attachment.','Primitive repair retains basepoint; it is not Haar averaging or an infinite-domain map.'])
 need(z.get('schema')=='Theory392CylinderTowerInput-v1','known exact schema')
 need(set(z)=={'schema','depth','initial','transition'},'exact cylinder input fields');depth=z['depth'];pi=z['initial'];P=z['transition']
 need(type(depth)is int and 1<=depth<=4,'literal depth1..4')
 need(type(pi)is list and len(pi)==2 and type(P)is list and len(P)==2 and all(type(row)is list and len(row)==2 for row in P),'binary initial and2x2transition')
 pi=list(map(rational,pi));P=[list(map(rational,row)) for row in P]
 need(sum(pi)==1 and all(sum(row)==1 for row in P) and all(q>0 for q in pi+sum(P,[])),'strictly positive stochastic state')
 r=tower(True,pi,P,depth);return dict(schema='Theory392CylinderTowerResult-v1',status='checked',result=r,automatic_promotions=0,native_composable=False,guards=['Cylinder-depth and iterated basic-construction towers are distinct.','Unequal state gives a central first index and nontracial dual matrix state.','Finite interval-cylinder chain action does not construct original physical generator, Floer map or connected-cube equivalence.'])
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:r=execute(json.loads(Path(a.input).read_text(),object_pairs_hook=pairs))
 except (ValueError,TypeError,KeyError,ZeroDivisionError) as e:r=dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
 print(json.dumps(r,sort_keys=True));raise SystemExit(0 if r['status']=='checked' else 2)
if __name__=='__main__':main()
