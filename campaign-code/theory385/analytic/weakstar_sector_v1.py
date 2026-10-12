"""Actual original deck weak-star complex sector; explicit full-space domain debt."""
from common_v1 import *
import runpy
ROOT=Path(__file__).resolve().parents[3];jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','q','time_real','time_imag','resolvent_real','resolvent_imag','receiver'} or d['schema']!='Theory385WeakStarSector-v1':raise ValueError('schema')
 q=rational(d['q']);tr=rational(d['time_real']);ti=rational(d['time_imag']);zr=rational(d['resolvent_real']);zi=rational(d['resolvent_imag'])
 if d['receiver']!='original-constant-deck-M3' or not 1<=q<=200 or not tr>0 or ti==0 or not zr<0 or zi==0 or max(abs(tr),abs(ti),abs(zr),abs(zi))>64:raise ValueError('actual invariant receiver/complex parameters')
 lam=jet(3*q,Q(1),64,24)[0];z=C(B(ri(tr)),B(ri(ti)));w=C(B(ri(zr)),B(ri(zi)));factor=(-C(B(lam))*z).exp();res=w/(w-C(B(lam)))
 # T_z=E+factor(I-E), ||I-E||<=2, bound3 throughout right half-plane.
 return dict(status='checked-original-invariant-complex-sector',time_multiplier=dict(real=enc(factor.real()),imag=enc(factor.imag())),resolvent_complement_multiplier=dict(real=enc(res.real()),imag=enc(res.imag())),weakstar_domain='all M3 on the original constant-deck reducing von Neumann subalgebra',sector_angle_pi_units='1/2',uniform_semigroup_bound=3,resolvent_bound_left_halfplane=3,functional_calculus='F(A)=F(0)E+F(lambda)(I-E)',full_original_domain='D_wstar(Psi(L_g+q L_deck)) requires actual predual domain/resolvent construction; not inferred from this reducing subalgebra',full_original_sector_claim=False,changed_full_algebra_generator='sqrt(A), A=Psi(L_original)',changed_clock_semigroup='S_z=z/(2sqrt(pi)) integral_0^infinity t^(-3/2) exp(-z^2/(4t)) T_t dt',changed_full_algebra_angle_pi_units='1/8',changed_uniform_operator_bound=enc(1/(R.pi()/4).cos().sqrt()),changed_resolvent_outside_sector_pi_units='3/8',changed_resolvent_bound=enc(1/((3*R.pi()/8).cos().sqrt()*(R.pi()/16).sin())),changed_deck_complex_multiplier=dict(real=enc((-C(B(lam.sqrt()))*z).exp().real()),imag=enc((-C(B(lam.sqrt()))*z).exp().imag())),original_clock_not_identified_with_square_root_clock=True)
if __name__=='__main__':cli(run)
