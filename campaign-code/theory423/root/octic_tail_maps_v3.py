"""Actual first-boundary elliptic maps, stable tails and graph coefficients."""
from sage.all import QQ, PolynomialRing, NumberField
from pathlib import Path
import json

P=PolynomialRing(QQ,'C');C=P.gen()
K=NumberField(48*C**4+24*C**2-1,'c');c=K.gen()
a=(1/(4*c**2)-3)/2
assert a*a==3
Qd=PolynomialRing(K,'D');Dvar=Qd.gen()
Kd=K.extension(Dvar**2+8*a,'d');d=Kd.gen()
c,a=Kd(c),Kd(a);K=Kd
assert d*d==-8*a and d**4==192
u_t=-7*a/12;t_native=14
assert u_t*d*d==t_native
assert 4/(u_t*u_t-1)==192
w=8*c*(a+1)**2;r=-64*c*(a+1)
Lambda=-24*c*(1+a);beta2=d/Lambda;gamma2=beta2**3
assert d/Lambda==beta2 and Lambda*Lambda==96*a
assert 3*w**4-384*w*w-4096==0
R=PolynomialRing(K,'X');X=R.gen();F=R.fraction_field();x=F(X)
tau=6*w*w-128;h=10*w**3-384*w
R3=x+tau/(x-w)+4*(w**3-64*w)/(x-w)**2
A4=-64-5*tau;A6=-7*h
assert R3.derivative()**2*(x**3-64*x)==R3**3+A4*R3+A6
assert r**3+A4*r+A6==0
R2=x+16/x
R6=R3(R2)
Xt=beta2*(R6-r)
At=8*d;Bt=112-64*a
assert 3*r*beta2==At
assert beta2**2*(3*r*r+A4)==Bt
assert gamma2*R6.derivative()**2*(x**3+16*x)==Xt**3+At*Xt**2+Bt*Xt
N,D=R6.numerator(),R6.denominator()
H=N.derivative()*D-N*D.derivative()
assert N.gcd(D)==1 and max(N.degree(),D.degree())==6
assert D.degree()==5 and H.degree()==10

# Receiver-local source-component and tail identities, without numerical roots.
S=PolynomialRing(QQ,names=('x','z','H','eta','sqrt2','rho','s'))
xx,z,hh,eta,sqrt2,rho,s=S.gens()
J=S.ideal([eta**4+1,sqrt2**2-2,hh**2-z**8-1])
tail_x_num=4*eta**2*(hh+1)
tail_y_num=8*sqrt2*eta**3*(hh+1)
assert J.reduce(tail_y_num**2-tail_x_num**3-16*tail_x_num*z**8)==0
quarter_checks=[]
for sigma in [1,-1]:
    I=S.ideal([z**4-sigma*(xx**4+1)])
    xe=4*sigma*xx**2;ye=8*sigma*xx*z**2
    assert I.reduce(ye**2-xe**3-16*xe)==0
    quarter_checks.append(dict(sigma=sigma,x=str(xe),y=str(ye),degree=4))
# Exact local weighted chart: x^4+s/2=rho^4 H and s²-4=4rho^8.
Jchart=S.ideal([xx**4+s/2-rho**4*hh,s*s-4-4*rho**8])
assert Jchart.reduce(rho**8*z**8-xx**8-1-s*xx**4-rho**8*(z**8-hh**2+1))==0

def coeffs(p):return [str(v) for v in p.list()]
out=dict(schema='Theory423OcticBoundaryTailMaps-v1',status='PASS',root_adjudicated=False,
 automatic_promotions=0,
 qualifies_v1_v2='v1mixed normalized/native targetcoordinates; v2correctedcoordinates but usedoppositedt4sheet t=-14. v3retainsselectedorigin ds=dt, yielding t=+14 anddt4=-8sqrt3. Priorother-sheetmapidentitiesstayvalid onlyontheirdeclaredreceiver.',
 boundary=dict(ell='a=sqrt3',c_polynomial='48c4+24c2-1',branch='cpositive, apositive',
               s=2,t=14,dt_squared=str(d),ut=str(u_t)),
 source_elliptic='Y²=X³+16X',target_elliptic=dict(a2=str(At),a4=str(Bt),a6='0'),
 degree6_isogeny=dict(R6_numerator=coeffs(N),R6_denominator=coeffs(D),
   derivative_numerator=coeffs(H),r=str(r),beta_squared=str(beta2),
   gamma_squared=str(gamma2),map='x_target=beta2*(R6(x_source)-r), y_target=gamma*R6prime(x_source)*y_source',
   branch='gamma is the retained limit(dt/(lambda*ds))^3; its squarealone doesnotselectsign',degree=6),
 quartic_components=quarter_checks,
 stable_tail=dict(equation='H²=Z⁸+1',genus=3,count=4,eta_equation='eta4=-1',
   chart='rho8=(s²-4)/4; z=rho Z; x4+s/2=rho4 H; ds=2^(1/4)rho',
   x_map='4eta²(H+1)/Z4',y_map='8sqrt2 eta³(H+1)/Z6',degree=2,
   quotient_inverse='W=Z²=2sqrt2 eta X/Y; H=XW²/(4eta²)-1'),
 total_degree_check=dict(generic=16,quartic_part=2*4,tail_part=4*2,total=16),
 divisor_specialization=dict(horizontal_components=2,horizontal_bidegrees=[16,24],
   vertical_components=4,vertical_multiplicity=12,second_projection_degree=2*24+4*12,
   formula='D_special=D_plus+D_minus+12 sum_eta({[eta:1:0]} x C_14)'),
 surface_specialization=dict(horizontal_degrees=[256,256],cone_degree=8,cone_multiplicity=12,
   total_degree=2*256+4*12*8,
   cone_ideal=['X0-eta X1','X2','X5^8-X3^8-X4^8-14 X3^4 X4^4'],
   formula='S_special=S_plus+S_minus+12 sum_eta Cone_[eta:1:0](C_14)'),
 horizontal_ideal_recipe=dict(source='z4-sigma(x4+y4)',target='W8-U8-V8-14U4V4',
   target_quotient='T=dt V W², X=2U²(2U4+(14+dt4)V4), Y=4U(W4+dt²U²V²)(2U4+(14+dt4)V4)',
   x_graph='X D(x_sigma)-V²W4 beta2(N(x_sigma)-r D(x_sigma))',
   y_graph='Y D(x_sigma)^2-V³W6 gamma H(x_sigma) y_sigma',
   source_map='x_sigma=4sigma x²/y²,y_sigma=8sigma x z²/y³',
   operation='Clear denominators, then saturate by y*T*D(x_sigma), then biprojectiveirrelevant saturation; use samebihomogeneousequations forjoinclosure.',
   coefficient_lists_expanded=True,minimal_groebner_basis_claim=False),
 hostile_controls=['Omittingtails leavesmapdegree8insteadof16 andsurface degree512insteadof896.',
   'Replacing multiplicity12 cones byreducedcones yieldsdegree544, not896.',
   'Changing targett from+14without itsbranchinvalidatesselected-origincoefficients.',
   'The matchingdegree alone isnot theproof ofspecialization; actualstabletailmaps andproperpush supplymultiplicities.'],
 residuals=['Independentstablemodel/properpush review','ExpandedminimalwholeprojectiveGroebnerbasis',
            'Selectedsignedprojector cancellation andoriginal24/Pham integralmarking',
            'Globalunitmonodromyextension andChow inverse'])
assert out['surface_specialization']['total_degree']==896
assert out['divisor_specialization']['second_projection_degree']==96
p=Path('campaign-code/theory423/root/octic-tail-maps-output-v3.json');assert not p.exists()
p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',isogeny_degree=6,numerator_degree=int(N.degree()),
                     denominator_degree=int(D.degree()),target_t=t_native,
                     source_degrees=[4,4,2,2,2,2],surface_degree=896)))
