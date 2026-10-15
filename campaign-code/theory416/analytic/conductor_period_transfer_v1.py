"""Actual genus-two conductor to fixed Eplus: differentials, trace and residues."""
from sage.all import *
from pathlib import Path
import json
P=PolynomialRing(QQ,'c');cc=P.gen();K=NumberField(cc**3-3,'c');c=K.gen();R=PolynomialRing(K,'u');u=R.gen();F=R.fraction_field();u=F(u)
f=(u**3+1)*(u**3+9);U=c*u/(u+c)**2;Q=lambda z:QQ(4)/3*z**3+9*z*z-6*z+1
assert Q(U)==f/(u+c)**6
omega=U.derivative()*(u+c)**3;eta=U*omega
assert omega==c*(c-u)
beu=c*c/u;bev=3/u**3
assert f(beu)==bev**2*f and U(beu)==U and bev/(beu+c)**3==1/(u+c)**3
b0=beu.derivative()/bev;b1=beu*b0
assert b0==-u/c and b1==-c
assert (1+b0)==omega/c**2 and (u+b1)==-omega/c
assert omega(beu)*b0==omega and eta(beu)*b0==eta
# Exact differentiation of V*F(U) in the hyperelliptic basis du/v.
def dVF(H):return f*(H.derivative())+f.derivative()*H/2
checks=[]
for n in [1,2,3]:
 D=U*(U-QQ(1)/4)*(U-1);H=(1+U+U**3)/D**n/(u+c)**3
 lhs=dVF(H)
 # Elliptic exactness expression pulls back with the same derivative and multiplier.
 E=PolynomialRing(K,'z');z=E.gen();EF=E.fraction_field();z=EF(z);Dz=z*(z-QQ(1)/4)*(z-1);A=(1+z+z**3)/Dz**n
 deriv=Q(z)*A.derivative()+Q(z).derivative()*A/2
 assert lhs==deriv(U)*omega
 checks.append({'pole_order':n,'exact_primitive_pullback_identity':True})
# ramification at u=c: U-1/4=-(u-c)^2/[4(u+c)^2].
assert U-QQ(1)/4==-(u-c)**2/(4*(u+c)**2)
assert (U-1)*(u+c)**2==-(u*u+c*u+c*c)
# Base simple-pole residues of omega/D. Actual U values are rational, residue squares exact.
E=PolynomialRing(QQ,'z');z=E.gen();DD=z*(z-QQ(1)/4)*(z-1)
res=[]
for a,e,label in [(QQ(0),1,'u=0 and infinity, each sign'),(QQ(1)/4,2,'u=c, each sign'),(QQ(1),1,'u=c*zeta3,c*zeta3², appropriate signs')]:
 sq=1/(DD.derivative()(a)**2*Q(a));res.append({'base_U':str(a),'base_residue_squared':str(sq),'ramification_index':e,'pullback_residue_squared':str(e*e*sq),'preimages':label})
assert res[1]['pullback_residue_squared']==str(QQ(4096)/3)
out={'schema':'Theory416ConductorPeriodResidueTransfer-v1','status':'PASS','field':'Q(c), c³=3; chosen complex embedding retained for analytic periods','curve':'v²=(u³+1)(u³+9)','map':{'U':str(U),'V':'v/(u+c)^3','degree':2,'involution':['c²/u','3v/u³']},'holomorphic_pullback':'omega_E -> c² du/v - c u du/v','second_kind_pullback':str(eta)+' du/v','trace_holomorphic':{'du/v':'omega_E/c²','u du/v':'-omega_E/c'},'pull_push':'p_* p^*=2 on compact de Rham; no integral inverse obtained by dividing2','cup_pullback':'cup(p*omega,p*eta)=2*3=6','ramification':'u=c,v=±4sqrt3, mapping U1/4,V=±sqrt3/6; u=-c is not ramified (the two points exchange).','residues':res,'exact_primitive_checks':checks,'period_identity':'Integral_gamma p*theta = Integral_(p_*gamma)theta for actual mapped cycles; original Work2 marking remains a missing different map.','hostile':'Ignoring e2 at U1/4 produces a residue factor2 error; zero total residue does not imply all individual residues vanish.','same_W_comparison':'The pair correspondence pulls back the same base differential equally, but no global Ext transition/d2 is inferred.','automatic_promotions':0,'native_composable':False}
Path(__file__).with_name('conductor-period-transfer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual genus2 Eplus map/trace/residue transfer')
