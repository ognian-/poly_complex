"""Scalar exact estimates supporting written complete-sector and delayed UI proofs."""
import json
from pathlib import Path
from sage.all import QQ,RealIntervalField
R=RealIntervalField(160);D=Path(__file__).parent
# psi_delta(lambda)<=delta lambda/2 since nu(s)<=1/(2s).
# e^-vPsi(lambda)<=exp(-v*c0)lambda^-v/2 for lambda>=1.
# split atlambda=delta^-1/2; forv=1 the high branch bound for(1+loglambda)lambda^-1/2 uses lambda^-1/4 times global maximum.
rows=[]
for n in [8,16,32,64]:
 delta=QQ(2)**(-n);low=R(delta).sqrt()/2;high=8*R(delta)**(QQ(1)/8);rows.append(dict(delta=str(delta),dimensionless_spectral_upper=str((low+high).upper().exact_rational())))
out=dict(actual_metric='H=I+Re(aa*), a_i=z_i/(64+sumz); uniformly positive smooth periodic; mu=normalized sqrt(detH)',metric_eigenvalue_bounds=['1','3724/3721'],heat_kernel_theorem={'source':'Coulhon-Sikora math/0609429,Theorem4.3 andCorollary4.4','URL':'https://arxiv.org/pdf/math/0609429','hypotheses':['complete compact smooth positive metric','continuous heat kernel','Davies-Gaffney from local metric energy','doubling volume and ondiagonal bound']},subordination_theorem={'source':'Gomilko-Tomilov1408.1417,Theorem1.1','URL':'https://arxiv.org/pdf/1408.1417','hypotheses':['bounded holomorphic C0 semigroup','literal Psi Bernstein']},complete_uniformity='Apply scalar kernel estimate on c0 direct sum_n C(M;M_n), a C0 semigroup; one subordination theorem gives one bound for alln. Fixed C[G] tensor identity is retained.',heat_sector='any closed |argz|<=theta<pi/2',Psi_resolvent_sector='theta=pi/4; exists finite Ktheta independent of matrix amplification',explicit_numeric_Ktheta=False,weak_star_extension='normal real-time kernels and bounded analytic extension; smooth weak-star core retained',delayed_cusp_UI={'uniform_time_range':'tau>=11/4; split s0=7/4 for L1toL2 and v>=1','simpler_computed_case':'tau>=11/4 withs0=7/4 andv=1','initial_family':'original normalized capped critical-log cusp, uniformlyL1 and fixed positive floor','bound':'I_delta(rho_N(tau))<=C_tau [delta^(1/2)+delta^(1/8)] uniformlyN for tau>=11/4','constant':'depends on fixed heatL1toL2 norm, reference floor, finite receiver, time; independentN,delta','spectral_checks':rows,'time_to_zero_limit_settled':False,'full_LlogL_chain_rule':False},automatic_promotions=0,native_composition=False)
(D/'semigroup-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
