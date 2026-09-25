"""Exact necessary weighted equations and sector powers, not Chow evaluation."""
from fractions import Fraction
import sympy as S
from theory257_adjudication import ROOT,file_sha,install,json_data

def build():
    e,z,w,r,u=S.symbols('e z w r u')
    F=z**2*w**2-u*r**2
    total=S.expand(F.subs({z:e*z,w:e*w,r:e*r},simultaneous=True))
    strict=S.cancel(total/e**2)
    assert S.expand(strict-(e**2*z**2*w**2-u*r**2))==0
    assert strict.subs(e,0)==-u*r**2
    # Deck changes sign of the quadratic graph term, but not its fourth power.
    assert S.expand(F.subs(r,S.I*r)-(z**2*w**2+u*r**2))==0
    assert (S.I*r)**4==r**4 and (S.I*r)**8==r**8
    a=S.symbols('a',real=True)
    powers={str(c):S.expand(2*c+a-2) for c in(S.Rational(-1,2),S.Rational(1,2))}
    assert powers['-1/2']==a-3 and powers['1/2']==a-1
    install('theory271-geometry-v2.json',json_data({'schema':'Theory271GeometryKernel-v2',
      'weighted_equation':str(strict),'exceptional_restriction':str(strict.subs(e,0)),
      'unit_guard':'u=c^2*x0*x3*eta nonzero; endpoints excluded',
      'charts':['z','w','R','U quotient cover','V quotient cover'],
      'centers':{'original_endpoints':8,'quotient_sections_on_line_interiors':32},
      'counts_are_not_surface_or_homology_dimensions':True,
      'sector':{'open':'abs(Im(L))<2*pi','left_border_power':'Re(a)-3',
        'right_border_power':'Re(a)-1','parameter_strip':'1<Re(a)<2'},
      'proofs':{p:file_sha(ROOT/p)for p in('theory271-hodge.md','theory271-mellin.md')},
      'authority':'exact algebraic necessary equations; geometry and analytic convergence proved separately',
      'automatic_promotions':0}))

if __name__=='__main__':build()
