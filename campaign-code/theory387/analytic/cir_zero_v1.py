"""Uniform zero-killing interfaces and height-conditioned interior CIR segments."""
from common_v1 import *

def run(d):
 strict(d,'schema A b epsilon x R duration clock cells conditioning','Theory387CIRZero-v1')
 A,b,e,x,z,lam,kap=[rational(d[k])for k in ['A','b','epsilon','x','R','duration','clock']];N=integer(d['cells'],32,2048)
 if not(0<A<1 and 0<b<=2 and 0<e<x<z<=4 and 0<=lam<=1 and 0<=kap<=1):raise ValueError('fixed stopped interval')
 if d['conditioning']!='exit-at-epsilon-before-R-after-attained-height':raise ValueError('interior conditioning only')
 def scale_integral(l,r):
  ans=R(0)
  for j in range(N):
   v=R(ri(l+(r-l)*Q(j,N)).lower(),ri(l+(r-l)*Q(j+1,N)).upper())
   ans+=ri((r-l)/N)*v**(-ri(A))*(ri(b)*v).exp()
  return ans
 sx=scale_integral(x,z);total=scale_integral(e,z);H=sx/total
 k=(A+b*z+1)/e;T=(ri(k*(z-e))).exp()/ri(k)
 lip=T*ri(lam+kap/e)
 detlo=ri(z-e)*(-ri((A/e+b)*(z-e))).exp()
 Hp=-ri(x)**(-ri(A))*(ri(b*x)).exp()/total
 drift=ri(A-b*x)+2*ri(x)*Hp/H
 return dict(status='checked-uniform-zero-parameter-interface',zero_killing_exit_probability=enc(H),transform_enclosure=[str(max(R(0).lower(),(H-lip).lower()).exact_rational()),enc(H)[1]],uniform_parameter_error=enc(lip),uniform_expected_exit_time_bound=enc(T),normalized_fundamental_boundary_determinant_lower=enc(detlo),fundamental_normalization='y1(e)=1,y1prime(e)=0,y2(e)=0,y2prime(e)=1; determinant y2(R)',conditioned_transform_error=enc(lip/H),conditioned_drift_at_x=enc(drift),conditioned_generator='x d2+(A-bx+2x Hprime/H)d',endpoint_clocks='both zero-endpoint inverse-radius clocks remain infinite',whole_excursion_finite_clock=False)
if __name__=='__main__':cli(run)
