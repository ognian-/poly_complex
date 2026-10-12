"""Actual constant-angular matrix slices: infinity/complete norm estimates, not L2 norms."""
from common_v1 import *
import runpy
jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def run(d):
 strict(d,'schema q ancillas sector_cos_lower receiver','Theory388SectorPinching-v1');q=rational(d['q']);cs=rational(d['sector_cos_lower']);aa=d['ancillas']
 if not 1<=q<=8 or not Q(1,4)<=cs<=1 or not isinstance(aa,list)or not aa or len(aa)>6 or d['receiver']!='original-constant-angular-cyclic-block-with-E81-retained':raise ValueError('literal invariant original operator slice and sector guard')
 for n in aa:integer(n,1,16)
 lam=R(jet(3*q,Q(1),128,28)[0]);rows=[]
 for n in aa:
  # Exact matrix units Eij tensorEab; source E fixes iff first indices equal.
  fixed=sum(1 for i in range(3)for j in range(3)for a in range(n)for b in range(n)if i==j);center=(3*n)**2-fixed
  assert fixed==3*n*n and center==6*n*n
  rows.append(dict(ancilla=n,dimension=3*n,fixed_rank=fixed,centered_rank=center,all_matrix_unit_generator_eigenvalues=['0','Psi(3q)'],operator_norm_argument='E unitalCP => ||Id-E||cb<=2; lower bound from one offdiagonal matrix unit'))
 return dict(status='checked-actual-operator-slice-sector-bound',rows=rows,lambda_clock=enc(lam),complex_time_derivative_cb_upper=enc(2/(R(1).exp()*ri(cs))),resolvent_away_negative_axis_cb_upper=enc(1+2/ri(cs)),exact_semigroup='exp(-zA)=E+exp(-zlambda)(Id-E)',exact_resolvent='z(z+A)^-1=E+z/(z+lambda)(Id-E)',norm_is_operator_infinity_not_L2=True,actual_full_E81_retained_as_block_labels=True,angular_mode_slice_increased=False,full_diffuse_weakstar_extension_proved=False,missing_input='uniform actual nonconstant Fourier/core sector bound and weakstar domain extension; finite constant-angular amplification is not that proof')
if __name__=='__main__':cli(run)
