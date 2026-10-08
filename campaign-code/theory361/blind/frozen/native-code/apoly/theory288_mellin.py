"""Shifted paired Gamma contour receiver; finite instances of a written theorem."""
from functools import lru_cache
from pathlib import Path
import json
import sympy as s
from theory287_mellin import rational, P, ELL
ROOT=Path(__file__).resolve().parents[1]
H=s.Symbol('h'); X=s.Symbol('X')

@lru_cache(None)
def polynomials(N,r):
    q=s.prod(j-(N+H) for j in range(1,N))**r
    sine=s.series((s.pi*H/s.sin(s.pi*H))**r,H,0,r).removeO()
    exp=sum((-ELL*H)**k/s.factorial(k) for k in range(r))
    residue=s.expand(q*sine*exp).coeff(H,r-1)*(-1)**(N*r)
    op=s.Poly(s.prod((j+X)**r for j in range(1,N)),X)
    return s.expand(residue),tuple(op.nth(j) for j in range(op.degree()+1))

def shifted_contour(value):
    fields={'N','r','shift','log_real','log_imag_pi','truncation','branch','coefficient'}
    if not isinstance(value,dict) or set(value)!=fields:raise ValueError('exact shifted contour fields required')
    N,r=value['N'],value['r']
    if type(N) is not int or type(r) is not int or not(1<=N<=3 and 1<=r<=3):raise ValueError('integer N,r in 1..3')
    if value['branch']!='supplied-log' or value['coefficient']!='Q':raise ValueError('supplied logarithm and Q parameters required')
    a,u,v,T=map(rational,(value['shift'],value['log_real'],value['log_imag_pi'],value['truncation']))
    if T<1 or abs(v)>=r:raise ValueError('T>=1 and strict |theta|<r*pi required')
    ell=u+s.I*s.pi*v; delta=s.pi*(r-abs(v));D=r*(N-1)
    res,op=polynomials(N,r);base=P[r]/(1-(-1)**r*s.exp(ELL))
    removable=u==0 and v.q==1 and int(v)%2==r%2
    if removable:
        # Divide series after canceling the common simple zero. No 0/0 evaluation.
        num=s.Poly(s.expand(P[r].subs(ELL,ell+H)),H)
        assert s.simplify(num.nth(0))==0
        quotient=sum(num.nth(j+1)*H**j for j in range(r))
        inv=s.series(H/(1-s.exp(H)),H,0,D+1).removeO()
        series=s.expand(quotient*inv)
        val=sum(op[j]*s.factorial(j)*series.coeff(H,j) for j in range(D+1))
    else:
        val=sum(op[j]*s.diff(base,ELL,j).subs(ELL,ell) for j in range(D+1))
    val=s.simplify(s.exp(a*ell)*val)
    tails={str(c-a):str((2*s.pi)**r/s.pi*s.exp((a-c)*u-delta*T)*sum(
        s.binomial(D,k)*(N+T)**(D-k)*s.factorial(k)/delta**(k+1) for k in range(D+1)))
        for c in (s.Rational(1,2),N+s.Rational(1,2))}
    cap=N*(2*s.pi)**r/(s.pi*(1-s.exp(-2*s.pi))**r)*(N+T)**D*s.exp(a*u-min(u/2,(N+s.Rational(1,2))*u)-delta*T)
    return {'schema':'Theory288ShiftedContourCertificate-v1','status':'constructed_guarded_contour','input':value,
      'actual_crossed_pole':str(N-a),'canceled_lattice_points':[str(j-a) for j in range(1,N)],
      'pole_order':r,'required_jet':r-1,'factor_occurrences':2*r,'polynomial_degree':D,
      'residue_polynomial':str(res),'residue':str(s.exp((a-N)*ell)*res.subs(ELL,ell)),
      'differential_operator_coefficients':[int(c) for c in op],
      'value':str(val),'removable_value_used':bool(removable),'vertical_tail_bounds':tails,
      'horizontal_cap_bound':str(cap),'positive_decay':str(delta),
      'orientation':'right upward minus left upward','branch_retained':True,
      'authority':'symbolic instance of written analytic contour theorem','numerical_integration':False,
      'automatic_promotions':0}

def build():
    base={'N':1,'r':1,'shift':'1/2','log_real':'0','log_imag_pi':'0','truncation':'2','branch':'supplied-log','coefficient':'Q'}
    packets=[];checks=[]
    for N in range(1,4):
        for r in range(1,4):
            p=shifted_contour({**base,'N':N,'r':r});packets.append(p)
            res,op=polynomials(N,r)
            if N==1:assert s.simplify(res-(-1)**r*P[r])==0
            if r==1:
                f=sum(op[j]*s.diff(1/(1+s.exp(ELL)),ELL,j) for j in range(len(op)))
                assert s.simplify(f-s.factorial(N-1)/(1+s.exp(ELL))**N)==0
                assert s.simplify(s.sympify(p['value'])-s.factorial(N-1)/2**N)==0
            assert s.expand(res).coeff(ELL,r-1)!=0
            checks.append({'N':N,'r':r,'residue_degree':r-1,'operator_degree':len(op)-1,'cancelled':N-1})
    packets.append(shifted_contour({**base,'N':3,'r':3,'log_imag_pi':'1'}))
    hostile=[]
    for patch in ({'N':0},{'N':True},{'r':4},{'shift':'sqrt(2)'},{'branch':'principal'}, {'log_imag_pi':'1'},{'truncation':'0'},{'coefficient':'C'}):
        try:shifted_contour({**base,**patch})
        except ValueError as e:hostile.append({'patch':patch,'rejected':str(e)})
        else:raise AssertionError(patch)
    # Deleting the recurrence factor invents a pole at z=1 when N=2.
    assert polynomials(2,1)[0]==-1
    result={'schema':'Theory288Mellin-v1','checks':checks,'packets':packets,'hostile_controls':hostile,
       'erased_recurrence_factor':'would invent N-1 canceled poles and lose polynomial tails',
       'all_positive_integer_proof':'theory288-mellin.md','native_bound':{'N':[1,3],'r':[1,3]},'automatic_promotions':0}
    (ROOT/'theory288-mellin.json').write_text(json.dumps(result,indent=2)+'\n');print({'checks':len(checks),'packets':len(packets),'rejections':len(hostile)})
if __name__=='__main__':build()
