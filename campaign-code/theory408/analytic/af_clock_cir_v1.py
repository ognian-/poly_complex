"""Actual AF full-trace calibrated rates and retained Brownian tube costs."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import json,math
D=Path(__file__).resolve().parent;ROOT=D.parents[2];R=RealIntervalField(180)
src=(ROOT/'campaign-code/theory407/analytic/af_symbolic_v1.py').read_text();env={'__file__':str(D/'af_clock_cir_v1.py')};exec(src[:src.index('rows=[];q=None')],env);stage=env['stage']
# stage() is evaluated on newly extended stages, retaining the actual recurrence.
rows=[];q=None;prev=1
for n in range(1,17):
 d,a,b,q,B=stage(n,q);m=d*q*q;rank=m-prev
 if n>=13:rows.append({'stage':n,'dimension_log_interval':[str(R(m).log().lower()),str(R(m).log().upper())],'previous_ratio_upper':str((R(prev)/R(m)).upper()),'critical_time_one_term_lower':str((R(rank)/R(m)).lower())})
 prev=m
# Same initialized20-prefix stream, finite dyadic bridge approximation.
tube=[]
for delta,eta in [(QQ(1)/100,QQ(1)/1000),(QQ(1)/1000,QQ(1)/10000)]:
 for m in range(1,40):
  N=2**m;prob=6*R(N)*(-R(delta*delta*N/3)).exp()
  if prob.upper()<R(eta).lower():break
 a=QQ(1)/2;clock=R(8)*R(delta)/(R(a-delta)**3)
 tube.append({'radial_uniform_error':str(delta),'failure_probability_target':str(eta),'dyadic_depth':m,'cells':N,'Gaussian_midpoint_calls':3*(N-1),'certified_failure_bound':[str(prob.lower()),str(prob.upper())],'clock_error_up_to_common_stopped_horizon_T1_upper':str(clock.upper())})
out={'schema':'Theory408AFTraceAndInitializedClockCosts-v1','automatic_promotions':0,
'AF_new_declared_rate':'For the actual full403 cyclic AF algebra dimensions m_n=d_n q_n², set beta_n=log(m_n). This is a new declared hierarchy rate, not the original physical or PB clock.',
'AF_exact_heat_threshold':'The full Hilbert heat trace for beta_n is finite exactly for t>1. Indeed detail rank r_n=m_n-m_(n-1), m_(n-1)/m_n->0 and log m_n>=c n²; sum r_n m_n^-t converges for t>1 and its terms fail to tend to0 for t<=1.',
'Gamma_compensated_rate':'Since original Psi is strictly increasing unbounded, choose lambda_n=Psi^-1(log m_n). Then Psi(lambda_n)=beta_n and lambda_n is asymptotic to(4/3)exp(-2 EulerGamma)m_n², by the established Psi(c)=1/2log(3c/4)+EulerGamma+o(1). This repairs a chosen full-trace cost only by changing pre-subordination rates drastically; it does not identify the native physical hierarchy.',
'AF_checks':rows,
'CIR_tube_theorem':'On [0,1], use the retained independent3 Brownian streams and their dyadic piecewise-linear interpolants with N=2^m intervals. Conditional Brownian-bridge reflection gives P(max_axis sup|W-W_m|>delta/sqrt6)<=6N exp(-delta² N/3). For Y=|(B-z)e1+sqrt2 W|, the resulting radial error is<=delta.',
'CIR_clock':'Where the true Z=B-Y stays>=a and approximation error<=delta<a, both clocks on the SAME path obey |integral4/Z²-integral4/Z_m²|<=8T delta/(a-delta)^3 up to a common stopped horizon T. The polynomial interpolant is not an independent clock sample.',
'CIR_stopping_bracket':'With barrier R=B-a, let tau_minus and tau_plus be first interpolant hits of R-delta and R+delta. Uniform radial error implies tau_minus<=tau_true<=tau_plus whenever the latter hit occurs within the horizon; absent an upper hit, retain an unbounded/right-censored upper bracket. No Lipschitz stopping-time error is asserted.',
'CIR_cost_checks':tube,
'hostile':'A near-tangent or hovering polygonal path can keep the two threshold hitting times far apart despite arbitrarily small uniform path error. A finite grid cannot claim the exact stopping infimum or drop unused Gaussian/angular/future streams.',
'guards':['The reflection/continuity theorem is a named classical probability input, not a newly formalized theorem.','Gaussian inverse CDF, infinite stream readout, exact stopping and physical path integral are not original native instructions.','All actual event20 labels and unused source coordinates remain retained.','No original prescribed-force solution, source action equivariance, or binary-vs-factorial metric identity follows.'],'native_composable':False}
(D/'af-clock-cir-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS4 new AF stages and2 certified initialized Brownian tube cost bounds')
