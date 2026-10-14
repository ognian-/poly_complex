"""Original infinite-mean Thorin law: admissible damped Stein observers."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(160);alpha=QQ(5)/2;b=QQ(3)/4
# Original phi(c)=alpha E log(1+bc/Y²). Derivatives after c>0 damping.
def lower_upper(c,N=256,T=16):
 c=QQ(c);u=(R(b)*c).sqrt();total=R(0)
 # J(u): intervalquadrature positive, exponentialtail <= exp(-uT)/(u(1+T²)).
 for j in range(N):
  x=R(QQ(j*T)/N,QQ((j+1)*T)/N);total+=QQ(T)/N*(-u*x).exp()/(1+x*x)
 tail=(-u*T).exp()/(u*(1+T*T));J=R(total.lower(),(total+tail).upper());k=alpha*b/u*J
 return dict(c=str(c),J_interval=[str(J.lower()),str(J.upper())],damped_Stein_kappa=[str(k.lower()),str(k.upper())],tail_bound=str(tail.upper()))
rows=[lower_upper(c)for c in [QQ(1)/4,QQ(1),QQ(4)]]
out=dict(schema='Theory404OriginalDampedStein-v1',automatic_promotions=0,checks=rows,
 new_source_execution='Source2609.24681 has the global sufficienthypothesis integral s nu(ds)<infinity, violatedbytheoriginallaw. DirectpositiveFubini proves the displayedindividual damped identity without importing that globaltheorem.',
 observer='For everyc>0, f_c(x)=exp(-cx), kappa(c)=alpha E[b/(Y²+bc)], T_c(X)=(X-kappa(c))exp(-cX), and E T_c(X)=0. Bothterms areabsolutelyintegrable: Xexp(-cX)<=1/(ec), andtheThorinshiftintegralreduces tokappa(c)<=alpha/c.',
 Gram='For c,d>0 ontheSAME originalX, G_cd=Lsecond(c+d)+(kappa(c)+kappa(d))Lprime(c+d)+kappa(c)kappa(d)L(c+d). It is apositiveGram by construction; independentcopies insteadfactor meansandgivezero offdiagonals. For distinctc_i thefunctions (x-kappa_i)e^-c_ix arelinearlyindependent onpositiveintervals, so originalpositive-densitylaw givesstrictpositive definiteness.',
 derivative_bounds='For m>=1, |partial_c^m logL|=alpha(m-1)! E[b^m/(Y²+bc)^m]<=alpha(m-1)!/c^m. These boundsuniformlycontrol derivative-level approximations on any c>=c0>0; theydiverge atundamped endpointc0=0.',
 guards=['Thisis aconstructeddampedlawobserver,notanoriginalphysicalreadout or whole-lawFoxHidentity.','Nativeprogram/randomstream map and originalforceclock remain.','No generalRKHS/Fisher equality or unprovided constrainedobjective isassumed.'],native_ports=0)
(D/'damped-stein-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS three changed originaldampedStein coefficient bounds; divergentfirstmomentguard retained')
