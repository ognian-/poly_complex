"""Signed Hankel inversion beyond the alpha<=1 completely monotone density range."""
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(224);C=ComplexBallField(224)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','alpha','x','cutoff'}or z['schema']!='Theory431GammaSignedRequest-v1'or z['receiver']!='original-k1-r2-b3over4-Gamma-Thorin-signed-Hankel':raise ValueError('exact signed original Hankel receiver required')
 alpha=rational(z['alpha'],QQ,QQ(5)/4,4);x=rational(z['x'],QQ,QQ(1)/8,8);T=rational(z['cutoff'],QQ,64,512);delta=QQ(1)/2**24;A=R(3*T/4).sqrt()
 def kernel(a,analytic,j):
  if a.contains_zero():return C(NaN)
  ei=C(R.euler_constant())+a.log(analytic=analytic)+a*a.hypergeometric([1,1],[2,2]);e1=a.exp_integral_e(1)
  aa=2*a.log(analytic=analytic)-(-a).exp()*ei+a.exp()*e1+2*C(R.euler_constant());t=4*a*a/3;F=1-(-a).exp()
  return 8*a/(3*C.pi())*t**j*(-x*t-alpha*aa).exp()*(C.pi()*alpha*F).sin()
 vals=[];bounds=[]
 for j in [0,1]:
  points=[R(delta),R(1)/16]+[R(j)/4 for j in range(1,int((4*A).lower().floor())+1)]+[A]
  mid=sum((C.integral(lambda a,analytic:kernel(a,analytic,j),C(l),C(r),abs_tol=QQ(1)/10**26,rel_tol=QQ(1)/10**24,eval_limit=200000,depth_limit=50).real() for l,r in zip(points,points[1:])),R(0))
  near=R(QQ(8)/3*alpha*(QQ(4)/3)**j/(2*j+3))*R(3*alpha).exp()*R(delta)**(2*j+3)
  fac=(R(alpha)*(1-2*R.euler_constant())).exp()*R(QQ(3)/4*T)**(-alpha)/R.pi();far=fac*(-R(x*T)).exp()*(1/R(x)if j==0 else R(T)/x+1/R(x*x))
  err=near+far;val=mid+R(0,err.upper());assert val.is_finite();vals.append(val);bounds.append(dict(midpoint=str(mid),absolute_near_bound=str(near),absolute_far_bound=str(far)))
 density,negative_derivative=vals
 if density.lower()<=0:raise ValueError('current interval budget did not certify positive density; density='+str(density)+'; bounds='+str(bounds))
 turning=-(1-1/R(alpha)).log();negative_point=R(2)*turning;hostile_sine=(R.pi()*alpha*(1-(-negative_point).exp())).sin()
 # Choose boundary phase3pi/2 when alpha>3/2, otherwise midpoint betweenpi andpi*alpha.
 phase=(1+R(alpha))/2 if alpha<=3 else R(3)/2;a_host=-(1-phase/R(alpha)).log();sine_host=(R.pi()*phase).sin();assert sine_host.upper()<0
 return dict(schema='Theory431GammaSignedOutput-v1',status='PASS',request=z,density=str(density),derivative=str(-negative_derivative),base_score=str(-negative_derivative/density),certified_absolute_errors=bounds,first_boundary_sign_change_a=str(turning),negative_integrand_witness=dict(a=str(a_host),sine=str(sine_host)),formula='f_alpha(x)=pi^-1 integral_0^infinity exp(-xt-alpha A(t)) sin(pi alpha F_G(t))dt; derivative inserts -t.',signed_tail_guard='Both omitted tails have absolute bounds and are added symmetrically. Positive density is separately certified; the integrand and minus derivative need not be positive for alpha>1.',positive_density_source='The original GGC Gamma-mixture gives f=x^(alpha-1)g(x)/Gamma(alpha), g completely monotone and strictly positive. Hankel contour deformation is receiver-local, with absolute exponential tail at each x>0.',remaining='Whole complex Fox-H continuation, original81 observer map/Fisher integration, full selected normalizer complexity and physical/native maps remain.',source=pin('campaign-code/theory401/analytic/james-roynette-yor-0708.3932v2.pdf'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
