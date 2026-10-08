"""Positive unequal slopes: exact pole jets and analytic contour bounds."""
import sympy as s
from theory287_mellin import rational,ELL
from theory291_mellin import anchor,residue_polynomial
from theory257_adjudication import ROOT,install,json_data
h=s.Symbol('h')

def pole_jet(p,q,a,beta,b,n):
    u=(b+n)/beta
    f=(p*a*s.polygamma(0,a*u)+q*beta*(s.EulerGamma-s.harmonic(n))-ELL)*h
    f+=sum((p*a**j*s.polygamma(j-1,a*u)/s.factorial(j)
       +q*beta**j*(s.zeta(j)+(-1)**j*s.harmonic(n,j))/j)*h**j for j in range(2,q))
    jet=s.expand(sum(f**k/s.factorial(k) for k in range(q))).coeff(h,q-1)
    return s.simplify((-1)**((n+1)*q)*s.gamma(a*u)**p/(s.factorial(n)*beta)**q*jet)

def unequal_slope(value):
    fields={'p','q','walls','left_slope','right_slope','relative_shift','log_real','log_imag_pi','truncation','branch','coefficient'}
    if type(value)is not dict or set(value)!=fields:raise ValueError('exact unequal-slope fields required')
    p,q,M=(value[k] for k in ('p','q','walls'))
    if any(type(x)is not int or not 1<=x<=3 for x in (p,q,M)):raise ValueError('literal p,q,walls in1..3')
    if value['branch']!='supplied-log' or value['coefficient']!='Q':raise ValueError('branch/coefficient mismatch')
    a,beta,b,u,v,T=map(rational,(value[k] for k in ('left_slope','right_slope','relative_shift','log_real','log_imag_pi','truncation')))
    if any(not s.Rational(1,2)<=x<=2 for x in (a,beta,b)):raise ValueError('slopes/shift in[1/2,2]')
    if T<max(1,1/beta) or abs(v)>=(p*a+q*beta)/2:raise ValueError('strict scaled sector and T>=max(1,1/right_slope) required')
    c=b/(2*beta);d=(b+M-s.Rational(1,2))/beta;ell=u+s.I*s.pi*v
    delta=s.pi*((p*a+q*beta)/2-abs(v))
    N1,K1=anchor(a*c,a*d);N2,K2=anchor(s.Rational(1,2),M+b/2)
    C=(2*s.pi)**s.Rational(p+q,2)*K1**p*K2**q*max(1,a)**(p*N1)*max(1,beta)**(q*N2)
    A=max(N1+1,N2+1);D=p*N1+q*N2
    poly=sum(s.binomial(D,k)*(A+T)**(D-k)*s.factorial(k)/delta**(k+1) for k in range(D+1))
    rows=[{'pole':str((b+n)/beta),'order':q,'jet':q-1,
           'residue':str(s.exp(-(b+n)*ell/beta)*pole_jet(p,q,a,beta,b,n).subs(ELL,ell))} for n in range(M)]
    return {'schema':'Theory292UnequalSlopeCertificate-v1','input':value,'status':'constructed_contour_transfer',
      'integrand':'Gamma(a*s)^p Gamma(b-beta*s)^q exp(-s*ell)','left':str(c),'right':str(d),'walls':rows,
      'residue_sum':str(sum(s.sympify(x['residue']) for x in rows)),
      'vertical_tail_bounds':{str(x):str(C/s.pi*s.exp(-x*u-delta*T)*poly) for x in (c,d)},
      'horizontal_cap_bound':str((d-c)*C/s.pi*(A+T)**D*s.exp(-min(c*u,d*u)-delta*T)),
      'uniform_constants':{'C':str(C),'A':A,'D':D,'delta':str(delta)},
      'orientation':'right upward minus left upward','individual_contour_values':'not constructed',
      'automatic_promotions':0}

def example():
    return {'p':1,'q':2,'walls':2,'left_slope':'2','right_slope':'1/2','relative_shift':'1/2',
       'log_real':'1/3','log_imag_pi':'1/4','truncation':'2','branch':'supplied-log','coefficient':'Q'}

def build():
    checks=[]
    for a,beta,b in [(s.Integer(2),s.Integer(1),s.Rational(1,2)),(s.Rational(1,2),s.Integer(2),s.Integer(1)),(s.Integer(1),s.Integer(1),s.Rational(3,2))]:
      for q in (1,2,3):
       for n in (0,1):
        u=(b+n)/beta
        local=s.series(s.gamma(a*u+a*h),h,0,q).removeO()
        local*=s.series(s.gamma(1-beta*h),h,0,q).removeO()**q
        local*=s.series(s.prod(1+beta*h/k for k in range(1,n+1))**(-q),h,0,q).removeO()
        local*=sum((-ELL*h)**k/s.factorial(k) for k in range(q))
        direct=(-1)**((n+1)*q)/(s.factorial(n)*beta)**q*s.expand(local).coeff(h,q-1)
        assert s.simplify(direct-pole_jet(1,q,a,beta,b,n))==0
        if a==beta==1:assert s.simplify(pole_jet(1,q,a,beta,b,n)-residue_polynomial(1,q,b,n))==0
        checks.append({'a':str(a),'beta':str(beta),'b':str(b),'q':q,'n':n,'direct_Taylor':True})
    hostile=[];base=example()
    for patch in ({'left_slope':'0'},{'right_slope':'-1'},{'truncation':'1'},{'log_imag_pi':'3/2'},{'branch':'principal'},{'q':True}):
        try:unequal_slope({**base,**patch})
        except ValueError as e:hostile.append({'patch':patch,'rejection':str(e)})
        else:raise AssertionError(patch)
    data={'schema':'Theory292Mellin-v1','checks':checks,'packet':unequal_slope(base),'hostiles':hostile,
      'theorem_scope':'all a,beta,b>0, p,q,M positive integers, strict scaled sector; T>=max(1,1/beta)',
      'executor_scope':'rational slopes/shift in[1/2,2]; p,q,M1..3','automatic_promotions':0}
    install('theory292-mellin.json',json_data(data));print({'checks':len(checks),'hostiles':len(hostile)})
if __name__=='__main__':build()
