"""Unequal Gamma powers: exact residue and proved contour-tail certificate."""
from functools import lru_cache
from pathlib import Path
import json
import sympy as s
from theory287_mellin import rational,ELL
ROOT=Path(__file__).resolve().parents[1]
H=s.Symbol('h')
@lru_cache(None)
def residue_polynomial(p,q):
    f=((q-p)*s.EulerGamma-ELL)*H+sum((p*(-1)**n+q)*s.zeta(n)*H**n/n for n in range(2,q))
    return s.expand(sum(f**j/s.factorial(j) for j in range(q))).coeff(H,q-1)*(-1)**q
def unequal_contour(value):
    fields={'p','q','shift','log_real','log_imag_pi','truncation','branch','coefficient'}
    if not isinstance(value,dict) or set(value)!=fields:raise ValueError('exact unequal-contour fields required')
    p,q=value['p'],value['q']
    if type(p) is not int or type(q) is not int or not(1<=p<=4 and 1<=q<=4):raise ValueError('integer p,q in 1..4')
    if value['branch']!='supplied-log' or value['coefficient']!='Q':raise ValueError('supplied-log branch and rational parameter packet required')
    a,u,v,T=map(rational,(value['shift'],value['log_real'],value['log_imag_pi'],value['truncation']))
    if T<1 or abs(v)>=s.Rational(p+q,2):raise ValueError('T>=1 and strict Gamma decay sector required')
    ell=u+s.I*s.pi*v;delta=s.pi*(s.Rational(p+q,2)-abs(v));D=max(p-q,0);C=(2*s.pi)**s.Rational(p+q,2)
    tails={str(c-a):str(C/s.pi*s.exp((a-c)*u-delta*T)*sum(s.binomial(D,k)*(1+T)**(D-k)*s.factorial(k)/delta**(k+1) for k in range(D+1))) for c in (s.Rational(1,2),s.Rational(3,2))}
    cap=2**p*4**q*C/s.pi*(1+T)**p*s.exp(a*u-min(u/2,3*u/2)-delta*T)
    res=s.expand(residue_polynomial(p,q))
    return {'schema':'Theory289UnequalContourCertificate-v1','status':'constructed_contour_transfer','input':value,
      'crossed_pole':str(1-a),'pole_order':q,'required_jet':q-1,'factor_occurrences':p+q,
      'residue_polynomial':str(res),'residue':str(s.exp((a-1)*ell)*res.subs(ELL,ell)),
      'vertical_tail_bounds':tails,'horizontal_cap_bound':str(cap),'positive_decay':str(delta),
      'orientation':'right upward minus left upward','value_of_either_contour':'not constructed',
      'authority':'symbolic instance of written all-positive-integer analytic theorem',
      'branch_retained':True,'automatic_promotions':0}
def build():
    base={'p':1,'q':1,'shift':'1/2','log_real':'0','log_imag_pi':'0','truncation':'2','branch':'supplied-log','coefficient':'Q'}
    packets=[];checks=[]
    for p in range(1,5):
        for q in range(1,5):
            packets.append(unequal_contour({**base,'p':p,'q':q}))
            direct=s.series(s.gamma(1+H),H,0,q).removeO()**p*s.series(s.gamma(1-H),H,0,q).removeO()**q
            # Polynomial truncation before exponentiation avoids unrelated high orders.
            direct=s.series(direct,H,0,q).removeO()*sum((-ELL*H)**j/s.factorial(j) for j in range(q))
            got=s.expand(direct).coeff(H,q-1)*(-1)**q
            assert s.simplify(got-residue_polynomial(p,q))==0
            assert s.Poly(residue_polynomial(p,q),ELL).degree()==q-1
            checks.append({'p':p,'q':q,'independent_gamma_series_agrees':True})
    packets.append(unequal_contour({**base,'p':4,'q':1,'log_imag_pi':'2'}))
    rejects=[]
    for patch in ({'p':0},{'p':True},{'q':5},{'branch':'principal'},{'log_imag_pi':'1'},{'truncation':'0'},{'shift':'sqrt(2)'},{'coefficient':'C'}):
        try:unequal_contour({**base,**patch})
        except ValueError as e:rejects.append({'patch':patch,'rejected':str(e)})
        else:raise AssertionError(patch)
    assert s.simplify(residue_polynomial(1,2)-residue_polynomial(2,2))==s.EulerGamma
    result={'schema':'Theory289Mellin-v1','checks':checks,'packets':packets,'hostiles':rejects,
      'gamma_erasure_residual':'EulerGamma for p=1,q=2 versus balanced p=q=2',
      'native_bound':{'p':[1,4],'q':[1,4]},'all_positive_integer_proof':'theory289-mellin.md','automatic_promotions':0}
    (ROOT/'theory289-mellin.json').write_text(json.dumps(result,indent=2)+'\n');print({'checks':len(checks),'packets':len(packets),'rejections':len(rejects)})
if __name__=='__main__':build()
