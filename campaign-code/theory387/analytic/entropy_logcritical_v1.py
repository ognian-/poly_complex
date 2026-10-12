"""Exact critical-log tails: finite entropy outside every Lp, infinite initial jump production."""
from common_v1 import *
def run(d):
 strict(d,'schema logarithmic_power cutoff_log amplitude reference','Theory387EntropyLogCritical-v1')
 p=rational(d['logarithmic_power']);L=integer(d['cutoff_log'],4,128);e=rational(d['amplitude'])
 if not 2<p<=3 or not 0<e<=Q(1,144) or d['reference']!='I3/3-tensor-diag(1/6,1/3,1/2)':raise ValueError('finite entropy critical log range and same faithful reference')
 # r=exp(-v), f dr=v^-p dv for v>=2, patched by1 away from r<e^-2.
 tail=ri(L)**ri(1-p)/ri(p-1);entropy=ri(L)**ri(2-p)/ri(p-2)
 # integral_L^M v^(2-p) dv diverges for p<=3. Infinite initial production is not UI failure.
 return dict(status='checked-finite-entropy-critical-log-class',density='f(r)=1/[r log(1/r)^p] on0<r<exp(-2), patched positive bounded elsewhere; rho=Z^-1 f R with fixed faithful R=sigma+e(E04+E40)',power=str(p),outside_every_Lp_pgreater1=True,finite_entropy=True,unnormalized_tail_mass=enc(tail),unnormalized_entropy_tail_upper=enc(entropy),initial_original_Psi_production='infinite: local subordinate jump kernel >=c/|r-s| and sector 2sqrt(r)<s<r^(1/4) gives c f(r) log²(1/r)',production_UI_disproved=False,time_integrated_UI='open for this class; infinite time-zero production cannot disprove integrated UI',source_square_root_chain_rule=False,actual_same_reference_noncommuting=True)
if __name__=='__main__':cli(run)
