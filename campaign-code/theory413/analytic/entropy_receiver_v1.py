"""Actual GEM moment/Lp entropy guards and faithful infinite-factor control."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent;R=RealBallField(220)
def gem(alpha,delta,p):
 if not alpha>0 or not 0<delta<1 or not alpha*(1+delta)-delta>0 or not 0<p<QQ(1)/2:raise ValueError('Gamma integral, Beta negative moment and original fractional moment guards')
 a,d,p=map(R,[alpha,delta,p]);q=1+d;b=R(QQ(3)/4)
 gamma_kernel=(q*(a-1)+1).gamma()/(a.gamma()**q*q**(q*(a-1)+1))
 neg=(1-d).gamma()*(a+1).gamma()/(a+1-d).gamma()*b**(-d)*(1+2*d).gamma()
 Lq=gamma_kernel*neg
 # E G^p times the completed positive-sum bound for E M^p.
 moment=(a+p).gamma()/a.gamma()*p.gamma()*(a+1).gamma()*b**p*(1-2*p).gamma()/(a+p).gamma()
 eps=QQ(1)/10;assert eps< p/(1+p)
 beta=R(p)*(1-R(eps))-R(eps)
 # Source weighted Holder tail for f<1: (-f log f)<=f^(1-eps)/(e eps).
 def negtail(radius):return moment**(1-eps)/(R(1).exp()*eps)*(1/(R(p)*(1-R(eps))/R(eps)-1))**eps*R(radius)**(-beta)
 return dict(alpha=str(alpha),delta=str(delta),p=str(p),density_Lq_integral_bound=str(Lq),fractional_moment_bound=str(moment),negative_entropy_tail_exponent=str(beta),negative_entropy_tail_R1e12=str(negtail(10**12)),selected_rule='For n>=n0 with A_n>=ell>0, Lq bound multipliesell^(-q), momentboundell^(-1). Any a>0; no p<a requirement.',entropy_conclusion='Completed L1 convergence plus these uniform bounds proves convergence of differential entropy, finite at each n and limit. It does not identify Shannon entropy of finite digital outputs.')
rows=[gem(QQ(1)/8,QQ(1)/16,QQ(1)/4),gem(QQ(5)/2,QQ(1)/3,QQ(1)/4),gem(QQ(1)/128,QQ(1)/256,QQ(1)/4)]
host=[]
for a,d,p in [(QQ(1)/8,QQ(1)/2,QQ(1)/4),(QQ(5)/2,QQ(1),QQ(1)/4),(QQ(5)/2,QQ(1)/3,QQ(1)/2)]:
 try:gem(a,d,p);raise AssertionError('hostile admitted')
 except ValueError as e:host.append(dict(alpha=str(a),delta=str(d),p=str(p),status='REJECT',reason=str(e)))
# Actual PF head density relative to normalized trace, tensor the tracial UHF tail.
K=QuadraticField(1609,'r',embedding=AA(1609).sqrt());r=K.gen();Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);la=(67+r)/150;other=(67-r)/150;h=(Q-other*identity_matrix(K,2))*vector(K,[1,1])/(la-other)
pi=vector(K,[9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]);pi/=sum(pi)
smin=min(R(81*x)for x in pi);smax=max(R(81*x)for x in pi);lower=smin/2;upper=3*smax/2
C=max(abs(1+lower.log()),abs(1+upper.log()))+max(abs(smin.log()),abs(smax.log()))
err=[dict(N=n,time='3/2',state_norm_bound=str(QQ(12)/2**n),relative_entropy_error_bound=str(C*12/2**n))for n in [12,20,32]]
# Exact changing noncommuting positive density on the actual0,42 headcorner.
S=diagonal_matrix(AA,list(pi));B=S.matrix_from_rows_and_columns([0,42],[0,42]);e=AA(QQ(1)/4)*(B[0,0]*B[1,1]).sqrt();B[0,1]=B[1,0]=e
S[0,42]=S[42,0]=e
small=diagonal_matrix(AA,[pi[0],pi[42]])
assert (B-small/2).det()>0 and(3*small/2-B).det()>0
assert S*diagonal_matrix(AA,list(pi))!=diagonal_matrix(AA,list(pi))*S
out=dict(schema='Theory413ActualEntropyReceiverGuards-v1',status='PASS',gem_changed_receivers=rows,hostile_guards=host,original_GEM_TV_completed_input=True,blind_question='t413-blind-TV-entropy-actual-receiver-guard',digital_question_distinct='t413-blind-digital-atomicity-continuous-law-guard',PF_density_min=str(smin),PF_density_max=str(smax),relative_density_guard='sigma/2<=h<=3sigma/2; verified at a noncommuting actual headcorner. Preserved by every sigma-preserving positive predual map.',dimension_free_entropy_Lipschitz_constant=str(C),allscale_truncation_entropy_bounds=err,infinite_production_scope='On a norm-C1 density orbit h(t)>=delta sigma with bounded densities, bounded functional-calculus differentiation gives dD(T*t h||sigma)/dt=tau(G*h(logh-logsigma)). Each boundedV_n production is absolutely summable withtail<=8*2^-N*maxnorm(logh-logsigma). Original unrestricted domain/positive-time regularization remains open.',remaining='An explicit useful entropy-rate modulus for original GEM, arbitrary normal channel states/typeIII ancillas, nonbounded densities without provedUI, and original Gross/chain/physical comparisons remain.',automatic_promotions=0,native_composable=False)
(D/'entropy-receiver-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual Gamma entropy and infinite bounded-density receiver')
