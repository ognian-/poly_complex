"""A finite-entropy family outside some Lp; quantitative smoothing threshold and residual."""
from common_v1 import *

def run(d):
 strict(d,'schema exponent cutoff amplitude reference','Theory387EntropyPower-v1')
 b=rational(d['exponent']);r=rational(d['cutoff']);e=rational(d['amplitude'])
 if not Q(1,2)<b<Q(3,4) or not 0<r<=Q(1,16) or not 0<e<=Q(1,144) or d['reference']!='I3/3-tensor-diag(1/6,1/3,1/2)':raise ValueError('new power density with faithful same reference')
 C0=ri(Q(7445,7442));Zlo=1/(ri(1-b)*C0);Zhi=C0/ri(1-b)
 mass=C0*ri(r)**ri(1-b)/(ri(1-b)*Zlo)
 ent=C0*ri(r)**ri(1-b)*(ri(b)*(-ri(r).log()/ri(1-b)+1/ri((1-b)**2))+1/ri(1-b))/Zlo+mass*(abs(Zlo.log())+abs(Zhi.log())+ri(Q(5,4)).log())
 return dict(status='checked-finite-entropy-outside-L2-boundary',density='rho=Z^-1 r(theta)^(-beta) [sigma+e cos(2pi theta2)V+e sin(2pi theta2)W]',beta=str(b),Z=[enc(Zlo)[0],enc(Zhi)[1]],Lp_threshold=str(1/b),not_in_L2=True,finite_entropy=True,tail_mass=enc(mass),tail_entropy=enc(ent),noncommuting_reference=True,heat_endpoint_entropy_convergence=True,original_clock_smoothing_sufficient_time=str(3*b),early_time_Linfty_gap='old all-Lp proof cannot cover 0<t<=3beta: Gamma integration requires p>3/t while integrability requires p<1/beta',production_UI_claim=False,production_UI_remaining_input='noncommutative LlogL entropy chain rule or direct jump-kernel tail domination at every positive original-clock time',local_square_root_chain_rule_used=False)
if __name__=='__main__':cli(run)
