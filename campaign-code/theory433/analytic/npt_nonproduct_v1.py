"""Independent coherence corners: a genuine nonproduct NPT family."""
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(224)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','delta','weight','coherence_ratio'}or z['schema']!='Theory433NPTNonproductRequest-v1'or z['receiver']!='actual-M27-plus-M27-independent-coherence-corners':raise ValueError('actual conditional-marginal nonproduct receiver required')
 delta=rational(z['delta'],QQ,QQ(1)/100000,QQ(1)/100);w=rational(z['weight'],QQ,QQ(1)/4,QQ(3)/4);ratio=rational(z['coherence_ratio'],QQ,-3,3)
 if ratio==1:raise ValueError('changed nonproduct corner required')
 q=QQ(2)/5;c=[delta/2,ratio*delta/2];norm=2+25*delta*delta;weights=[w,1-w];probs=[q,1-q]
 # The two active equal-diagonal blocks commute, so their +/- eigenvalues
 # give an exact scalar decomposition; all25 unchanged entries are retained.
 eigen=[[R(weights[i]*(1+s*c[i])/norm)for s in [-1,1]]+[R(weights[i]*delta*delta/norm)]*25 for i in range(2)]
 diagonal=[[R(weights[i]/norm)]*2+[R(weights[i]*delta*delta/norm)]*25 for i in range(2)]
 total=[sum(eigen[i][j]for i in range(2))for j in range(27)];ref=[[R(probs[i]/norm)]*2+[R(probs[i]*delta*delta/norm)]*25 for i in range(2)]
 H=R(0);PD=R(0);PR=R(0)
 for i in range(2):
  for j in range(27):
   a=eigen[i][j];lr=(a/ref[i][j]).log();H+=a*lr;PD+=(a-diagonal[i][j])*lr;PR+=(a-probs[i]*total[j])*lr
 HC=R(w)*(R(w/q)).log()+R(1-w)*(R((1-w)/(1-q))).log();PC=R(w-q)*(R(w*(1-q)/(q*(1-w)))).log();HQ=H-HC
 assert(PD-2*HQ).lower()>0 and(PR-PC).lower()>0
 prod=R(QQ(17)/10)*PD+PR;assert delta**4-c[0]**2<0
 return dict(schema='Theory433NPTNonproductOutput-v1',status='PASS',request=z,state='rho=(w*A(c0),(1-w)*A(c1)), A(c)=[diag(1 at1,9;delta² elsewhere)+c(E19+E91)]/(2+25delta²), c0=delta/2,c1=ratio*delta/2.',nonproduct=True,exact_conditional_marginal='E_*rho=(q*diagA,(1-q)*diagA),q=2/5',NPT_minor=str((delta**4-c[0]**2)/norm**2),entropy=str(H),production=str(prod),quotient=str(prod/H),dephasing_slack_over_twice_quantum_entropy=str(PD-2*HQ),reset_slack_over_classical_production=str(PR-PC),whole_family_theorem='For arbitrary faithful independent real or complex coherences c0,c1 with the same displayed diagonal, EP_D>=2*D_quantum. This follows from the positive even power series for the equal-diagonal two-level entropy. Reset EP is the symmetric relative entropy to Rrho; data processing under block trace gives EP_R>=P_classical(w). Thus total EP>=R_min*D_classical+(17/5)*D_quantum>=R_min*D_total.',infimum='The whole independent-coherence family has the same infimum R_min from432, approached by strict-NPT states as both coherences vanish with diagonal corner masses smaller than coherence. Every faithful strict-NPT member has strictly larger quotient. This includes nonproduct corners and relative phases.',remaining='Arbitrary diagonal patterns, multiple coherence blocks, full M54 generator and unrestricted conditional-marginal optimum remain.',source=pin('../poly-assist/sources/arxiv/2609.15902v1/source/main.tex'),classical_input=pin('campaign-code/theory432/analytic/npt-public-original-output-v2.json'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
