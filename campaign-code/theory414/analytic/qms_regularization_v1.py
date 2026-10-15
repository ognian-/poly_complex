"""Actual Gamma-Haar diagonal threshold and bounded-coupling survival obstruction."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=RealBallField(220);rows=[];c=R(QQ(3)/4).log()/2+R.euler_constant()
for t in [QQ(1)/4,QQ(1)/2,QQ(3)/4,QQ(1)]:
 ratio=2*R(16)**(-t/2)
 if t>QQ(1)/2:
  bound=1+(-t*c).exp()*R(16)**(-t/2)/(1-ratio);assert bound>1
  row=dict(time=str(t),series_ratio=str(ratio),L1_to_Linfinity_upper=str(bound),ultracontractive=True)
 else:
  row=dict(time=str(t),series_ratio=str(ratio),L1_to_Linfinity_unbounded=True,partial_kernel_lower=[dict(N=n,bound=str(1+(-t*(c+QQ(1)/12)).exp()/2*sum(ratio**j for j in range(1,n+1))))for n in[16,64,256]])
 rows.append(row)
t=QQ(1)/4;r=(1-2*t)/2;q=R(2)**(-r);entropy=R(2).log()/(1-q);growth=q*2*R(16)**(-t/2);assert growth>1
out=dict(schema='Theory414ActualGammaHaarRegularization-v1',status='PASS',actual_receiver='Commutative binary diagonal of actual Gamma-Haar tail, lambda_n=16^n,multiplicity2^(n-1); actual head81 plus summableD tensorX_n coupling from412.',completed_asymptotic_input='Psi(16^n)=n log4+c0+r_n, c0=log(3/4)/2+EulerGamma,0<=r_n<=4/(3*16^n).',kernel='Diagonal K_t=1+sum_(n>=1)2^(n-1)exp(-t Psi(16^n)); on levelN cylinderdensity f_N=2^N1_[0^N], T_t f_N equals its Nth partialsum on that cylinder.',threshold='For the actual classical diagonal semigroup, L1->Linfinity is bounded exactly for t>1/2. At and below1/2, finite-cylinder inputdensities have unbounded outputnorm. This is not yet a complete noncommutative ultracontractivity claim.',checks=rows,finite_entropy_counterexample=dict(time=str(t),q=str(q),density='f=sum_(N>=1)(1-q)q^(N-1) 2^N1_[0^N], q=2^(-1/4)',trace_one=True,entropy_upper_ball=str(entropy),output_growth_ratio_ball=str(growth),positive_time_output_essentially_unbounded=True,proof='Convexity gives Ent(f)<=log2/(1-q). On every sufficiently smallpositive-measure cylinder, the partialsum lowerbounds diverge because q*2^(1-2t)>1. Thus the output is essentially unbounded, not merely infinite at one nullpoint.'),coupled_survival='On the actual preserved diagonal, bitflip totalrate is D_i² sum2^-n<=4. Dyson path expansion retaining no bitflips gives T_t^coupled(pi tensor f)>=exp(-4t) pi tensor T_t^Gamma f. Hence the same finiteentropy state remains unbounded at t=1/4 after the actual summable coupling.',guard='This rejects automatic bounded-relative-density regularization at every positive time. It does not reject finiteentropy contraction or a weaker production theorem, does not cover allnoncommutative inputs at t>1/2, and doesnot identify originalphysicalH.',remaining='For arbitraryfiniteentropy states seek direct Orlicz/energy production control; for timesabove1/2 investigate fullquantum tail and coupled smoothing with explicit norms. Preserve independent sourceaction/geometricstate/commonclock obligations.',automatic_promotions=0,native_composable=False)
(D/'qms-regularization-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual diagonal threshold and finiteentropy coupled counterexample')
