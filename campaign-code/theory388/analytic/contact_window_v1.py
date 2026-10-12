"""Exact spectrum counts and uniform Weyl remainder in neighbouring contact scalings."""
from common_v1 import *
import math

def run(d):
 strict(d,'schema delta exponent cutoff robin','Theory388ContactWindow-v1');de=rational(d['delta']);a=rational(d['exponent']);lam=rational(d['cutoff']);beta=rational(d['robin'])
 if not 0<de<=Q(1,4) or a not in [Q(1,3),Q(1,2),Q(2,3)] or not 16<=lam<=100000 or beta<0:raise ValueError('declared neighbouring polynomial scalings and spectral cutoff')
 h=ri(de)**(-ri(a));nmax=int((ri(lam)/R.pi()**2/h).sqrt().upper().ceil());central_lo=central_hi=0
 for n in range(1,nmax+1):
  z=(ri(lam)-R.pi()**2*h*n*n)*h/(4*R.pi()*n)+R(QQ(1)/2);lo=max(0,int(z.lower().floor()));hi=max(0,int(z.upper().floor()));central_lo+=2*n*lo;central_hi+=2*n*hi
 radius=(ri(lam)*h/(4*R.pi()**2)).sqrt();mmax=int(radius.upper().ceil());tor_lo=tor_hi=0
 for i in range(-mmax,mmax+1):
  for j in range(-mmax,mmax+1):
   z=4*R.pi()**2*(i*i+j*j)/h
   if z.upper()<=ri(lam).lower():tor_lo+=1
   if z.lower()<=ri(lam).upper():tor_hi+=1
 lead=h.sqrt()*ri(lam)**ri(Q(3,2))/(3*R.pi()**2);bound=2*(h+1/h+1)*ri(lam);assert central_lo+tor_lo<=lead.upper()+bound.upper()and central_hi+tor_hi>=lead.lower()-bound.upper()
 return dict(status='checked-whole-spectrum-neighbour-scaling',h=enc(h),exponent=str(a),count_interval=[central_lo+tor_lo,central_hi+tor_hi],central_count=[central_lo,central_hi],toral_count=[tor_lo,tor_hi],Weyl_leading=enc(lead),Weyl_remainder_bound=enc(bound),uniform_Weyl='|N_h(L)-sqrt(h)L^(3/2)/(3pi²)|<=2(h+h^-1+1)L for h>=1,L>=16',rescaled_variable='Y_delta=(delta/2)log(1+lambda)',candidate_limit='Exp(1) for alpha1/3,1/2,2/3 from uniform Weyl plus original Psi(lambda)=.5log(3lambda/4)+EulerGamma+O(1/lambda)',remainder_relative_to_leading_at_exponential_scale='polynomial(delta^-1)*exp(-Y/delta); vanishes for every fixed Y>0',heat_probe_time=str(de),geometric_volume=enc(2*h.sqrt()),scalar_curvature=enc(-2/h**3),normalized_first_heat_coefficient=enc(-1/(3*h**3)),normalized_second_heat_coefficient=enc(7/(30*h**6)),heat_to_systole_squared=enc(ri(de)*h/4),curvature_heat_parameter=enc(ri(de)/h**3),gap_toral_branch_separated=bool(h.lower()>=2),gap_clock_derivative_sign='positive along delta for h=delta^-alpha>=2: gap=4pi²delta^alpha andPsi prime>0',original_fixed_spectral_set_mass=0,Robin_identity_domain_accepted=beta==0,Robin_constant_boundary_residual=str(beta),Robin_nonidentity_map_constructed=False,geometric_state_map_constructed=False)
if __name__=='__main__':cli(run)
