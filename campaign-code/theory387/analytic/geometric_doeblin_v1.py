"""A deliberately conservative numerical minorant for the actual metric and clock."""
from common_v1 import *

def run(d):
 strict(d,'schema q heat_time clock_time receiver','Theory387GeometricDoeblin-v1')
 q,s,t=[rational(d[k])for k in ['q','heat_time','clock_time']]
 if not 1<=q<=8 or s!=1 or t!=32 or d['receiver']!='Theory359-epsilon-cubed1/64-full-crossed-E81':raise ValueError('actual pinned metric and declared certified times')
 C0=ri(Q(3724,3721));diam2=3*R.pi()**2*C0;K=R(100)
 geo=(-diam2-ri(Q(3,2))*K).exp()/8;deck=1-(-3*ri(q)).exp()
 psilow=(-R(1)).exp()*(R(QQ(7)/4)).log()/2
 sub=1-(1-ri(t)*psilow).exp()
 if sub.lower()<=0:raise ValueError('subordinator time too short')
 eta=geo*deck*sub;bnorm=2*(1+2/R(1).exp());local=R(2).sqrt()*(R.pi()**2/48+bnorm).exp();M=8*local/(1-eta)*(R(QQ(1)/2)+ri(t)/(-(1-eta).log()))
 return dict(status='checked-geometric-relative-Doeblin-pair',q=str(q),tau=str(t),eta=enc(eta),geometric_heat_minorant=enc(geo),branch_deck_factor=enc(deck),subordinator_tail_lower=enc(sub),Psi1_lower=enc(psilow),Ricci_lower_bound='Ricci >= -100 g from explicit first/second metric derivative estimates in proof',diameter_squared_upper=enc(diam2),complete_derivative_bound=enc(M),full_fixed_algebra='C[C3^4], dimension81 before ancilla',minorant_order='T_tau >= eta E_infinity in complete positive order',not_scalar_primitive=True,coarse_not_optimal=True)
if __name__=='__main__':cli(run)
