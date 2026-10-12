"""Fit both Mellin endpoint coefficients, then independently test an interior transform."""
from common_v1 import *
import runpy
jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def run(d):
 strict(d,'schema laplace_argument cells bisections','Theory388ThorinFitted-v1');s=rational(d['laplace_argument']);N=integer(d['cells'],128,8192);steps=integer(d['bisections'],8,48)
 if not Q(1,4)<=s<=4:raise ValueError('positive interior Laplace argument')
 alpha=Q(5,2);u=5;gamma=lambda z:R(B(z).gamma());cu=(-5*R(B.euler_constant())).exp()*ri(Q(4,3))**ri(alpha);actual=5*R.pi()*R(3).sqrt()/4
 def candidate(k):
  k=R(k);scale=(gamma(ri(alpha+Q(1,2)))*gamma(k-ri(alpha))/(gamma(ri(Q(1,2)))*gamma(k)*cu))**(1/ri(alpha));coeff=2*scale.sqrt()*gamma(ri(alpha+Q(1,2)))/gamma(ri(alpha))*gamma(k+ri(Q(1,2)))/gamma(k);return scale,coeff-actual
 l,h=Q(11,4),Q(7,2);sl=candidate(ri(l))[1];sh=candidate(ri(h))[1]
 if not sl.lower()>0 or not sh.upper()<0:raise ValueError('coefficient root not bracketed')
 for _ in range(steps):
  m=(l+h)/2;v=candidate(ri(m))[1]
  if v.lower()>0:l=m
  elif v.upper()<0:h=m
  else:break
 kk=R(ri(l).lower(),ri(h).upper());scale,diff=candidate(kk);ans=R(0)
 for j in range(N):
  v=R(ri(Q(j,N)).lower(),ri(Q(j+1,N)).upper());a=1-v*v;den=v*v+scale*ri(s)*a
  ans+=a**ri(Q(3,2))*(v*v/den)**kk/N
 beta=gamma(ri(alpha))*gamma(ri(Q(1,2)))/gamma(ri(3));ans*=2/beta;orig=(-R(jet(s,Q(5),128,28)[0])).exp();sep=ans-orig
 return dict(status='checked-two-endpoint-fit-interior-probe',alpha='5/2',k_bracket=[str(l),str(h)],scale=enc(scale),root_exists_by_IVT=True,root_unique_claim=False,Mellin='c^z Gamma(5/2+z) Gamma(1/2-z) Gamma(kstar+z)/(Gamma(5/2)Gamma(1/2)Gamma(kstar))',open_strip=['-5/2','1/2'],both_leading_endpoint_coefficients_match_exactly_for_a_root=True,candidate_Laplace=enc(ans),original_Laplace=enc(orig),interior_difference=enc(sep),candidate_rejected=sep.lower()>0 or sep.upper()<0,quadrature='y=1-v² removes beta1/2 endpoint; positive interval rectangles on0<=v<=1; no unbounded node',original_convolution_endpoint_substitution='y=z²; using decreasing f1 and Laplace bound gives2z f1(z²)<=2e c1, so firstz-cell omission<=2e c1 delta and f4<=8/3',finite_FoxH_universal_obstruction=False)
if __name__=='__main__':cli(run)
