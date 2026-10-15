"""Theory419 one-long sign extension of the pinned418 formal constructor.
The negative-r branch uses k^2=-16/3 and retains all constant choices.
"""
"""Typed exact formal boundary charts of the actual NS144 cover (Sage)."""
from sage.all import *
from pathlib import Path
import json,sys,hashlib

RECEIVER='original-NS144-coefficient-cover-over-tau'
SCHEMA='Theory419NSBoundarySeriesRequest-v1'
def require(c,m):
 if not c:raise ValueError(m)
def pairs(items):
 out={}
 for k,v in items:
  require(k not in out,'duplicate JSON key');out[k]=v
 return out
def run(req):
 require(type(req)is dict,'request must be an object')
 require(set(req)=={'schema','receiver','branch','order','minus_phase','plus_phase','r_sign'},'unknown or missing field')
 require(req['schema']==SCHEMA and req['receiver']==RECEIVER,'wrong schema or geometric receiver')
 require(req['branch']=='one-long','this extension accepts only the one-long branch')
 require(type(req['r_sign'])is int and req['r_sign']in[-1,1],'r_sign must be integer -1 or1')
 n=req['order'];require(type(n)is int and 2<=n<=16,'order must be integer2..16')
 i=req['minus_phase'];j=req['plus_phase']
 require(type(i)is int and type(j)is int and 0<=i<3 and 0<=j<3,'phases must be integers0..2')
 require(req['branch']!='infinity'or i==0,'infinity uses normalized s_minus and one ratio phase; minus_phase must be0')
 require(req['branch']!='one-long'or i==0,'one-long uses s_minus=t; minus_phase must be0')
 require(req['branch']!='minus-one-simple'or j==0,'minus-one-simple uses s_plus=t; plus_phase must be0')
 source=Path('../poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex')
 require(hashlib.sha256(source.read_bytes()).hexdigest()=='663d7618adb54810cc6f7d960c4d461db27976be36cea5d2e1b515bf05d634b8','source version changed')
 component=Path('campaign-code/theory418/root/marking/ns-kummer-tower-output-v1.json')
 require(hashlib.sha256(component.read_bytes()).hexdigest()=='895549a67b32aa017958fe111155cbb908dc1afd4fc6a927c28a22142dbe16ec','actual component proof changed')
 R=PolynomialRing(QQ,'k');kk=R.gen()
 poly=3*kk**8-6*kk**4-1
 if req['branch']=='one-long':poly=3*kk**2-16*req['r_sign']
 if req['branch']=='minus-one-simple':poly=36*kk**4+1
 require(poly.is_irreducible(),'constant-field polynomial reducible')
 K=NumberField(poly,'k');k=K.gen();constant_polynomials=[str(poly)]
 if req['branch']in['one-long','minus-one-simple']:
  U=PolynomialRing(K,'B');B=U.gen();K2=K.extension(B**3-2,'beta');beta=K2.gen();k=K2(k);constant_polynomials.append('beta³-2')
 else:K2=K
 U=PolynomialRing(K2,'Z');Z=U.gen();cyclo=Z*Z+Z+1
 if cyclo.is_irreducible():F=K2.extension(cyclo,'zeta');zeta=F.gen();constant_polynomials.append('zeta²+zeta+1')
 else:
  F=K2;roots=sorted(cyclo.roots(multiplicities=False),key=str);require(len(roots)==2,'unexpected cyclotomic factorization');zeta=roots[0]
  constant_polynomials.append('zeta retained as existing field element: '+str(zeta))
 k=F(k)
 if req['branch']in['one-long','minus-one-simple']:beta=F(beta)
 prec=n+28;S=PowerSeriesRing(F,'t',default_prec=prec);t=S.gen();T=S.laurent_series_ring()
 def root_const_one(q,power):
  h=S(1)
  for _ in range(8):h=(h-(h**power-q)/(power*h**(power-1))).add_bigoh(prec)
  require((h**power-q).valuation()>=prec,'unit root Newton check failed');return h
 def zroot(v):
  z=S(1/k**2);A=(1-v*v)**2
  for _ in range(8):
   p=z**4+6*A*z*z+16*v*A*z-3*A*A
   dp=4*z**3+12*A*z+16*v*A
   z=(z-p/dp).add_bigoh(prec)
  require((z**4+6*A*z*z+16*v*A*z-3*A*A).valuation()>=prec,'quartic Newton check failed')
  h=k*root_const_one(1/(z*k*k),2)
  return z,h
 if req['branch']=='zero':
  r=T(t);a=r*r;z,unit=zroot(t);h=T(t*unit);y=T(z)/r
  sm=T(-zeta**i*root_const_one(1-t*t,3));sp=T(zeta**j*root_const_one(1+t*t,3))
  base_parameter=T(a);uniformizer='r=t; a=t²'
 elif req['branch']=='infinity':
  u=S(t*t)
  for _ in range(8):u=(u-(u+u**4-t*t)/(1+4*u**3)).add_bigoh(prec)
  require((u+u**4-t*t).valuation()>=prec,'normalization Newton check failed')
  v=t*u/(1+u**3);z,unit=zroot(v);h=T(unit);r=T(t)/T(u)**2;y=T(z)*r
  sm=1/T(u);sp=T(zeta**j*root_const_one(1+2*u**3,3))/T(u);a=sm**3+1
  base_parameter=T(u);uniformizer='w=t; u=1/s_minus, w²=u(1+u³)'
 elif req['branch']=='one-long':
  a=T(1+t**3);r=req['r_sign']*T(root_const_one(1+t**3,2));z=S(QQ(3)/16)
  for _ in range(8):
   f=t**12*z**4+6*t**6/(1+t**3)*z*z+16/(1+t**3)*z-3/(1+t**3)**2
   df=4*t**12*z**3+12*t**6/(1+t**3)*z+16/(1+t**3)
   z=(z-f/df).add_bigoh(prec)
  y=T(t**6*z);h=T(k*root_const_one(S(r)/(z*k*k),2))/T(t)**3
  sm=T(t);sp=T(beta*zeta**j*root_const_one(1+t**3/2,3));base_parameter=T(t);uniformizer='t=s_minus; long root y=t6*z, z(0)=3/16; r(0)='+str(req['r_sign'])
 else:
  a=T(t**3-1);r=T(6*k*k*root_const_one(1-t**3,2));L=(a-1)**2/a;y0=S(6)
  for _ in range(8):
   f=y0**4+6*S(L)*y0*y0+16*S(L)*y0-3*S(L)**2
   df=4*y0**3+12*S(L)*y0+16*S(L)
   y0=(y0-f/df).add_bigoh(prec)
  y=T(y0);h=T(k*root_const_one(S(r)/(y0*k*k),2));sp=T(t)
  sm=T(-beta*zeta**i*root_const_one(1-t**3/2,3));base_parameter=T(t);uniformizer='t=s_plus; simple root y(0)=6; r(0)=6*k²'
 c=sm**2*h*h;g=(a-1)*h**3;L=(a-1)**2/a;b=y+2
 e=(b**3-6*b*b+(6+3*(L+2))*b-8)/(2*L)
 residuals=dict(r_square=r*r-a,minus_cube=sm**3-(a-1),plus_cube=sp**3-(a+1),quartic=y**4+6*L*y*y+16*L*y-3*L*L,h_square=h*h-r/y,c_cube=c**3-g*g,original_scale=g*g*(2*e-3*b)-r**5)
 orders={name:int(min(v.valuation(),v.precision_absolute()))if min(v.valuation(),v.precision_absolute())!=infinity else 'infinity'for name,v in residuals.items()}
 require(all(v=='infinity'or v>=n for v in orders.values()),'insufficient formal residual precision')
 def encode(v):
  return dict(valuation=int(v.valuation()),coefficients={str(d):str(v[d])for d in range(int(v.valuation()),n)if v[d]!=0},formal_error_order=n)
 data=dict(a=a,r=r,y=y,h=h,c=c,g=g,s_minus=sm,s_plus=sp,base_parameter=base_parameter)
 src=source;bb=src.read_bytes()
 return dict(schema='Theory419NSBoundarySeriesResponse-v1',status='CHECKED-FORMAL-BOUNDARY-CHART',receiver=RECEIVER,branch=req['branch'],order=n,phases=[i,j],r_sign=req['r_sign'],
  constant_field=dict(polynomial_tower=constant_polynomials,retained_generators=['k','beta','zeta']if req['branch']in['one-long','minus-one-simple']else['k','zeta'],complex_embedding_selected=False),
  uniformizer=uniformizer,series={name:encode(v)for name,v in data.items()},residual_orders=orders,relative_ramification_index=2 if req['branch']in['zero','infinity']else 1,
  source=dict(path=str(src),sha256=hashlib.sha256(bb).hexdigest()),
  guards=['Exact formal Laurent series modulo stated order; not analytic error bounds.','Constant-field generators are retained; no original complex continuation path or finite place is silently selected.','Actual selected NS144 component is identified by the separately reviewed coefficient/tau field proof.','No original H4/deRham/18/84/134 or octic rank24 marking follows.'],automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 try:
  require(len(sys.argv)==2,'one JSON request file required')
  req=json.loads(Path(sys.argv[1]).read_text(),object_pairs_hook=pairs)
  out=run(req)
 except (ValueError,TypeError,KeyError)as exc:
  out=dict(schema='Theory419NSBoundarySeriesResponse-v1',status='REFUSED',reason=str(exc),automatic_promotions=0,native_composable=False)
 print(json.dumps(out,indent=2))
