from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;start=time.time();A=PolynomialRing(QQ,'om');K=NumberField(A.gen()**2+2,'om');om=K.gen();R=PolynomialRing(K,'x');x=R.gen();Q=R.fraction_field();f=x**3+8*x*x+8*x
# Every odd y coordinate is y times a rational function, computed in y²=f.
xf=-(x+8+8/x)/2; rf=(1-8/x**2)/om**3
l=(3*x*x+16*x+8)/(2*f); x2=f*l*l-8-2*x;r2=-1+l*(x-x2)
s=(-r2-rf)/(x2-xf);xa=f*s*s-8-xf-x2;ra=-rf+s*(xf-xa)
assert f*ra*ra==xa**3+8*xa*xa+8*xa
# Differential and degree certify actual endomorphism, with the exact origin branch.
assert xa.derivative()/ra==om-2
num=xa.numerator();den=xa.denominator();assert gcd(num,den).degree()==0;assert max(num.degree(),den.degree())==6
E=EllipticCurve(K,[0,8,0,8,0]);ker=den.radical().monic();assert ker.degree()==3
# Sage Kohel constructor consumes an exact degree6 cyclic kernel polynomial.
iso2=E.isogeny(x); assert iso2.degree()==2
psi3=R(E.division_polynomial(3));k3=gcd(ker,psi3).monic();assert k3.degree()==1
v0=-k3[0]; image3=iso2.x_rational_map()(v0); iso3=iso2.codomain().isogeny(x-image3);assert iso3.degree()==3; assert iso3.codomain().j_invariant()==E.j_invariant()
# Kernel3 subgroup polynomial from the degree3 division polynomial.
psi3=R(E.division_polynomial(3));k3=gcd(ker,psi3).monic();assert k3.degree()==1
# Deform that subgroup using the 3-division equation on E_u; compose 2 and3 quotient kernels.
U=PolynomialRing(K,names=('u','v'));u,v=U.gens();three=3*v**4+32*v**3+48*(1+u)*v*v-64*(1+u)**2
v0=-k3[0];assert three(u=0,v=v0)==0;der=K(three.derivative(v)(u=0,v=v0));assert der!=0
# Rational formal branch coefficient recursively, actual etale Hensel root.
T=PowerSeriesRing(K,'s',default_prec=8);ss=T.gen();vv=T(v0)
for n in range(1,7):
 residual=3*vv**4+32*vv**3+48*(1+ss)*vv*vv-64*(1+ss)**2;vv-=residual[n]/der*ss**n
assert (3*vv**4+32*vv**3+48*(1+ss)*vv*vv-64*(1+ss)**2).valuation()>=7
out={'schema':'Theory403OcticNativeDegree6Graph-v1','normalized_elliptic_curve':'y²=x³+8x²+8x at u=0; omega²=-2','x_alpha':str(xa),'y_alpha_over_y':str(ra),'alpha_differential':str(om-2),'degree':6,'kernel_polynomial':str(ker),'kernel_factorization':str(ker.factor()),'three_subgroup_x':str(v0),'three_division_equation':str(three),'etale_v_derivative':str(der),'subgroup_x_jet6':str(vv),'kohel_codomain':str(iso3.codomain()),'kohel_codomain_j':str(iso3.codomain().j_invariant()),'graph_ideal_recipe':['den(x_alpha)*X-num(x_alpha)','den(r_alpha)*Y-num(r_alpha)*y','y²-x³-8x²-8x','Y²-X³-8X²-8X'],'graph_saturation':'den(x_alpha)*den(r_alpha); then homogeneous projective closure','moving_cover':'Retain the etale root v of the displayed3-division polynomial; its order3 subgroup plus (0,0) is cyclic of order6 because 2 and3 are coprime. Apply exact Kohel quotient to its kernel.','source_normalization':'The resulting quotient isogeny requires the branch isomorphism to J_t fixed by alpha at0, not merely j equality.','full24_marking':False,'degree64_resolution_corrections':False,'automatic_promotions':0,'seconds':time.time()-start}
(P/'octic-isogeny-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS alpha degree6 kernel',ker,flush=True)
