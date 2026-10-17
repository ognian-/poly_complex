"""Actual selected octic scalar complex continuation and a Rouché inverse disk."""
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(224);C=ComplexBallField(224)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','sector','center','displacement','terms','inverse_radius'}or z['schema']!='Theory431PeriodComplexRequest-v1'or z['receiver']!='actual-octic-beta-scalar-principal-complex-continuation':raise ValueError('exact selected beta scalar receiver required')
 k=z['sector'];N=z['terms'];t0=rational(z['center'],QQ,QQ(1)/2,2);r=rational(z['inverse_radius'],QQ,QQ(1)/128,QQ(1)/8);delta=z['displacement']
 if type(k)is not int or k not in[1,2]or type(N)is not int or not 8<=N<=40 or type(delta)is not list or len(delta)!=2:raise ValueError('sector1or2,terms8..40 andcomplexrationalpairrequired')
 dr=rational(delta[0],QQ,-QQ(1)/4,QQ(1)/4);di=rational(delta[1],QQ,-QQ(1)/4,QQ(1)/4);zz=C(dr)+C.gen(0)*di;a=QQ(1)/8;b=QQ(k)/8;c=QQ(k+5)/8
 coeff=[]
 for n in range(N+1):
  scale=(-1)**n*prod(a+j for j in range(n))*prod(b+j for j in range(n))/(factorial(n)*prod(c+j for j in range(n)))
  coeff.append(C(scale)*C(-t0).hypergeometric([C(a+n),C(b+n)],[C(c+n)]))
 series=sum(co*zz**i for i,co in enumerate(coeff));q=abs(zz)/R(1+t0);tail=q**(N+1)/(1-q);actual=C(-t0-zz).hypergeometric([C(a),C(b)],[C(c)]);assert abs(actual-series).upper()<=tail.upper()
 qinv=R(r/(1+t0));c2=R(a*(a+1)/2);nonlinear=c2*qinv*qinv/(1-qinv);deriv_floor=abs(coeff[1]).lower();image_radius=R(deriv_floor*r)-nonlinear;deriv_variation=c2/R(1+t0)*(2*qinv-qinv*qinv)/(1-qinv)**2
 assert image_radius.lower()>0 and deriv_variation.upper()<deriv_floor
 # Actual branch crossratios: same parameter t0, rootordering explicit.
 K=AA;s=2*K(1+t0).sqrt();D=2*K(t0).sqrt();r1=(-s+D)/2;r2=(-s-D)/2;cross=r1/r2;x=-K(1)/t0;orbit=[x,1/x,1-x,1/(1-x),x/(x-1),(x-1)/x];same=cross in orbit
 return dict(schema='Theory431PeriodComplexOutput-v1',status='PASS',request=z,continued_period=str(series+C(R(0,tail.upper()),R(0,tail.upper()))),direct_heldout_period=str(actual),absolute_Taylor_tail=str(tail),complex_displacement=str(zz),inverse_disk_parameter_radius=str(r),inverse_disk_observation_radius_at_least=str(image_radius.lower()),derivative_floor_at_center=str(deriv_floor),derivative_variation_bound=str(deriv_variation),inverse_theorem='Every complexobservationw with|w-J(t0)|<displayedobservationradius hasexactlyoneinverse in|t-t0|<r,byRouche comparingJprime(t0)*(t-t0) toallhigherTaylor termsandobservationoffset. Uniformderivativevariation alsoprovesunivalence onthisdisk.',tail_proof='For a=1/8,thebinomialcoefficients(a)_n/n!<=1; |u/(1+t0*u)|<=1/(1+t0),andpositivebetaweightnormalizedto1. Sumgeometricabsolute tail. Forn>=2coefficients<=a(a+1)/2,givingtheRoucheandderivativebounds.',branch='Principal(1+tu)^(-1/8),Re(t)>-1; positivebeta(k/8,5/8)mass. Complexinverse isscalaronly.',base_map_probe=dict(Euler_branch_crossratio=str(x),actual_quotient_branch_crossratio=str(cross),Mobius_base_identification_possible_at_this_parameter=bool(same),meaning='Anegative result excludesonlydegree-onebaseidentificationofthefourbranchpoints. Itdoesnotexcludecorrespondence,quadraticbasechangeorasharedJacobianfactor.'),remaining='MarkedEuler-to-actualcurve correspondence, original24/Pham/fullGaussManin andcyclemaps, actualgeometricHaaroperator/stateidentification remain.',source=pin('campaign-code/theory430/analytic/sources/5.12.E1.txt'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
