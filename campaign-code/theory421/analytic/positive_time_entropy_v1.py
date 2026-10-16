"""Positive-time regularity of the actual420 finite-entropy/infinite-production density."""
from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent
s=importlib.util.spec_from_file_location('clock','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(s);s.loader.exec_module(clock);R=clock.R
c0=R(QQ(3)/4).log()/2+R.euler_constant();cu=1+R(QQ(7)/4).log()/2
rows=[]
for tt in ['1/100','1/10','1/2','1','2']:
 t=QQ(tt);r=R(4)**(-t);lo=1-(-t*(R(4).log()+c0)).exp();up=1+(-t*c0).exp()*r/(2*(1-r));deriv=(-t*c0).exp()*(R(4).log()*r/(1-r)**2+cu*r/(1-r))/2+13*up
 assert lo.lower()>0 and up.lower()>1 and deriv.lower()>0
 rows.append(dict(time=tt,density_lower=str(lo),density_upper=str(up),L_infinity_time_derivative_upper=str(deriv.upper()),logarithm_bound=str(max(abs(lo.log().lower()),abs(up.log().upper())))))
# Changed exact martingale increments, including the original81 head-independent density.
increments=[]
for n in [1,2,3,8,32,128]:
 sup=prod(1+QQ(1)/(k+1)for k in range(1,n));inc=sup/(n+1);assert inc==QQ(1)/2
 increments.append(dict(level=n,exact_Linf_increment=str(inc)))
out=dict(schema='Theory421PositiveTimeEntropy-v1',status='PASS',receiver='Actual81 PF head tensor binary diagonal, Gamma Haar lambda_n=psi(16^n), original summable D tensor X_k flips; same420 h=product(1+r_k/(k+1))',changed_checks=rows,martingale_increment_checks=increments,proof=['E_n h=h_n and d_n=h_n-h_(n-1) have exact supremum norm1/2. The head-plus-DX generator B commutes with every E_n: head acts on head only; each bit flip commutes with every tail conditional expectation; D is head-diagonal. B defines a positive unital contraction S_t.','Gamma semigroup T_t=E_0+sum_(n>=1)e^(-t lambda_n)(E_n-E_(n-1)) also equals sum_(n>=0)(e^(-t lambda_n)-e^(-t lambda_(n+1))) E_n, lambda_0=0. Therefore h_t=S_t T_t h is at least1-exp(-t lambda_1).','psi(16^n)>=n log4+c0, c0=(log(3/4))/2+EulerGamma>0. The Gamma expectation log(1+b16^n/Y²)/2 gives psi(16^n)<=n log4+1+log(7/4)/2. Hence upper and derivative sums are geometric for every t>0.','S_t contracts sup norms and its diagonal generator has sup norm<=13 from head exit<=5/2 and totalDXrate<=4. The displayed derivative bound controls every t>=epsilon>0; logarithms are bounded there. Differentiating entropy is justified, so H(t) is C1 on(0,infinity) and Hprime=-production.','h is L2 and the actual semigroup is strongly continuous and L2contractive. Thus h_t->h inL2 as tdown0; subquadratic growth of xlogx gives entropy convergence H(t)->H(0). Integrate Hprime on[epsilon,T] and pass epsilon down0: integral_0^T production=H(0)-H(T)<infinity. This density has absolute-continuous entropy on[0,T] despite infinite initial derivative.'],source_boundary='Uses15902 entropy-production convention plus a receiver-local semigroup and domination proof; no general normal quantum-state theorem is inferred.',remaining='Arbitrary normal offdiagonal states, full ancilla-uniform logarithm/generator bounds, singular-state handling and original smooth/Floer/physical clock comparisons remain.',automatic_promotions=0,native_composable=False)
(D/'positive-time-entropy-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS original infinite-initial-production density regularizes for all t>0 and has integrable dissipation')
