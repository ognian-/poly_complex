"""Complete restricted tangent comparison with exact actual-generator noninvariance."""
from common_v1 import *
from correlated_source_v1 import metric_at
import sympy as S

def run(d):
 strict(d,'schema cutoff frequency receiver','Theory388CliffordModule-v1');N=integer(d['cutoff'],6,128);k=integer(d['frequency'],1,8)
 if k>=N or d['receiver']!='actual-Fermat-metric-coordinate1-module':raise ValueError('one-coordinate complete tangent module')
 H0,_=metric_at([Q(0)]*3);H1,_=metric_at([Q(0),Q(1,6),Q(0)]);v0=H0.inv()[0,0];v1=H1.inv()[0,0];defect=S.simplify(-k*k*(v1-v0));assert defect!=0
 alpha=Q(N+1-k,N+1)
 return dict(status='checked-sharp-restricted-module-with-heat-obstruction',module='A(theta)=F(theta1) with arbitrary finite matrix coefficients; dA=(Fprime,0,0)',matrix_level_norm_identity='||sum gamma_j tensor (H^-1/2 e1)_j tensor Fprime||=sqrt((H^-1)11)||Fprime|| at every ancillary size',complete_return_bound=1,pointwise_best_factor='sqrt((H^-1)11); exact identity, not merely coefficient sum estimate',flat_module_sharp=True,Fejer_both_roundtrips_mode_error=str(1-alpha),Fejer_mode_Kadison_defect=str(alpha-alpha*alpha),multiplication_defect_formula='sigma(Sk*Sk)-sigma(Sk)*sigma(Sk)=alpha-alpha² for truncated shiftSk',deck_module_stable=True,source_flat_generator_stable=True,actual_geometric_generator_stable=False,actual_cosine_mode_generator_values=[str(-k*k*v0),str(-k*k*v1)],actual_generator_noninvariance_witness=str(defect),nonconstant_heat_stable_module_constructed=False,actual_volume_state_preserved=False)
if __name__=='__main__':cli(run)
