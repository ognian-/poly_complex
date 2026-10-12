"""Optimize the actual-metric Harnack time before original-Psi subordination."""
from common_v1 import *
def run(d):
 strict(d,'schema q heat_time clock_time receiver','Theory388DoeblinTime-v1');q,s,t=[rational(d[k])for k in ['q','heat_time','clock_time']]
 if not 1<=q<=8 or not Q(1,4)<=s<=2 or not 32<=t<=64 or d['receiver']!='Theory359-epsilon-cubed1/64-full-crossed-E81':raise ValueError('actual metric, changed Harnack time and complete fixed algebra')
 diam2=3*R.pi()**2*ri(Q(3724,3721));K=R(100);geo=(-diam2/ri(s)-ri(Q(3,2))*K*ri(s)).exp()/8;deck=1-(-3*ri(q*s)).exp();plow=(-R(1)).exp()*ri(Q(7,4)).log()/2;sub=1-(ri(s)-ri(t)*plow).exp()
 if sub.lower()<=0:raise ValueError('subordinator bound nonpositive')
 old=(-diam2-ri(Q(3,2))*K).exp()/8;eta=geo*deck*sub
 return dict(status='checked-actual-metric-time-optimized-minorant',q=str(q),heat_time=str(s),clock_time=str(t),geometric_minorant=enc(geo),ratio_to_same_geometric_bound_at_time1=enc(geo/old),stationary_heat_time=enc((diam2/(ri(Q(3,2))*K)).sqrt()),eta=enc(eta),complete_order='T_clock_time>=eta E_C[C3^4];81-dimensional fixed algebra retained',source_domain='same actual metric closed manifold with Ricci>=-100g and same joint deck generator',new_domain_theorem=False,receiver_map_not_supplied=True,weakstar_sectoriality_not_inferred=True)
if __name__=='__main__':cli(run)
