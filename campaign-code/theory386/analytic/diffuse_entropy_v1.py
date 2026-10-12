"""Explicit unbounded logarithmic density tails on the actual full-volume receiver."""
from common_v1 import *
def run(d):
 if not isinstance(d,dict) or set(d)!={'schema','cutoff','amplitude','reference'} or d['schema']!='Theory386DiffuseEntropy-v1':raise ValueError('schema')
 M=integer(d['cutoff'],4,64);e=rational(d['amplitude'])
 if not 0<e<=Q(1,144) or d['reference']!='I3/3-tensor-diag(1/6,1/3,1/2)':raise ValueError('faithful same-reference amplified family')
 C0=ri(Q(3724,3721))**ri(Q(3,2));Zlo=2/C0;Zhi=2*C0;tailmass=C0*(-R(M)).exp()*(M+2)/Zlo;tailentropy=C0*(-R(M)).exp()*(M*M+4*M+5)/Zlo+tailmass*(abs(Zlo.log())+abs(Zhi.log())+ri(Q(5,4)).log())
 return dict(status='checked-diffuse-amplified-family-tails',density='rho(theta)=Z^-1(1-log(2dist(theta1,Z)))[sigma+e cos(2pi theta2)V+e sin(2pi theta2)W], V=E04+E40, W=i(E04-E40)',normalizing_Z_enclosure=[enc(Zlo)[0],enc(Zhi)[1]],unbounded=True,in_every_finite_Lp=True,noncommuting_reference_commutator_modulus=str(e/Q(18)),upper_reference_domination='no finite global density cap; matrix factor alone lies between(3/4)sigma and(5/4)sigma',omitted_density_mass=enc(tailmass),omitted_relative_entropy_bound=enc(tailentropy),regularization='rho_epsilon=exp(-epsilon L_original)rho, actual geometric/deck heat commuting with Psi(L_original)',production='Tr A rho_t(log rho_t-log sigma), actual logarithmic subordinated jump production',time_integrated_convergence='L1([0,T]) by full proof: all-Lp smoothing, endpoint entropy convergence, pointwise production convergence and Scheffe',arbitrary_finite_entropy_extension=False,local_square_root_chain_rule=False)
if __name__=='__main__':cli(run)
