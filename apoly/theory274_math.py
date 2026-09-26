"""Exact finite shadows; not replacements for the native geometric/analytic proofs."""
from fractions import Fraction
import sympy as s

def spectral_moment(rates,n):
    if type(n) is not int or n<0 or not rates:
        raise ValueError('nonempty rates and nonnegative integral moment required')
    out=Fraction(1)
    for a in rates:
        if type(a) not in (int,Fraction) or a<=0:
            raise ValueError('positive exact rates required')
        a=Fraction(a);out*=a/(a+n)
    return out

def logdet(rates):
    spectral_moment(rates,0)
    return -sum((1/Fraction(a) for a in rates),Fraction(0))

def exact_checks():
    x=s.symbols('x0:6');a,t,R=s.symbols('alpha t R')
    A=x[0]**4+t*x[1]**4/2; B=x[3]**4-t*x[4]**4/2
    g=dict(zip(x,(a*x[3],x[4],x[5],x[0],a*x[1],x[2])))
    def reduce(p):return s.rem(s.expand(p),a**4+1,a)
    subs=lambda p:p.subs(g,simultaneous=True)
    F=A*A+B*B-x[2]**8-x[5]**8+R**8*(x[1]**8+x[4]**8)
    assert reduce(subs(A)+B)==0 and reduce(subs(B)-A)==0
    assert reduce(subs(F)-F)==0
    assert reduce(subs(A+s.I*B)-s.I*(A+s.I*B))==0
    assert reduce(subs(A-s.I*B)+s.I*(A-s.I*B))==0
    u,v,z=s.symbols('u v z',positive=True)
    assert s.simplify((u*v/(v-u))*(1/(u-z)-1/(v-z))-u*v/((u-z)*(v-z)))==0
    assert s.simplify(s.limit(u*v/((u-z)*(v-z)),v,u)-u**2/(u-z)**2)==0
    lam=s.symbols('lambda',positive=True)
    moment_checks=0
    for rate in (s.Rational(1,2),s.Rational(1),s.Rational(2)):
        for r in range(1,5):
            for n in range(7):
                integral=rate**r/(rate+n)**r
                assert s.Rational(spectral_moment([Fraction(int(rate.p),int(rate.q))]*r,n))==integral
                moment_checks+=1
    hostiles=[]
    for N in range(5):
        L=s.legendre(N+1,2*lam-1)
        values=[s.integrate(lam**k*L,(lam,0,1)) for k in range(N+2)]
        assert values[:-1]==[0]*(N+1) and values[-1]!=0
        hostiles.append({'matched_moments_through':N,'first_difference':str(values[-1])})
    return {'hodge_coordinate_identities':5,'rational_collision_identities':2,
      'exact_moment_checks':moment_checks,'finite_moment_hostiles':hostiles,
      'logdet_examples':[str(logdet([1])),str(logdet([2])),str(logdet([1,1]))],
      'authority':'finite algebra only; native arguments are separate',
      'automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data,ROOT,file_sha
    result=exact_checks()
    result['pins']={p:file_sha(ROOT/p) for p in ('theory274-hodge.md','theory274-mellin.md','apoly/theory274_math.py')}
    install('theory274-math-checks.json',json_data(result));print(result)
