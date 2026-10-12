"""Actual finite two-cell Dirac and original smooth normal CP return constants."""
from common_v1 import *
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','return_amplitude','density_cap','matrix_size'} or d['schema']!='Theory384FiniteDirac-v1':raise ValueError('schema')
 p=Q(1,2);eps=rational(d['return_amplitude']);cap=rational(d['density_cap']);r=integer(d['matrix_size'],1,64)
 C=ri(Q(3724,3721));diam=R.pi()*(3*C).sqrt();a=1/diam;m=R(2)/R.pi()*R((C**(-R(3)/2)).lower(),(C**(R(3)/2)).upper())
 if not 0<eps<=Q(1,2) or not 3*ri(eps).upper()<=a.lower() or not cap>=1:raise ValueError('CP/Dirac contraction/normal cap guards')
 # f=cos(6pi theta1)-mean; partition C1 chosen as f>0, m=average_C1(f)>0.
 # μ(C1)=p and ∫f=0 give T1f-T2f=m/(1-p).
 gap=2*m;coefficient=ri(eps)*gap
 if coefficient.upper()>1:raise ValueError('invalid supplied literal cell integrals')
 return dict(status='actual-finite-Dirac-with-original-sine-half-cells',Hilbert_dimension=2*r,representation='pi(b1,b2)=diag(b1,b2)',selfadjoint_D='[[0,a I],[a I,0]], a=1/(pi sqrt(3*3724/3721))',commutator_seminorm='a ||b1-b2||, kernel diagonal M_r',D_coefficient=enc(a),quotient_lower_factor=enc(a),quotient_upper_factor=enc(3/gap),two_sided_distortion=enc(3/(a*gap)),CP_return='S(b)=p b1+(1-p)b2+epsilon sin(6pi theta1)(b1-b2)',finite_roundtrip_contrast=enc(coefficient),finite_roundtrip_defect=enc((1-coefficient)/a),normal_density_cap=str(cap),amplification_independent_constants=True,actual_cell_mass='1/2 by conjugation symmetry',conditional_sine_mean=enc(m),source_cell_integrals_are_exact_external_operands=False,original_metric='epsilon0=1/4; I<=H<=3724/3721 I; gradient of actual sine <=3',quotient_equals_commutator=False,vanishing_refinement_error=False)
if __name__=='__main__':cli(run)
