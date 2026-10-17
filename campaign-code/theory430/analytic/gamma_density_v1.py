"""Positive negative-axis Laplace inversion on original alpha<=1 Thorin law."""
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(192);C=ComplexBallField(192)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','alpha','x','cutoff'}or z['schema']!='Theory430GammaDensityRequest-v1'or z['receiver']!='original-k1-r2-b3over4-Gamma-Thorin-positive-Hankel':raise ValueError('exact original Hankel receiver required')
 alpha=rational(z['alpha'],QQ,QQ(1)/4,1);x=rational(z['x'],QQ,QQ(1)/2,8);T=rational(z['cutoff'],QQ,16,64);delta=QQ(1)/2**24;A=R(3*T/4).sqrt()
 def kernel(a,analytic,j):
  if a.contains_zero():return C(NaN)
  # Entire Ein series, avoiding a negative-axis Ei branch ambiguity.
  ei=C(R.euler_constant())+a.log(analytic=analytic)+a*a.hypergeometric([1,1],[2,2])
  e1=a.exp_integral_e(1)
  aa=2*a.log(analytic=analytic)-(-a).exp()*ei+a.exp()*e1+2*C(R.euler_constant())
  t=4*a*a/3;F=1-(-a).exp()
  return 8*a/(3*C.pi())*t**j*(-x*t-alpha*aa).exp()*(C.pi()*alpha*F).sin()
 vals=[];errors=[]
 for j in[0,1]:
  mid=C.integral(lambda a,analytic:kernel(a,analytic,j),C(delta),C(A),abs_tol=QQ(1)/10**28,rel_tol=QQ(1)/10**26,eval_limit=100000,depth_limit=35).real()
  # Near a=0: |A(a)|<=3 for0<a<=1/4, sin(pi alpha F)<=pi alpha*a.
  near=R(QQ(8)/3*alpha*(QQ(4)/3)**j/(2*j+3))*R(3).exp()*R(delta)**(2*j+3)
  fac=(R(alpha)*(1-2*R.euler_constant())).exp()*R(QQ(3)/4*T)**(-alpha)/R.pi()
  far=fac*(-R(x*T)).exp()*(1/R(x) if j==0 else R(T)/x+1/R(x*x))
  err=near+far
  val=mid+R(err.upper()/2,err.upper()/2);assert val.is_finite()and val.lower()>0
  vals.append(val);errors.append(dict(near_zero=str(near),far_tail=str(far),quadrature=str(mid)))
 density,minus_derivative=vals;score=-minus_derivative/density;assert score.upper()<0
 return dict(schema='Theory430GammaDensityOutput-v1',status='PASS',request=z,actual_density=str(density),actual_density_derivative=str(-minus_derivative),actual_base_score=str(score),tail_and_quadrature=errors,positive_integral='f_alpha(x)=pi^-1 integral_0^infty exp(-x*t-alpha*A(t))*sin(pi*alpha*F_G(t)) dt, F_G(t)=1-exp(-sqrt(3t/4)).',A_formula='a=sqrt(3t/4); A=2log(a)-exp(-a)Ei(a)+exp(a)E1(a)+2EulerGamma.',source_mechanism='Original Gamma-Thorin transform plus primary GGC mixture/complete-monotonicity mechanism; Hankel boundary and tail majorants independently derived on this receiver.',density_scope='alpha in[1/4,1],x in[1/2,8]; both numeric base density and score now supplied. alpha>1 positivity and unboundedx are not admitted.',far_tail_proof='For a>=2, 0<exp(-a)Ei(a)<1 and exp(a)E1(a)>0; therefore A>=2log(a)+2gamma-1. The t>=T tail is bounded by T^-alpha times the elementary exponential moments.',near_zero_proof='Write Ei=gamma+log a+Splus, E1=-gamma-log a-Sminus; |Splus|,|Sminus|<=a exp(a), cosh(a)-1<=a² exp(a)/2, a²|log a|<=1/(2e), for0<a<=1/4. These give |A|<3.',remaining='Original81 Fisher/RKHS observer chart, alpha>1 inversion, global error scaling, selection normalization, wholecomplex FoxH continuation and physical/native lowering remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
