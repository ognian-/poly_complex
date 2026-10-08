"""Relative-shift Gamma walls: exact residues and uniform analytic bounds."""
from pathlib import Path
import json
import sympy as s
from theory287_mellin import rational, ELL
ROOT=Path(__file__).resolve().parents[1]
h=s.Symbol('h')

def residue_polynomial(p,q,b,n):
    a=p*s.polygamma(0,b+n)+q*s.EulerGamma-q*s.harmonic(n)-ELL
    f=a*h+sum((p*s.polygamma(j-1,b+n)/s.factorial(j)
        +q*s.zeta(j)/j+q*(-1)**j*s.harmonic(n,j)/j)*h**j for j in range(2,q))
    jet=s.expand(sum(f**k/s.factorial(k) for k in range(q))).coeff(h,q-1)
    return s.simplify((-1)**((n+1)*q)*s.gamma(b+n)**p/s.factorial(n)**q*jet)

def anchor(a0,a1):
    N=max(0,int(s.ceiling(a1-s.Rational(1,2))))
    Y=N+s.Rational(1,2)
    # Sum rather than max avoids any numerical comparison of Gamma constants.
    K=(s.gamma(a0)+s.gamma(a1))/s.gamma(Y)
    return N,K

def relative_shift(value):
    fields={'p','q','walls','relative_shift','log_real','log_imag_pi','truncation','branch','coefficient'}
    if not isinstance(value,dict) or set(value)!=fields:raise ValueError('exact relative-shift fields required')
    p,q,M=(value[k] for k in ('p','q','walls'))
    if any(type(x)is not int or not 1<=x<=3 for x in (p,q,M)):raise ValueError('literal p,q,walls in1..3')
    if value['branch']!='supplied-log' or value['coefficient']!='Q':raise ValueError('branch/coefficient mismatch')
    b,u,v,T=map(rational,(value[k] for k in ('relative_shift','log_real','log_imag_pi','truncation')))
    if not s.Rational(1,2)<=b<=2:raise ValueError('relative shift in[1/2,2]')
    if T<1 or abs(v)>=s.Rational(p+q,2):raise ValueError('strict decay sector and truncation>=1 required')
    c=b/2;d=b+M-s.Rational(1,2);ell=u+s.I*s.pi*v
    delta=s.pi*(s.Rational(p+q,2)-abs(v))
    N1,K1=anchor(c,d);N2,K2=anchor(s.Rational(1,2),M+b/2)
    C=(2*s.pi)**s.Rational(p+q,2)*K1**p*K2**q
    A=max(N1+1,N2+1);D=p*N1+q*N2
    tailpoly=sum(s.binomial(D,k)*(A+T)**(D-k)*s.factorial(k)/delta**(k+1) for k in range(D+1))
    rows=[{'pole':str(b+n),'order':q,'jet':q-1,
        'residue':str(s.exp(-(b+n)*ell)*residue_polynomial(p,q,b,n).subs(ELL,ell))} for n in range(M)]
    return {'schema':'Theory291RelativeShiftCertificate-v1','input':value,'status':'constructed_contour_transfer',
        'integrand':'Gamma(s)^p Gamma(b-s)^q exp(-s*ell)','left':str(c),'right':str(d),'walls':rows,
        'residue_sum':str(sum(s.sympify(x['residue']) for x in rows)),
        'vertical_tail_bounds':{str(x):str(C/s.pi*s.exp(-x*u-delta*T)*tailpoly) for x in (c,d)},
        'horizontal_cap_bound':str((d-c)*C/s.pi*(A+T)**D*s.exp(-min(c*u,d*u)-delta*T)),
        'uniform_constants':{'C':str(C),'A':A,'D':D,'delta':str(delta)},
        'orientation':'right upward minus left upward','individual_contour_values':'not constructed',
        'authority':'instance of relative-shift contour-transfer theorem; analytic hypotheses retained',
        'automatic_promotions':0}

def build():
    from theory290_mellin import wall_polynomial
    checks=[]
    for b in (s.Rational(1,2),s.Integer(1),s.Rational(3,2)):
      for p in (1,2):
       for q in (1,2,3):
        for n in (0,1):
            # Independent Taylor product, not logarithmic jet recurrence.
            local=s.series(s.gamma(b+n+h),h,0,q).removeO()**p
            local*=s.series(s.gamma(1-h),h,0,q).removeO()**q
            local*=s.series(s.prod(1+h/k for k in range(1,n+1))**(-q),h,0,q).removeO()
            local*=sum((-ELL*h)**k/s.factorial(k) for k in range(q))
            direct=(-1)**((n+1)*q)/s.factorial(n)**q*s.expand(local).coeff(h,q-1)
            assert s.simplify(direct-residue_polynomial(p,q,b,n))==0
            if b==1:assert s.simplify(residue_polynomial(p,q,b,n)-wall_polynomial(p,q,n+1))==0
            checks.append({'b':str(b),'p':p,'q':q,'n':n,'direct_Taylor_agrees':True})
    base={'p':2,'q':3,'walls':2,'relative_shift':'1/2','log_real':'1/3','log_imag_pi':'1/4',
          'truncation':'2','branch':'supplied-log','coefficient':'Q'}
    packets=[relative_shift(base),relative_shift({**base,'relative_shift':'3/2','q':1})]
    rejected=[]
    for patch in ({'relative_shift':'0'},{'relative_shift':'3'},{'q':True},{'log_imag_pi':'5/2'},
                  {'branch':'principal'},{'extra':0}):
        try:relative_shift({**base,**patch})
        except ValueError as e:rejected.append({'patch':patch,'error':str(e)})
        else:raise AssertionError(patch)
    data={'schema':'Theory291Mellin-v1','checks':checks,'packets':packets,'hostiles':rejected,
        'analytic_theorem_scope':'all b>0, positive integer p,q,M, strict sector',
        'executor_scope':'rational b in[1/2,2], literal p,q,M in1..3',
        'not_implemented':'unequal slopes and arbitrary Fox-H families','automatic_promotions':0}
    (ROOT/'theory291-mellin.json').write_text(json.dumps(data,indent=2)+'\n')
    print({'Taylor_checks':len(checks),'packets':len(packets),'hostiles':len(rejected)})
if __name__=='__main__':build()
