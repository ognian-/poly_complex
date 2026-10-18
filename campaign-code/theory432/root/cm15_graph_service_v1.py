"""Recheck exact fixed donor graph with an explicitly chosen sign."""
from sage.all import *
from pathlib import Path
import json,hashlib,sys
D=Path(__file__).resolve().parent
def execute(o):
 if type(o)is not dict or set(o)!={'schema','receiver','sign'}:raise ValueError('Exact fields required')
 if o['schema']!='Theory432CMGraphInput-v1'or o['receiver']!='principal-order-minus60-donor-embedding-c=-sqrt5-i*sqrt15':raise ValueError('Actual retained donor and embedding required')
 if type(o['sign'])is not int or o['sign']not in[-1,1]:raise ValueError('Sign must be literal+1 or-1')
 b=(D/'cm15-graph-output-v1.json').read_bytes()
 if hashlib.sha256(b).hexdigest()!='c48465a11fb07880e3d6f3f3cfe8e19bbb533340455c83cfd2055b8b0b91223e':raise ValueError('Changed graph coefficient artifact')
 a=json.loads(b);Q=PolynomialRing(QQ,'q');q=Q.gen();K=NumberField(q**4+20*q*q+400,'c');c=K.gen()
 R=PolynomialRing(K,names=('x','y'));x,y=R.gens();F=R.fraction_field()
 loc={'c':c,'x':x,'y':y};ax=F(sage_eval(a['x_map'],locals=loc));ay=o['sign']*F(sage_eval(a['y_map'],locals=loc))
 av=[K(sage_eval(v,locals=loc))for v in a['curve_ainvs']];u=o['sign']*(-c**3/40-c)
 I=R.ideal(y*y-x**3-av[3]*x-av[4]);assert I.reduce((ay*ay-ax**3-av[3]*ax-av[4]).numerator())==0
 assert ax.derivative(y)==0 and ay.derivative(y,2)==0
 assert F(ax.derivative(x)*y/ay)==u
 assert max(ax.numerator().degree(x),ax.denominator().degree(x))==15 and u*u==-15
 return dict(schema='Theory432CMGraphOutput-v1',status='PASS',receiver=o['receiver'],sign=o['sign'],coefficient_field='c^4+20c²+400=0, c=-sqrt5-i*sqrt15',curve_ainvs=a['curve_ainvs'],x_map=str(ax),y_map=str(ay),differential_multiplier=str(u),degree=15,curve_containment_verified=True,derivative_verified=True,graph_recipe=a['graph'],original_primitive_CM15_cycle=False,character_index2_repaired=False,automatic_promotions=0,native_composable=False,formally_verified=False)
if __name__=='__main__':
 try:
  if len(sys.argv)!=2:raise ValueError('Request path required')
  p=Path(sys.argv[1]);b=p.read_bytes()
  if len(b)>4096:raise ValueError('Input bound')
  def unique(xs):
   d={}
   for k,v in xs:
    if k in d:raise ValueError('Duplicate field')
    d[k]=v
   return d
  o=json.loads(b,object_pairs_hook=unique,parse_constant=lambda _:(_ for _ in()).throw(ValueError('Nonfinite')));out=execute(o)
 except(ValueError,TypeError,KeyError,AssertionError)as e:
  print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
 print(json.dumps(out,sort_keys=True))
