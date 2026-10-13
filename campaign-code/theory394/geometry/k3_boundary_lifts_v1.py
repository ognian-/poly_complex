"""Solve all seven boundary sections and their actual rational Cech transitions."""
from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;K=CyclotomicField(4);ii=K.gen();R=PolynomialRing(K,'u,x,a');u,x,a=R.gens();Q=R.fraction_field()
g0=(x-1)*(x-2)*(x-3)*(x-4);b=a+2*ii*u**3;rel=x*g0-a*b
H=g0*(x-1)**2;h0=(g0-24)//x;ht=(H-24)//x
rows=[]
# For O_(2C0)(2C1), eA=(x'-w)^2 eB and nB=(i/12)u²a mod a².
sections=[('u',u,R(0),1/u,-2),('u²',u*u,ii*u**5/6,1,0)]
sections += [('a*u^%d'%j,R(0),u**j,0,-12*ii*u**(j-4))for j in range(5)]
for n,A,B,AB,BB in sections:
 A=Q(A);B=Q(B);AB=Q(AB);BB=Q(BB)
 sA=A+a*B;sB=(AB+(x/u)*BB)*u**2/(x-1)**2
 if n=='u':c=-u*b*b/(g0*g0*(x-1)**2)
 elif n=='u²':
  c=(2*u*u/g0-ii*u**5*b*h0/(6*g0*g0)-u*u*b*b/(g0*g0)+ii*u**5*b/(3*g0)-ii*u**5*a*b*b/(6*g0*g0))/(x-1)**2
 else:
  j=int(n.split('^')[1]);c=-12*ii*u**(j-3)/H-u**j*b*ht/(g0*H)
 error=Q(sB-sA-a*a*c).numerator()
 assert error.reduce([rel])==0,(n,str(error))
 rows.append(dict(name=n,A=str(A),B=str(B),A_B=str(AB),B_B=str(BB),
  actual_local_lift_A=str(sA),actual_local_lift_B_in_A_frame=str(sB),
  overlap_Cech_coefficient_L_A=str(c),exact_transition_identity=True))
# The eight sections: 1, u, u²+(i/6)a u5, a, au,...,au4.
# Restrict first to C0, then to its conormal layer: independence follows triangularly.
out=dict(schema='Theory394K3BoundaryLifts-v1',automatic_promotions=0,
 actual_K3='v²=x(x−1)(x−2)(x−3)(x−4)−u6 overQ(i), Y=1',
 nilpotent_coordinate='a=v−i u³; exact equation xg0(x)=a(a+2i u³)',
 infinity_chart='T=1: w=Y/T=1/u, xprime=X/T=x/u, vprime=Z/T³=v/u³; C0 is xprime=0 andC1 is xprime=w onvprime+i!=0',
 first_neighborhood_transition='nB=xprime=(i/12)u²a moduloa²',
 O2C1_frame_transition='eA=(xprime−w)² eB=u^-2(1−2u nB)eB',
 section_equations='A_B=u^-2 A; B_B=−12i u^-4 B−2u^-1 A. Regularity givesdegA<=2, degB<=5, andB5=(i/6)A2.',
 H0_double_curve_dimension=8,global_section_image='The restriction of the canonicalO(2C1) section is1; quotient by its span leaves the displayed7basis elements.',
 seven_boundary_rows=rows,
 full_Cech_cover=['UA: g0(x)!=0 onY!=0 aroundC0','UB: vprime+i!=0 onT!=0 around infinityC0','W=S minusC0'],
 connecting_cocycle='Use the displayed lifts onUA,UB and0 onW. OnUA∩UB the L_A coefficient is the displayedc=(sB−sA)/a². OnUA∩W it is−sA/a²; onUB∩W use the analogous−sB/nB² in the B frame. All triple-overlap identities telescope exactly.',
 independence='The3reduced coefficients1,u,u² and5nilpotentcoefficients1,u,...,u4 are triangularly independent; quotient by1 leaves7. The previous exact long sequence makes their connecting classes independent inH1(L).',
 all_seven_numerical_rational_lifts=True,
 three_other_normal_classes='The inherited u^-1,u^-2,u^-3 onO(-4) remain as the separate three-dimensional quotient; a simultaneous chosen lift and full mixed Atiyah/Hochschild matrix is not computed here.',
 remaining='Compute the entire mixed Atiyah/Hochschild obstruction matrix in these seven explicit classes plus actual lifts of the three normal classes, preserving the original extension and sourcefullp distinction.')
P.joinpath('K3-boundary-lifts-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS all seven actual rational boundary lifts and exact transition equations')
