"""Guarded Arb evaluation of the original k1,r2 complex Mellin continuation.

Run with the repository Sage wrapper and one JSON request.  No atlas writes.
The positive-time clock and every logarithm use the original positive branch.
"""
from sage.all import QQ, RealBallField, ComplexBallField, PowerSeriesRing, factorial, NaN
from pathlib import Path
import json, sys, re

R=RealBallField(220); C=ComplexBallField(220); ii=C.gen(0); c=R(3).sqrt()/2
def rational(x):
    if not isinstance(x,str) or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',x):
        raise ValueError('canonical rational strings required')
    q=QQ(x)
    if str(q)!=x or abs(q.numerator())>10**12 or q.denominator()>10**12:
        raise ValueError('noncanonical or oversized rational')
    return q

def coefficients(u,N):
    P=PowerSeriesRing(C,'y',default_prec=2*N+1); y=P.gen(); z=C(c)*y
    fp=sum((-ii*z)**k/(k*factorial(k)) for k in range(1,2*N+1))
    fm=sum((ii*z)**k/(k*factorial(k)) for k in range(1,2*N+1))
    A=C(R.euler_constant()+c.log())*(1-z.cos())+C.pi()/2*z.sin()-( (ii*z).exp()*fp+(-ii*z).exp()*fm)/2
    H=(1-z.cos())/2; E=(-u*A).exp(); out=[]
    for j in range(N+1):
        pol=E*(-u*H)**j/factorial(j)
        for k in range(2*N+1):
            if not pol[k].is_zero(): out.append((k,j,pol[k]))
    return out

def log_moment(p,j,A):
    """Integral_0^A s^(p-1)|log(s)|^j ds, for real p>0 and A<1."""
    h=-A.log()
    return A**p*sum(R(factorial(j)/factorial(j-l))*h**(j-l)/p**(l+1) for l in range(j+1))

def evaluate(req):
    keys={'schema','receiver','u','w_real','w_imag','order','absolute_error','interpretation'}
    if set(req)!=keys or req['schema']!='Theory409ComplexMellinRequest-v1':raise ValueError('exact request schema required')
    if req['receiver']!='original-k1-r2-clock':raise ValueError('original clock receiver required')
    u,a,b,eps=map(rational,[req['u'],req['w_real'],req['w_imag'],req['absolute_error']]); N=req['order']
    if type(N)!=int or not 1<=N<=8 or not 0<u<=12 or not QQ(1)/10**10<=eps<=QQ(1)/100:
        raise ValueError('bounded service requires 0<u<=12, 1<=order<=8, 1e-10<=error<=.01')
    if not -u/2<a<N+QQ(1)/2:raise ValueError('two-tail convergence guard fails')
    if abs(b)>5 or (b==0 and any(a==QQ(k)/2 for k in range(2*N+1))):raise ValueError('unresolved pole/cancellation or imaginary budget guard')
    moment=(-u/2<a<QQ(1)/2)
    if req['interpretation'] not in ('moment','continuation') or (req['interpretation']=='moment' and not moment):
        raise ValueError('continuation outside literal moment strip is not a moment')
    w=C(a,b); gam=(-w).gamma(); gn=abs(gam)
    rad=R(QQ(1)/2); cr=c*rad
    MA=abs(R.euler_constant()+c.log())*(cr.cosh()-1)+R.pi()/2*cr.sinh()+cr.exp()*(cr.exp()-1)
    MH=(cr.cosh()-1)/2; ME=(R(u)*MA).exp()
    def low_bound(A):
        first=ME*rad**(-2*N-1)/(1-A.sqrt()/rad)*sum((R(u)*MH)**j/factorial(j)*log_moment(R(N)+R(QQ(1)/2)-a,j,A) for j in range(N+1))
        second=ME*(R(3*u)/(16*R(1).exp())).exp()*(R(3*u)/16)**(N+1)/factorial(N+1)*log_moment(R(N+1-a),N+1,A)
        return first+second
    A=R(QQ(1)/16)
    for _ in range(30):
        low=low_bound(A)
        if (low/gn).upper()<eps/8:break
        A/=10
    else:raise ValueError('lower tail budget exhausted')
    # Jensen pointwise bound: Psi(s)>=1/2 log(3s/4)+EulerGamma.
    const=(R(QQ(4)/3)**(u/2))*(-R(u)*R.euler_constant()).exp(); S=R(16)
    for _ in range(40):
        high=const*S**(-a-u/2)/(a+u/2)
        if (high/gn).upper()<eps/8:break
        S*=2
    else:raise ValueError('upper tail budget exhausted')
    logA=C(A.log());logS=C(S.log()); calls=0
    def integrand(t,analytic):
        nonlocal calls
        calls+=1
        # On |Im t|<pi, exp(t) avoids the cut; the stronger bound also
        # keeps sqrt(s) and Ci on their positive-real continuations.
        if analytic and not abs(t.imag())<R.pi()/2:return C(NaN)
        z=C(c)*(t/2).exp()
        psi=z.log(analytic=analytic)+R.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-C.pi()/2)
        return (-w*t-u*psi).exp()
    integ=C.integral(integrand,logA,logS,abs_tol=R(eps)*gn/16,rel_tol=QQ(1)/10**35,eval_limit=300000,depth_limit=50,use_heap=True)
    correction=C(0)
    for k,j,ck in coefficients(u,N):
        d=C(QQ(k)/2)-w
        term=C(A)**d*sum(C((-1)**l*factorial(j)/factorial(j-l))*C(A.log())**(j-l)/d**(l+1) for l in range(j+1))
        correction+=ck*term
    center=(integ+correction)/gam
    error=(low+high)/gn
    enclosure=center+C(R(0,error.upper()),R(0,error.upper()))
    # Arb radius already includes all central integration/cancellation error.
    if not (enclosure.real().is_finite() and enclosure.imag().is_finite()):raise ValueError('quadrature did not yield finite enclosure')
    width=max(enclosure.real().rad(),enclosure.imag().rad())
    if width>eps:raise ValueError('quadrature error budget not achieved')
    return {'schema':'Theory409ComplexMellinOutput-v1','status':'PASS','request':req,'value_ball':str(enclosure),'central_ball':str(center),'absolute_component_radius_upper':str(width),'lower_cutoff':str(A),'upper_cutoff':str(S),'lower_tail_error':str(low/gn),'upper_tail_error':str(high/gn),'quadrature_calls':calls,'literal_moment':moment,'interpretation':req['interpretation'],'native_composable':False,'automatic_promotions':0,'guards':['Original k1,r2 clock only; selected incomplete-Gamma law is a distinct receiver.','Arb enclosures and written analytic proof; no kernel verification.','The historical finite Gamma-ratio/Fox-H exclusion is completed input.','Continuation outside -u/2<Re(w)<1/2 is not a finite moment.','No density, score, TV, sampler, or native DAG follows.']}

if __name__=='__main__':
    try:
        if len(sys.argv)!=2:raise ValueError('one JSON request path required')
        p=Path(sys.argv[1])
        if p.stat().st_size>4096:raise ValueError('request too large')
        def pairs(ps):
            d={}
            for k,v in ps:
                if k in d:raise ValueError('duplicate JSON field')
                d[k]=v
            return d
        print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=pairs)),indent=2))
    except (ValueError,TypeError,KeyError) as e:
        print(json.dumps({'status':'REJECT','reason':str(e),'automatic_promotions':0}));sys.exit(2)
