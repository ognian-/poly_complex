"""Actual selected octic continuation with a proved Taylor tail and observer defect."""
from sage.all import *
from service_common_v1 import run,rational
R=RealBallField(224);C=ComplexBallField(224)
def hyper(a,b,c,t):return C(-t).hypergeometric([C(a),C(b)],[C(c)]).real()
def evaluate(z):
    if type(z)is not dict or set(z)!={'schema','receiver','sector','start_t','target_t','terms'}or z['schema']!='Theory427OcticContinuationRequest-v1'or z['receiver']!='actual-octic-x2-form-selected-two-sheet-period':raise ValueError('exact octic selected receiver required')
    k=z['sector'];N=z['terms'];t=rational(z['start_t'],QQ,QQ(1)/256,16);v=rational(z['target_t'],QQ,QQ(1)/256,16)
    if type(k)is not int or k not in [1,2]or type(N)is not int or not 2<=N<=40:raise ValueError('sector1or2 and terms2..40 required')
    h=v-t;rr=abs(h)/(1+t)
    if rr>QQ(1)/2:raise ValueError('one-step continuation ratio must be <=1/2')
    a=QQ(1)/8;b=QQ(k)/8;c=QQ(k+5)/8
    rising=lambda x,n:prod(x+j for j in range(n))
    J=hyper(a,b,c,t);poly=sum((R((-h)**j*rising(a,j)*rising(b,j)/rising(c,j)/factorial(j))*hyper(a+j,b+j,c+j,t)for j in range(N)),R(0))
    err=J*rising(a,N)/factorial(N)*R(rr)**N/(1-rr);enclosure=poly+R(0,err.upper());direct=hyper(a,b,c,v)
    assert (enclosure-direct).contains_zero()
    derivative=-R(a*b/c)*hyper(a+1,b+1,c+1,t)
    Eb=-R(a*b/c)*hyper(1,b+1,c+1,t)
    defect=derivative-Eb*J;assert defect.lower()>0
    return dict(schema='Theory427OcticContinuationOutput-v1',status='PASS',request=z,actual_J_at_start=str(J),Taylor_polynomial=str(poly),certified_Taylor_tail=str(err),continued_J_enclosure=str(enclosure),independent_direct_J=str(direct),projection_derivative_defect=str(defect),exact_connection=[['0','1'],[str(-QQ(k)/(64*t*(1+t))),str(-(QQ(k+5)/8+QQ(k+9)*t/8)/(t*(1+t)))]],tail_proof='Euler probability representation gives |J^(n)(t)|/n! <= J(t)*(1/8)_n/n!/(1+t)^n. Since successive rising-factorial coefficients decrease, the N-tail is bounded by J(t)*(1/8)_N/N!*r^N/(1-r), r=|target-start|/(1+start).',derivative_observer='Under the beta(b,5/8) reference, omega_t=(1+tu)^(-1/8), b_t=-u/[8(1+tu)]. E(b_t omega_t)-E(b_t)E(omega_t)>0: both functions are strictly decreasing. Thus the projected multiplication derivative is not the derivative of the actual projected period.',cohomology_guard='The retained exact Euler telescoper gives the displayed two-class differential relation on the Euler cover. This selected period relation and certified continuation do not construct an original24/Pham or full octic marked Gauss-Manin isomorphism.',Gamma_Haar_guard='The strict fixed-averaging derivative defect blocks that specific projected multiplier as a connection. No selfadjoint Gamma-Haar generator or original geometric state map follows from the hypergeometric equation.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
