"""Actual NPT product family: certified classical stationary bracket and strict boundary excess."""
from sage.all import *
from service_common_v1 import run,rational,pin
R=RealBallField(224)
def classical(w):
 q=R(QQ(2)/5);L=(w*(1-q)/(q*(1-w))).log();D=w*(w/q).log()+(1-w)*((1-w)/(1-q)).log();P=(w-q)*L;DD=1/(w*(1-w));PP=L+(w-q)*DD;P2=2*DD-(w-q)*(1-2*w)*DD**2;num=PP*D-P*L
 return D,P,num/D**2,(P2*D-P*DD)/D**2-2*num*L/D**3

def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','delta','corner_weight'}or z['schema']!='Theory431NPTStationaryRequest-v1'or z['receiver']!='actual-M27-plus-M27-q2over5-dephase17over10-reset1-product-boundary':raise ValueError('exact original product NPT receiver required')
 d=rational(z['delta'],QQ,QQ(1)/10**8,QQ(1)/100);w=rational(z['corner_weight'],QQ,QQ(49)/100,QQ(51)/100)
 lo=QQ(4998624708)/10**10;hi=QQ(4998624709)/10**10;DC,PC,der,dd=classical(R(w));dl=classical(R(lo))[2];dh=classical(R(hi))[2];second=classical(R((lo+hi)/2,(hi-lo)/2))[3];assert dl.upper()<0 and dh.lower()>0 and second.lower()>0
 norm=R(2+25*d*d);u=R(d/2);HQ=((1+u)*(1+u).log()+(1-u)*(1-u).log())/norm;PQ=u*((1+u)/(1-u)).log()/norm
 H=DC+HQ;P=PC+R(QQ(17)/10)*PQ;Q=P/H;excess=Q-PC/DC;assert excess.lower()>0 and(PQ-2*HQ).lower()>0
 stateNPT=(d**4-d*d/4)/(2+25*d*d)**2;assert stateNPT<0
 return dict(schema='Theory431NPTStationaryOutput-v1',status='PASS',request=z,stationary_weight_bracket=list(map(str,[lo,hi])),stationary_derivative_endpoint_bounds=[str(dl),str(dh)],stationary_second_derivative_positive=str(second),stationary_classical_quotient_enclosure=str(classical(R((lo+hi)/2,(hi-lo)/2))[1]/classical(R((lo+hi)/2,(hi-lo)/2))[0]),classical_quotient_at_requested_weight=str(PC/DC),actual_NPT_quotient=str(Q),source_alpha_upper=str(Q/2),strict_NPT_determinant=str(stateNPT),strict_boundary_excess=str(excess),quantum_production_minus_twice_entropy=str(PQ-2*HQ),restricted_family_proof='For u=delta/2, h(u)=(1+u)log(1+u)+(1-u)log(1-u); u*hprime(u)>=2h(u), strictly foru>0, by its positive even series. Thus quantum EP/D>=17/5 and the full quotient is a positive entropy-weighted average ofQ_q(w) and>=17/5. For displayedw,Q_q(w)<2, so everydelta>0 hasstrictpositive boundaryexcess; delta->0 realizes itsinfimum atfixedw.',stationary_scope='Interval signs and positiveQsecond certify exactlyone local classical stationary point in the displayed bracket. No global classical or unrestricted quantum optimum is asserted.',remaining='Prove globalclassicaloptimality, classifyotheractualNPTcomponents and sharpencompleteglobal lowerbound; originalM54/spatial/Floer/clock mapsremain.',source=pin('../poly-assist/sources/arxiv/2609.15902v1/source/main.tex'),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
