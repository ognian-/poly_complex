"""Original deck jump entropy production and finite-entropy boundary approximation."""
from common_v1 import *
import runpy
ROOT=Path(__file__).resolve().parents[3];jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','q','n','time','energy_convention'} or d['schema']!='Theory385EntropyBoundary-v1':raise ValueError('schema')
 q=rational(d['q']);n=integer(d['n'],2,10**9);t=rational(d['time'])
 if not 1<=q<=200 or not 0<t<=16 or d['energy_convention']!='original-logarithmic-jump-production':raise ValueError('actual generator/energy guard')
 lam=jet(3*q,Q(1),64,24)[0];r=(-lam*ri(t)).exp();v=[R(3)-2/ri(n),1/ri(n),1/ri(n)];h=[1+r*(x-1) for x in v];limit=[1+2*r,1-r,1-r]
 def ent(xs):return sum(x*x.log() for x in xs)/3
 I=lam*sum((x-1)*x.log() for x in h)/3;local=4*lam*(1-(sum(x.sqrt() for x in h)/3)**2)
 integral=ent(v)-ent(h);target=R(3).log()-ent(limit)
 return dict(status='checked-original-jump-boundary',lambda_interval=enc(lam),density_at_time=[enc(x) for x in h],logarithmic_production=enc(I),four_sqrt_Dirichlet_energy=enc(local),strict_regular_identity_defect=enc(I-local),integrated_log_production=enc(integral),limiting_integrated_log_production=enc(target),integrated_difference=enc(target-integral),finite_entropy_initial_limit=['3','0','0'],time_integrated_convergence='Scheffe: nonnegative productions converge for t>0 and total integrals converge by the explicit entropy endpoints',source39_original_regular_4E_identity=False,full_unrestricted_density_extension=False)
if __name__=='__main__':cli(run)
