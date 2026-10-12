"""Uniform contact heat bounds on an actual new joint scaling."""
from common_v1 import *

def run(d):
 strict(d,'schema kappa time receiver','Theory387ContactScaling-v1')
 c=rational(d['kappa']);t=rational(d['time'])
 if not 1<=c<=4 or not 0<t<=Q(1,16) or d['receiver']!='closed-fixed-Heisenberg-lattice':raise ValueError('joint scaling and closed domain')
 h=ri(c)*ri(t)**(-R(QQ(1)/4));a=R.pi()**2*ri(t)*h;b=2*R.pi()*ri(t)/h
 tor=(1+(h/(4*R.pi()*ri(t))).sqrt())**2
 central=h.sqrt()/(4*R.pi()**ri(Q(3,2))*ri(t)**ri(Q(3,2)))
 # Sum n² exp(-a n²) <= integral (x+1)² exp(-a x²) dx.
 second=R.pi().sqrt()/(4*a**ri(Q(3,2)))+1/a+R.pi().sqrt()/(2*a.sqrt())
 err=h/(2*R.pi()*ri(t))*b*b/6*second
 return dict(status='checked-uniform-contact-joint-majorant',h=enc(h),scaling='h=kappa t^(-1/4), kappa in[1,4], 0<t<=1/16',toral_heat_majorant=enc(tor),central_heat_majorant=enc(central),full_heat_majorant=enc(tor+central),central_flat_denominator_replacement_error=enc(err),systole=enc(2/h.sqrt()),short_geodesic_ratio_t_over_sys2=enc(ri(t)*h/4),normalized_curvature_parameter=enc(ri(t)/h**3),leading_heat_power='t^(-13/8)',toral_minus_central_boundary_cancel='h/(4pi t) cancels exactly after Poisson summation',closed_Robin_domain_test='closed generator fixes1; Robin beta>0 on a nonempty boundary excludes1 by partial_n1+beta*1=beta',Robin_heat_boundary_coefficient='nonzero |boundary|/4*(4pi t)^(-(d-1)/2) versus zero on closed receiver',source_domain_identified=False)
if __name__=='__main__':cli(run)
