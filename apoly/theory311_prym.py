"""Exact boundary quartic, averaging pivots and good-reduction separators."""
import sympy as s
from theory257_adjudication import ROOT,install,json_data,file_sha
def quartic(t):return t**4+5*t**3+10*t*t+10*t+5
def point_count(p):
    if type(p) is not int or not s.isprime(p) or p in (2,3,5):raise ValueError('good odd prime, excluding3,5, required')
    # Monic quartic has two rational smooth infinity points.
    return 2+sum(1+int(s.legendre_symbol(quartic(x),p)) for x in range(p))
def invariants():
    t,z,a=s.symbols('t z a');f=quartic(t)
    I=12*5-3*5*10+10**2
    J=72*10*5+9*5*10*10-27*10**2-27*5**2*5-2*10**3
    disc=s.discriminant(f,t);j=s.Rational(6912*I**3,4*I**3-J**2)
    assert (I,J,disc,j)==(10,25,125,2048)
    norm_polynomial=z**8+5*a*z**6+10*a*a*z**4+10*a**3*z*z+5*a**4
    assert s.expand(z*z*norm_polynomial-((z*z+a)**5-a**5))==0
    assert s.expand(norm_polynomial.subs(z*z,a*t)-a**4*f)==0
    assert s.gcd(f,s.diff(f,t))==1
    A=s.ones(2)/2;assert A*A==A and A.rank()==1
    rows=[]
    for p in (7,11):
        n=point_count(p);tr=p+1-n;delta=tr*tr-4*p
        assert tr%p!=0 and disc%p!=0
        rows.append({'prime':p,'points':n,'trace':tr,'frobenius_discriminant':delta,'ordinary':True})
    assert [r['frobenius_discriminant'] for r in rows]==[-24,-28]
    return {'quartic_coefficients_descending':[1,5,10,10,5],'binary_quartic_I':I,'binary_quartic_J':J,
      'polynomial_discriminant':int(disc),'j':int(j),'even_component_pivot':'1/2',
      'normalization_multiplier':2,'good_reductions':rows,
      'ordinary_endomorphism_fields':['Q(sqrt(-6))','Q(sqrt(-7))']}
def build():
    data=invariants()
    install('theory311-prym.json',json_data({'schema':'Theory311PrymBoundary-v1',**data,
      'producer':{'path':'apoly/theory311_prym.py','sha256':file_sha(ROOT/'apoly/theory311_prym.py')},
      'sources':[{'path':p,'sha256':file_sha(ROOT/p)} for p in ['theory306-prym.md','theory309-prym.md','theory310-prym.md']],
      'authority':'exact curve arithmetic; correspondence and specialization proofs in accompanying text',
      'odd_source':'h1(E2048)','odd_target':'h1(E2048)(-1), point-supported at ζ',
      'remaining':['explicit expanded Fourier output cycle equations','comparison to variable octic factors','integral descent'],
      'automatic_promotions':0}))
    print('PASS Prym quartic,pivots and two ordinary reductions')
if __name__=='__main__':build()
