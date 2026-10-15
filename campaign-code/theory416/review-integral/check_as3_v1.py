from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;I=D.parent/'integral';z=json.load(open(I/'as3-full-derham-v1.json'));k=GF(3);Ky=FunctionField(k,'y');y=Ky.gen();Pv=PolynomialRing(Ky,'v');v0=Pv.gen();K=Ky.extension(v0**3-v0-y**4+y**2,'v');v=K.gen();y=K(y)
def diff(f):
 cc=K(f).list();return sum(K(c.derivative())*v**j+j*K(c)*v**(j-1)*(-y**3-y) for j,c in enumerate(cc)if c)
def trans(f,yy,vv):return sum(K(c.numerator()(yy))/K(c.denominator()(yy))*vv**j for j,c in enumerate(K(f).list()))
om=[K(1),y,v];h=[y**3/v**2,y**2/v,y**3/v];aa=[y*y,-y*v,-y*y*v]
S=LaurentSeriesRing(k,'t',default_prec=100);t=S.gen();w=t**4
# Unit implicit derivative at the unique infinity point makes coefficient recursion exact.
for n in range(5,100):
 r=(w-w**3-t**4+t*t*w*w)[n]
 if r:w-=r*t**n
w=w.add_bigoh(100);ys=t/w;vs=1/w;dys=ys.derivative()
def expand(f):
 return sum(S(c.numerator()(ys))/S(c.denominator()(ys))*vs**j for j,c in enumerate(K(f).list()))
assert (w-w**3-t**4+t*t*w*w).valuation()>=100
bb=[aa[i]+diff(h[i])for i in range(3)];assert all((expand(b)*dys).valuation()>=0 for b in bb)
HH=[K(0)]*3+h;AA=om+aa;BB=om+bb;Q=matrix(k,6,lambda i,j:(expand(HH[i]*BB[j]-AA[i]*HH[j])*dys)[-1]);assert Q==matrix(k,z['cup6']) and Q.rank()==6 and Q==-Q.T
for row,(yy,vv)in zip(z['deck_actions'],[(y,v+1),(y+1,v+y-1),(y+1,v+y),(y+1,v+y)]):
 T=matrix(k,row['matrix6']);W=T[:3,:3];U=T[:3,3:];H=T[3:,3:];assert T[3:,:3]==0
 for j in range(3):
  assert trans(om[j],yy,vv)==sum(W[i,j]*om[i]for i in range(3))
  c=row['affine_gauges'][j]['affine_gauge_polynomial_y_v'];f0=c[0]*y+c[1]*v
  # Exact rational differential identity, not agreement to finite precision.
  assert trans(aa[j],yy,vv)-sum(H[i,j]*aa[i]for i in range(3))+diff(f0)==sum(U[i,j]*om[i]for i in range(3))
  rr=trans(h[j],yy,vv)-sum(H[i,j]*h[i]for i in range(3))-f0;assert expand(rr).valuation()>=0
 assert T.T*Q*T==Q
Ts=[matrix(k,r['matrix6'])for r in z['deck_actions']];assert Ts[0]**3==1 and Ts[1]**3==1 and Ts[0]*Ts[1]==Ts[1]*Ts[0]==Ts[2]
F=matrix(k,z['Frobenius6_mod3']);V=matrix(k,z['Verschiebung6_mod3']);assert F[:,:3]==0
for j in range(3):
 f0=sum(c*y**ij[0]*v**ij[1]for ij,c in z['Frobenius_gauge_polynomials'][j]);hh=h[j]**3-sum(F[3+i,3+j]*h[i]for i in range(3))-f0;assert expand(hh).valuation()>=0
 assert -sum(F[3+i,3+j]*aa[i]for i in range(3))+diff(f0)==sum(F[i,3+j]*om[i]for i in range(3))
assert V==Q.inverse()*F.T*Q and F.rank()==V.rank()==3 and F*V==0 and V*F==0 and 6-F.augment(V).rank()==2
assert (t**(-3)).derivative()==0
print('PASS exact AS3 rational Cech gauges, cup, F,V',flush=True)
# An actual smooth proper special fiber: affine derivative is -1, infinity derivative wrt W is 1.
R=PolynomialRing(ZZ,names=('y','v'));Y,VV=R.gens();f=VV**3-VV-Y**4+Y**2; zz=json.load(open(I/'as3-mod9-lift-v1.json'))
def rem(p):return R(p).reduce([f])
py=Y**3;pv=R(zz['Frobenius_affine_v_mod9']);av=R(zz['A_corrected_v_mod9']);bv=R(zz['B_corrected_v_mod9'])
for yy,vv in [(py,pv),(Y,av),(Y+1,bv)]:assert all(c%9==0 for c in rem(vv**3-vv-yy**4+yy**2).coefficients())
na=[rem((VV+1)**3-(VV+1)-Y**4+Y**2),rem((VV+Y-1)**3-(VV+Y-1)-(Y+1)**4+(Y+1)**2)];assert all(any(c%9 for c in p.coefficients())for p in na)
# Independent finite-order hostile: Hensel-corrected A is not an order-three deck lift modulo9.
def compose(vexpr,yy,vv):return rem(vexpr(y=yy,v=vv))
a3=compose(av,Y,compose(av,Y,av));a3def=rem(a3-VV);order3=all(c%9==0 for c in a3def.coefficients())
assert (Y+1+1+1-Y)==3 and 3%9!=0
print('PASS affine mod9; corrected A order3?',order3,'B order3 false on y',flush=True)
out={'status':'PASS','automatic_promotions':0,'mod3':{'rational_Cech_identities_exact':True,'deck_actions':4,'cup_rank':6,'rankF':3,'rankV':3,'a_number':2,'d_t_minus3_hostile':True},'mod9':{'affine_maps':3,'naive_maps_rejected':2,'corrected_A_has_order3':order3,'A_cubed_minus_identity_mod9':str(a3def.map_coefficients(lambda c:c%9)),'B_cubed_y_minus_y_mod9':'3','B_has_order3':False,'global_integral_claim':False}}
(D/'as3-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n')
