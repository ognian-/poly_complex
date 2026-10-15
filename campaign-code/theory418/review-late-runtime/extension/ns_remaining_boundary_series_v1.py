"""Remaining actual NS144 normalized charts; source33491 valuation mechanism.

Architecture adapted from the separately pinned root v2 snapshot. This file
implements two new chart types and checks the original seven coefficients.
It does not alter the earlier root or reviewer implementations.
"""
from sage.all import *
from pathlib import Path
import json,sys,hashlib

RECEIVER='original-NS144-coefficient-cover-over-tau'
SCHEMA='Theory418NSRemainingBoundarySeriesRequest-v1'
RESPONSE='Theory418NSRemainingBoundarySeriesResponse-v1'
SOURCE=Path('../poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex')
COMPONENT=Path('campaign-code/theory418/root/marking/ns-kummer-tower-output-v1.json')
SOURCE_SHA='663d7618adb54810cc6f7d960c4d461db27976be36cea5d2e1b515bf05d634b8'
COMPONENT_SHA='895549a67b32aa017958fe111155cbb908dc1afd4fc6a927c28a22142dbe16ec'
def require(ok,message):
 if not ok:raise ValueError(message)
def strict_pairs(items):
 d={}
 for k,v in items:require(k not in d,'duplicate JSON key');d[k]=v
 return d
def precision(v):return min(v.valuation(),v.precision_absolute())
def run(req):
 require(type(req)is dict,'request must be an object')
 require(set(req)=={'schema','receiver','branch','order','minus_phase','plus_phase','root_phase','r_sign','sheet_sign'},'unknown or missing field')
 require(req['schema']==SCHEMA and req['receiver']==RECEIVER,'wrong schema or actual geometric receiver')
 branch=req['branch'];require(branch in ['one-short','minus-one-triple'],'unsupported normalized branch')
 n=req['order'];require(type(n)is int and 2<=n<=16,'integer order2..16 required')
 phases=[req[k]for k in ['minus_phase','plus_phase','root_phase']]
 require(all(type(v)is int and 0<=v<=2 for v in phases),'integer phases0..2 required')
 mi,pl,rp=phases;rs=req['r_sign'];hs=req['sheet_sign']
 require(type(rs)is int and type(hs)is int and rs in [-1,1]and hs in [-1,1],'r_sign and sheet_sign must be integers +/-1')
 require(branch!='one-short'or mi==0,'one-short uses s_minus=t; minus_phase must be0')
 require(branch!='minus-one-triple'or pl==0,'minus-one-triple uses s_plus=t; plus_phase must be0')
 require(hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SOURCE_SHA,'source version changed')
 require(hashlib.sha256(COMPONENT.read_bytes()).hexdigest()==COMPONENT_SHA,'actual component proof changed')
 R=PolynomialRing(QQ,'U');U=R.gen();polys=[]
 if branch=='one-short':
  # r0=+1: k^6=-1/16. r0=-1: choose k^3=1/4;
  # explicit sheet_sign retains the other quadratic choice.
  poly=16*U**6+1 if rs==1 else 4*U**3-1
  require(poly.is_irreducible(),'short-chart constant polynomial reducible')
  K=NumberField(poly,'k');k=K.gen();beta=8*k**4
  require(beta**3==2 and k**6==-QQ(rs)/16,'short-chart Kummer constants failed')
  polys.append(str(poly));retained=['k','zeta'];constant_extra={'beta':'8*k^4','r0':str(rs)}
 else:
  K0=NumberField(U**2+1,'ii');ii=K0.gen()
  R1=PolynomialRing(K0,'B');B=R1.gen();poly=B**3-2
  require(poly.is_irreducible(),'triple-chart cube-root field reducible')
  K=K0.extension(poly,'beta');beta=K.gen();ii=K(ii)
  polys.extend(['ii^2+1','beta^3-2']);retained=['ii','beta','zeta'];constant_extra={'r0':str(rs*ii)}
 ZR=PolynomialRing(K,'Z');Z=ZR.gen();cyclo=Z*Z+Z+1
 if cyclo.is_irreducible():
  F=K.extension(cyclo,'zeta');zeta=F.gen();polys.append('zeta^2+zeta+1')
 else:
  F=K;roots=sorted(cyclo.roots(multiplicities=False),key=str)
  require(len(roots)==2,'unexpected cyclotomic factorization');zeta=roots[0]
  polys.append('zeta existing field element: '+str(zeta))
 beta=F(beta)
 prec=n+32;S=PowerSeriesRing(F,'t',default_prec=prec);t=S.gen();T=S.laurent_series_ring()
 def unit_root(q,power):
  require(q[0]==1,'unit-root constant must be exactly1')
  h=S(1)
  for _ in range(8):h=(h-(h**power-q)/(power*h**(power-1))).add_bigoh(prec)
  require(precision(h**power-q)>=prec,'insufficient unit-root precision')
  return h
 if branch=='one-short':
  k=F(k);h0=hs*k*zeta**rp;z0=F(rs)/(h0*h0)
  require(z0**3==-16 and h0*h0*z0==rs,'short-root constants inconsistent')
  r=T(rs*unit_root(1+t**3,2));a=T(1+t**3);z=S(z0)
  def equation(z):return z**4+6*t*t/(1+t**3)*z*z+16/(1+t**3)*z-3*t**4/(1+t**3)**2
  def derivative(z):return 4*z**3+12*t*t/(1+t**3)*z+16/(1+t**3)
  for _ in range(8):z=(z-equation(z)/derivative(z)).add_bigoh(prec)
  require(precision(equation(z))>=prec,'short quartic unit equation insufficient precision')
  y=T(t*t*z);h=T(h0*unit_root(S(r)/(z*h0*h0),2))/T(t)
  sm=T(t);sp=T(beta*zeta**pl*unit_root(1+t**3/2,3))
  uniformizer='t=s_minus; y=t^2*z; z(0)^3=-16; h=t^-1 times retained unit'
 else:
  ii=F(ii);r0=rs*ii;h0=hs*(1-r0)/2;z0=-beta*zeta**rp
  require(r0*r0==-1 and z0**3==-2 and -2*h0*h0==r0,'triple-root constants inconsistent')
  r=T(r0*unit_root(1-t**3,2));a=T(t**3-1);z=S(z0)
  def equation(z):return -8*z**3+t*t*z**4-(16-8*t*t*z+6*t**4*z*z)/(1-t**3)-3*t**6/(1-t**3)**2
  def derivative(z):return -24*z*z+4*t*t*z**3+(8*t*t-12*t**4*z)/(1-t**3)
  for _ in range(8):z=(z-equation(z)/derivative(z)).add_bigoh(prec)
  require(precision(equation(z))>=prec,'triple quartic unit equation insufficient precision')
  y=T(-2+t*t*z);h=T(h0*unit_root(S(r)/(S(y)*h0*h0),2))
  sp=T(t);sm=T(-beta*zeta**mi*unit_root(1-t**3/2,3))
  uniformizer='t=s_plus; y=-2+t^2*z; z(0)^3=-2; h retained unit'
 c=sm**2*h*h;g=(a-1)*h**3;L=(a-1)**2/a;b=y+2
 e=(b**3-6*b*b+(6+3*(L+2))*b-8)/(2*L)
 A0,A1,A2=c/r**2,c*b/r,c
 B0,B1,B2,B3=g/r**3,g*e/r**2,g*e/r,g
 residuals=dict(r_square=r*r-a,minus_cube=sm**3-(a-1),plus_cube=sp**3-(a+1),quartic=y**4+6*L*y*y+16*L*y-3*L*L,h_square=h*h-r/y,c_cube=c**3-g*g,original_scale=g*g*(2*e-3*b)-r**5,
  coefficient_z6=-A2**3+B3**2,
  coefficient_tz5=-3*A1*A2*A2-a*a+2*B2*B3,
  coefficient_t2z4=-3*A1*A1*A2-3*A0*A2*A2+B2*B2+2*B1*B3,
  coefficient_t3z3=-A1**3-6*A0*A1*A2+a*a+2*B1*B2+2*B0*B3+1,
  coefficient_t4z2=-3*A0*A1*A1-3*A0*A0*A2+B1*B1+2*B0*B2,
  coefficient_t5z=-3*A0*A0*A1+2*B0*B1-1,
  coefficient_t6=-A0**3+B0**2)
 orders={key:int(precision(v))if precision(v)!=infinity else 'infinity'for key,v in residuals.items()}
 require(all(v=='infinity'or v>=n for v in orders.values()),'original coefficient residual precision insufficient')
 data=dict(a=a,r=r,y=y,h=h,c=c,g=g,e=e,s_minus=sm,s_plus=sp,unit_z=T(z),A0=A0,A1=A1,A2=A2,B0=B0,B1=B1,B2=B2,B3=B3)
 def encode(v):
  require(v.precision_absolute()>=n,'returned coefficient precision insufficient')
  valuation=v.valuation()
  if valuation==infinity:return dict(valuation='at-least-'+str(n),coefficients={},formal_error_order=n)
  return dict(valuation=int(valuation),coefficients={str(d):str(v[d])for d in range(int(valuation),n)if v[d]!=0},formal_error_order=n)
 return dict(schema=RESPONSE,status='CHECKED-FORMAL-BOUNDARY-CHART',receiver=RECEIVER,branch=branch,order=n,
  retained_choices=dict(minus_phase=mi,plus_phase=pl,root_phase=rp,r_sign=rs,sheet_sign=hs),
  constant_field=dict(polynomial_tower=polys,retained_generators=retained,derived_constants=constant_extra,complex_embedding_selected=False),
  unit_initial_values=dict(z0=str(z0),h0=str(h0),r0=str(rs)if branch=='one-short'else str(r0)),
  uniformizer=uniformizer,relative_ramification_index=1,series={key:encode(v)for key,v in data.items()},residual_orders=orders,
  original_coefficient_model='A=A0*T^2+A1*T*Z+A2*Z^2; B=B0*T^3+B1*T^2*Z+B2*T*Z^2+B3*Z^3; B^2-A^3=T*Z*(T^2-Z^2)*(T^2-a^2*Z^2)',
  source=dict(path=str(SOURCE),sha256=SOURCE_SHA),actual_component=dict(path=str(COMPONENT),sha256=COMPONENT_SHA),
  guards=['Formal Laurent coefficients modulo stated order, not analytic error bounds.','Radical constants, root phase and signs are retained; no chosen complex embedding or continuation path.','The actual NS144 component field identification is a separately reviewed input.','No original marked H4/deRham/18/84/134 or octic rank24 class is inferred.','Separate checker candidate; no atlas promotion or registered native port.'],automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 try:
  require(len(sys.argv)==2,'one JSON request file required')
  raw=Path(sys.argv[1]).read_bytes();require(len(raw)<=16384,'request byte budget')
  req=json.loads(raw,object_pairs_hook=strict_pairs,parse_constant=lambda _:(_ for _ in ()).throw(ValueError('nonfinite JSON constant')))
  out=run(req)
 except(ValueError,TypeError,KeyError,OSError,ZeroDivisionError,OverflowError)as exc:
  out=dict(schema=RESPONSE,status='REFUSED',reason=str(exc),automatic_promotions=0,native_composable=False)
 print(json.dumps(out,indent=2))
