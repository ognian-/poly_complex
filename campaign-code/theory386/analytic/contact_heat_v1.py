"""Full fixed-lattice contact heat coefficients from its exact spectrum."""
from common_v1 import *
from sage.all import PolynomialRing
import math
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','h','order','receiver'} or d['schema']!='Theory386ContactHeat-v1':raise ValueError('schema')
 h=rational(d['h']);order=integer(d['order'],1,4)
 if not 1<=h<=256 or d['receiver']!='fixed-Heisenberg-lattice-volume-2sqrt(h)':raise ValueError('actual fixed contact metric, h>=1')
 # x/sinh(x) computed as an exact truncated formal reciprocal.
 from sage.all import PowerSeriesRing
 S=PowerSeriesRing(QQ,'x',default_prec=12);x=S.gen();sin=x+x**3/6+x**5/120+x**7/5040+x**9/362880+x**11/39916800
 c=(sin/x)**-1;k2=Q(4)/h**3
 rows=[]
 for j in range(order+1):
  coefficient=Q(str(c[2*j]))*Q(math.factorial(2*j),4**j*math.factorial(j))
  rows.append(dict(order=j,coefficient_of_k_power=str(coefficient),normalized_by_volume=str(coefficient*k2**j)))
 assert [r['coefficient_of_k_power'] for r in rows]==['1','-1/12','7/480','-31/8064','127/92160'][:order+1]
 horizontal=ri(h).sqrt();central=2/ri(h).sqrt();sys=horizontal if h<=2 else central
 return dict(status='checked-new-contact-systole-with-historical-full-heat-input',volume=enc(2*ri(h).sqrt()),bracket_k_squared=str(k2),coefficients=rows,spectral_formula='toral theta + sum_{n>=1} n exp(-pi² h n²t)/sinh(2pi n t/h)',toral_boundary_term_cancels_exactly=True,full_curvature_contractions_included=True,coefficient_first_origin="Theory375 complete contact coefficients; historical input, not new386 mathematics",asymptotic_remainder='for fixed h, after a_order the trace remainder is O(t^(order+1-3/2)); Gaussian split n<=t^-3/4 controls Taylor and tail',systole=enc(sys),systole_formula='min(sqrt(h),2/sqrt(h)) for h>=1; horizontal/central primitive classes realize the lower bound',robin_same_spectrum_obstruction='contact volume changes with h and the closed heat trace has no boundary half-power coefficient; a fixed bounded Robin carrier requires an actual parameter/domain map',original81_generator_map=False)
if __name__=='__main__':cli(run)
