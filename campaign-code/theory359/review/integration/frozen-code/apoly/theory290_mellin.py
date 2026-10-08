"""Several native Gamma walls with retained pole orders and contour bounds."""
from functools import lru_cache
from pathlib import Path
import json
import sympy as s
from theory287_mellin import rational, ELL
from theory289_mellin import residue_polynomial

ROOT=Path(__file__).resolve().parents[1]
H=s.Symbol('h')

@lru_cache(None)
def wall_polynomial(p,q,n):
    L=(q-p)*s.EulerGamma-ELL+(p-q)*s.harmonic(n-1)
    f=L*H+sum(((p*(-1)**k+q)*s.zeta(k)+(p-q)*(-1)**(k+1)*s.harmonic(n-1,k))*H**k/k for k in range(2,q))
    jet=s.expand(sum(f**k/s.factorial(k) for k in range(q))).coeff(H,q-1)
    return s.expand((-1)**(n*q)*s.factorial(n-1)**(p-q)*jet)

def multiwall(value):
    fields={'p','q','walls','shift','log_real','log_imag_pi','truncation','branch','coefficient'}
    if not isinstance(value,dict) or set(value)!=fields:raise ValueError('exact multiwall fields required')
    p,q,M=(value[k] for k in ('p','q','walls'))
    if any(type(x)is not int or not 1<=x<=4 for x in (p,q,M)):
        raise ValueError('literal integer p,q,walls in 1..4')
    if value['branch']!='supplied-log' or value['coefficient']!='Q':raise ValueError('branch/coefficient mismatch')
    a,u,v,T=map(rational,(value[k] for k in ('shift','log_real','log_imag_pi','truncation')))
    if T<1 or abs(v)>=s.Rational(p+q,2):raise ValueError('strict decay and T>=1 required')
    ell=u+s.I*s.pi*v;delta=s.pi*(s.Rational(p+q,2)-abs(v))
    C=(2*s.pi)**s.Rational(p+q,2);D=max(p-q,0)
    rows=[]
    for n in range(1,M+1):
        P=wall_polynomial(p,q,n)
        rows.append({'pole':str(n-a),'order':q,'jet':q-1,'polynomial':str(P),
                     'residue':str(s.exp((a-n)*ell)*P.subs(ELL,ell))})
    tails={}
    for j in (0,M):
        c=s.Rational(1,2)+j;degree=j*D
        integral=sum(s.binomial(degree,k)*(j+1+T)**(degree-k)*s.factorial(k)/delta**(k+1) for k in range(degree+1))
        tails[str(c-a)]=str(C/s.pi*s.exp((a-c)*u-delta*T)*integral)
    cap=2**p*M*C/s.pi*(M+2+T)**(M*p+(M+1)*q)*s.exp(a*u-min(u/2,(M+s.Rational(1,2))*u)-delta*T)
    return {'schema':'Theory290MultiwallCertificate-v1','status':'constructed_contour_transfer',
            'input':value,'walls':rows,'residue_sum':str(sum(s.sympify(r['residue']) for r in rows)),
            'vertical_tail_bounds':tails,'horizontal_cap_bound':str(cap),'positive_decay':str(delta),
            'orientation':'right upward minus left upward','individual_contour_values':'not constructed',
            'authority':'instance of all-positive-integer multiwall theorem','automatic_promotions':0}

def build():
    checks=[]
    for p in range(1,5):
        for q in range(1,5):
            assert s.simplify(wall_polynomial(p,q,1)-residue_polynomial(p,q))==0
            # Independent recurrence computation about each literal pole.
            base=residue_polynomial  # only n=1 equality above uses the parent
            local=s.series(s.gamma(1+H),H,0,q).removeO()**p*s.series(s.gamma(1-H),H,0,q).removeO()**q
            local=s.series(local,H,0,q).removeO()
            exponential=sum((-ELL*H)**k/s.factorial(k) for k in range(q))
            for n in range(1,5):
                recurrence=s.prod(k+H for k in range(1,n))**(p-q)
                r=s.series(recurrence,H,0,q).removeO()
                direct=(-1)**(n*q)*s.expand(local*r*exponential).coeff(H,q-1)
                assert s.simplify(direct-wall_polynomial(p,q,n))==0
                checks.append({'p':p,'q':q,'wall':n,'recurrence_agrees':True})
    base={'p':2,'q':3,'walls':3,'shift':'1/2','log_real':'1/3','log_imag_pi':'1/4',
          'truncation':'2','branch':'supplied-log','coefficient':'Q'}
    packets=[multiwall(base),multiwall({**base,'p':3,'q':1,'walls':4})]
    rejects=[]
    for patch in ({'walls':0},{'walls':True},{'walls':5},{'log_imag_pi':'5/2'},{'branch':'principal'},{'extra':0}):
        try:multiwall({**base,**patch})
        except ValueError as e:rejects.append({'patch':patch,'error':str(e)})
        else:raise AssertionError(patch)
    out={'schema':'Theory290Mellin-v1','checks':checks,'packets':packets,'hostiles':rejects,
         'executor_bound':{'p':[1,4],'q':[1,4],'walls':[1,4]},
         'analytic_scope':'positive integer p,q,M; common shift, supplied logarithm, strict sector',
         'automatic_promotions':0}
    (ROOT/'theory290-mellin.json').write_text(json.dumps(out,indent=2)+'\n')
    print({'residue_checks':len(checks),'packets':len(packets),'rejections':len(rejects)})

if __name__=='__main__':build()
