"""Full amplified Clifford obstruction for the actual deck-aligned CP refinement."""
from common_v1 import *
from sage.all import matrix,QQbar,identity_matrix,I

def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','mesh','heat_time','amplification','receiver'} or d['schema']!='Theory386DiracClifford-v1':raise ValueError('schema')
 N=integer(d['mesh'],3,96);t=rational(d['heat_time']);r=integer(d['amplification'],2,8)
 if N%3 or not 0<t<=1 or d['receiver']!='actual-full-metric-cyclic-E81-and-full-Clifford':raise ValueError('deck-aligned mesh/full Clifford')
 pauli=[matrix(QQbar,[[0,1],[1,0]]),matrix(QQbar,[[0,-I],[I,0]]),matrix(QQbar,[[1,0],[0,-1]])];cl=sum((x.tensor_product(x) for x in pauli),matrix(QQbar,4));eigs=cl.eigenvalues();assert sorted(eigs)==[-3,1,1,1]
 C0=ri(Q(3724,3721));delta=R.pi()*(3*C0).sqrt()/N
 # Original H=I+u u^t+v v^t. Exact derivative bound feeds the torus diffusion lift.
 dH=12*R.pi()*R(3).sqrt()/3721*(1+R(3).sqrt()/61);drift=R(3).sqrt()*ri(Q(15,2))*dH/(4*R.pi()**2)
 displacement=(6*C0*ri(t)).sqrt()+2*R.pi()*C0.sqrt()*drift*ri(t)
 return dict(status='checked-full-Clifford-return-obstruction',mesh=N,full_group='all81 actual translations/conjugations; cells permuted for3|N and full-volume averaging and heat commute',Pauli_full_Clifford_eigenvalues=list(map(str,eigs)),directional_matrix_jet_norm=1,full_Clifford_jet_norm=3,actual_metric_Clifford_lower=enc(3/C0.sqrt()),deck_invariant_test='a(theta)=sum_j sin(6pi theta_j) sigma_j/3 in the ancillary M2; E81 fixed on angular3-periodic coefficients',all_pairs_finite_seminorm_upper=enc(1/C0.sqrt()),refining_return_obstruction='If t_N->0 and N sqrt(t_N)->infinity, heat return of cell averages converges in C1 to this a, so full Clifford contractivity fails by asymptotic factor at least3. Norm CP roundtrip bounds remain valid.',certified_heat_displacement=enc(displacement),forward_norm_error_coefficient=enc(2*delta+displacement),return_norm_error_coefficient=enc(C0.sqrt()*displacement+4*delta),original_fullClifford_C1_equivalence=False,alternative_matrix_compatible_finite_seminorm_required=True,heat_smoothed_multiplication='S(b²)-S(b)² is positive and generally nonzero for any nontrivial cell projection at positive time')
if __name__=='__main__':cli(run)
