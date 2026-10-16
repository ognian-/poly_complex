"""Actual half-Gamma selected law: positive transform integral and explicit tail."""
from sage.all import *
from service_common_v1 import run,rational
R=RealBallField(224);C=ComplexBallField(224)
def laplace(s,alpha,analytic=False):
    if not s: return C(1)
    q=C(QQ(3)/4)*s
    if q.real().lower()<=0 or abs(q.imag()).upper()>q.real().lower()/4:return C(NaN)
    c=q.sqrt(analytic=analytic);z=C(0,1)*c
    I=2*(c.log(analytic=analytic)+R.euler_constant()-c.cos()*c.Ci()-c.sin()*(c.Si()-C.pi()/2))
    return (-alpha*I).exp()
def selected(s,alpha,U):
    f=lambda u,analytic:laplace(C(s)+1+u*u,alpha,analytic)/(1+u*u)
    cuts=[QQ(j) for j in range(U+1)]
    val=sum((C.integral(f,l,r,abs_tol=QQ(1)/10**35,rel_tol=QQ(1)/10**32,eval_limit=100000,depth_limit=40,use_heap=True)for l,r in zip(cuts,cuts[1:])),C(0))
    if not val.real().is_finite() or not val.imag().is_finite():raise ValueError('certified quadrature budget exhausted')
    tail=2*laplace(C(s+1+U*U),alpha).real()/(R.pi()*U)
    # True omitted positive tail lies in [0,tail], not in a symmetric guessed remainder.
    out=laplace(C(s),alpha).real()-2*val.real()/R.pi()-R(tail.upper()/2,tail.upper()/2)
    return out,tail,val
def evaluate(z):
    if type(z)is not dict or set(z)!={'schema','receiver','alpha','selection_shape','s','cutoff'}or z['schema']!='Theory427SelectedNormalizerRequest-v1'or z['receiver']!='original-k1-r2-b3over4-Gamma-Thorin-selected':raise ValueError('exact schema and actual selected-law receiver required')
    alpha=rational(z['alpha'],QQ,QQ(1)/8,4);a=rational(z['selection_shape'],QQ,QQ(1)/2,QQ(1)/2);s=rational(z['s'],QQ,QQ(1)/64,16);U=z['cutoff']
    if type(U)is not int or not 4<=U<=256:raise ValueError('integer cutoff4..256 required')
    n0,t0,v0=selected(QQ(0),alpha,U);ns,ts,vs=selected(s,alpha,U)
    if n0.lower()<=0 or ns.lower()<=0:raise ValueError('cutoff insufficient for positive denominator/numerator certificate')
    ratio=ns/n0
    if ratio.upper()>=1:raise ValueError('cutoff insufficient for normalized transform certificate')
    # Independent elementary lower bound: P(1/2,X)>=P(1,X)=1-exp(-X).
    l0=1-laplace(C(1),alpha).real();ls=laplace(C(s),alpha).real()-laplace(C(s+1),alpha).real()
    assert n0.upper()>l0.lower()>0 and ns.upper()>ls.lower()>0
    return dict(schema='Theory427SelectedNormalizerOutput-v1',status='PASS',request=z,actual_normalizer=str(n0),actual_normalizer_interval=[str(QQ(n0.lower())),str(QQ(n0.upper()))],selected_unnormalized_transform=str(ns),selected_unnormalized_interval=[str(QQ(ns.lower())),str(QQ(ns.upper()))],selected_normalized_transform=str(ratio),selected_normalized_interval=[str(QQ(ratio.lower())),str(QQ(ratio.upper()))],normalizer_tail_upper=str(t0),transform_tail_upper=str(ts),independent_normalizer_lower_bound=str(l0),independent_transform_lower_bound=str(ls),identity='N_half(s)=L(s)-(2/pi)*integral_0^infinity L(s+1+u^2)/(1+u^2)du. L is the literal original k1,r2,b3/4 transform, not the auxiliary incomplete-Beta kernel.',tail_proof='Complete monotonicity gives tail<=2 L(s+1+U^2)/(pi U). L(v)<=exp(-2 alpha EulerGamma)*(3v/4)^(-alpha), hence error=O(U^(-2alpha-1)).',source='DLMF7.7.1 and8.4.6, positive Tonelli, receiver-local integration by parts of the original Thorin exponent',authority='Separately callable certified checked instance; exact positive integral and all-cutoff error proof retained in derivations',inherited_input='Earlier general bounded Laplace/Fejer normalizers remain valid. This is a different direct positive source adapter for noninteger shape1/2, with a sharper explicit real tail.',remaining='Other noninteger shapes in this direct adapter, arbitrary requested precision beyond service cap, complex continuation/Fox-H, score/Fisher/RKHS and physical clock maps remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
