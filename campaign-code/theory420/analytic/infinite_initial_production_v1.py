"""Normal finite-entropy actual diagonal state with infinite initial dissipation."""
from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent
sp=importlib.util.spec_from_file_location('clock','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(sp);sp.loader.exec_module(clock);R=clock.R
sp=importlib.util.spec_from_file_location('head','campaign-code/theory416/analytic/quantum_haar_v1.py');head=importlib.util.module_from_spec(sp);sp.loader.exec_module(head);pi,G,_,_=head.head();rate=sum(pi[i]*(4 if i<40 else 1)for i in range(81))
rows=[]
for N in [2,4,8,16,32]:
 entropy=R(0);p=R(0);flip=R(0);low=QQ(0);l2=QQ(1)
 for k in range(1,N+1):
  a=QQ(1)/(k+1);aa=R(a);atanh=((1+aa)/(1-aa)).log()/2
  entropy+=((1+aa)*(1+aa).log()+(1-aa)*(1-aa).log())/2
  lam=clock.psi(clock.C(16**k)).real();assert lam.lower()>(R(4).log()*k).lower()
  p+=lam*aa*atanh;flip+=2*R(rate)*R(QQ(1)/2**k)*aa*atanh;low+=QQ(k)/(k+1)**2;l2*=1+a*a
 assert entropy.upper()<QQ(2)/3 and R(l2).upper()<R(1).exp().lower() and(p-R(4).log()*low).lower()>0
 rows.append(dict(N=N,entropy=str(entropy),Gamma_production=str(p),actual_DX_production=str(flip),production_lower_harmonic_coefficient=str(low),L2_density_squared=str(l2)))
out=dict(schema='Theory420InfiniteInitialProduction-v1',status='PASS',receiver='Actual81 PF head times binary classical diagonal inside the actual UHF Gamma-Haar plus summable D tensor X_n QMS',density='h=product_(k>=1)(1+r_k/(k+1)), r_k=independent Rademacher coordinate, and head density sigma_PF',normality='h_N is positive mean1 L2martingale with ||h_N||2²=product(1+(k+1)^-2)<=exp(1). Hence h_N→h in L2/L1 and defines a normal state. Sum logarithms converges almost surely, so h>0 almost surely.',finite_entropy='D(h||1)=sum d(1/(k+1)) <=(2/3)sum(k+1)^-2 <2/3, by martingale entropy approximation; d(a)=((1+a)log(1+a)+(1-a)log(1-a))/2.',production_formula='P_N=sum_k<=N [psi(16^k)+2*2^-k E_sigma(D²)] a_k atanh(a_k). Head term0. Gamma term uses each independent r_k at Haar levelk. ActualDX flip term nonnegative.',divergence='psi(16^k)>=k log4+c0>k log4, atanh(a)>=a. Thus P_N>=log4 sum k/(k+1)^2→infinity.',derivative_at_zero='On the invariant classical diagonal, conditional expectation onto firstNbits commutes with the actual generator. Entropy chain rule and DPI make full entropy loss >= finiteN marginal entropy loss. Taking liminf_tdown0 then N→infinity gives infinite right initial dissipation for this normal finite-entropy state.',changed_checks=rows,remaining='This obstructs finite instantaneous production for every normal finite-entropy input at t0. It does NOT obstruct locally integrable production/absolute continuity or positive-time regularization; their uniform generator/logarithm comparison remains to be proved for the actual allscale receiver.',automatic_promotions=0,native_composable=False)
(D/'infinite-initial-production-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual normal finiteentropy/infiniteinitialproduction example')
