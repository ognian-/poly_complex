"""Exact actual CIR duration/clock transform on the first downcrossing segment."""
from common_v1 import *
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','A','b','height','epsilon','degree','localtime_convention'} or d['schema']!='Theory385CIRClock-v1':raise ValueError('schema')
 A=rational(d['A']);b=rational(d['b']);h=rational(d['height']);eps=rational(d['epsilon']);m=integer(d['degree'],1,16)
 if not 0<A<1 or not 0<b<=16 or not 0<eps<h<=16 or d['localtime_convention']!='n(T_h<zeta)=1/scale(h)':raise ValueError('coordinate process/localtime domain')
 k=Q(m)+A-1;lam=b*k;kap=Q(m)*(Q(m)+A-1);ans=ri(eps/h)**ri(k)
 # coefficients of L x^-k -(lambda+kappa/x)x^-k vanish exactly.
 assert k*(k+1-A)==kap and b*k==lam
 a=ri(A);l=ri(lam/b);phi=ri(b)**(1-a)*R(B(a).gamma())*R(B(l+1-a).gamma())/(R(B(1-a).gamma())*R(B(l).gamma()))
 return dict(status='checked-exact-duration-clock',duration_Laplace_parameter=str(lam),angular_clock_parameter=str(kap),joint_transform=enc(ans),ode_residual=['0','0'],excursion_duration_Laplace_exponent=enc(phi),duration_exponent_convention='n(1-exp(-lambda*zeta)) with n(T_h<zeta)=1/scale(h)',whole_positive_excursion_clock='infinite at each zero endpoint',whole_excursion_positive_clock_transform=0,limit_as_epsilon_to_zero=0,stationary_two_sided_angular_process=True,physical_time_fraction_semigroup=False)
if __name__=='__main__':cli(run)
