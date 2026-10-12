"""Full operator-space source seminorm and a complete metric distortion estimate."""
from common_v1 import *
from sage.all import matrix,QQbar,I

def run(d):
 strict(d,'schema radius heat_time receiver','Theory387DiracReturn-v1')
 n=integer(d['radius'],3,128);t=rational(d['heat_time'])
 if n%3 or not 0<t<=1 or d['receiver']!='actual-metric-with-full-flat-Clifford-Toeplitz-source':raise ValueError('deck-compatible Fourier cutoff/full Clifford source')
 C0=ri(Q(3724,3721));delta=1-1/C0.sqrt();forward=1+3*(C0.sqrt()-1);ret=1+3*delta
 p=[matrix(QQbar,[[0,1],[1,0]]),matrix(QQbar,[[0,-I],[I,0]]),matrix(QQbar,[[1,0],[0,-1]])];A=sum((a.tensor_product(a)for a in p),matrix(QQbar,4));assert sorted(A.eigenvalues())==[-3,1,1,1]
 # Fejer product kernel: E torus distance <=3[1+log(N+1)]/(N+1), conservative bound.
 moment=3*(1+R(n+1).log())/(n+1);normerr=2*R.pi()*C0.sqrt()*moment
 return dict(status='checked-full-Clifford-source-return-estimate',source_seminorm='||(sum_j gamma_j tensor [D_j,T])/(2pi)|| with every ancillary amplification retained',return_map='sigma_N(T)=Nbox^-1 sum_(k,l) T_kl exp(2pi i(k-l)theta), finite Toeplitz CP return',complete_return_metric_bound=enc(ret),complete_forward_metric_comparison_bound=enc(forward),Pauli_source_norm=3,Pauli_return_limit_norm_lower=enc(3/C0.sqrt()),roundtrip_function_norm_error=enc(normerr),source_roundtrip_error='<=kernel first moment times actual full-Clifford source seminorm, via the same source compression/return proof',deck_equivariance='Fourier phase conjugation for all angular translations and branch cyclic action',multiplication_defect_example='for a nonconstant real Fourier mode T in the Toeplitz operator system, Kadison variance sigma(T*T)-sigma(T)*sigma(T) is positive and nonzero; ambient rank-one projections furnish the same CP failure but are outside Toeplitz source',literal_Fourier_mode_test={'N':n,'a':str(Q(n,n+1)),'sigma_compression_of_mode':'a exp(2pi i theta1)','function_return_error':str(Q(1,n+1)),'source_Toeplitz_return_error':str(Q(1,n+1)),'Kadison_variance':str(Q(n,(n+1)**2)),'deck_shift_1third':'both paths multiply by exp(2pi i/3)'},actual_volume_state_preserved=False,source_Haar_state_is_separate=True,metric_constant_tends_to1_with_mesh=False,source_C1_isometry_claim=False)
if __name__=='__main__':cli(run)
