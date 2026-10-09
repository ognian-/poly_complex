"""Exact guarded coefficient packet for one supplied Mellin family."""
from fractions import Fraction
import sympy as S

def collision(a,z,*,left='-1/2',right='1/2',order=3,branch='real'):
    if type(a) not in (int,str,Fraction) or type(z) not in (int,str,Fraction):raise ValueError('exact rational inputs, not floats or booleans')
    if type(order) is not int:raise ValueError('literal integer multiplicity required')
    try:a=Fraction(a);z=Fraction(z)
    except ZeroDivisionError as exc:raise ValueError('nonzero rational denominator required')from exc
    if not 1<a<2 or not z>0:raise ValueError('1<a<2 and z>0 required')
    if (left,right,order,branch)!=('-1/2','1/2',3,'real'):raise ValueError('fixed addressed contour/multiplicity/branch required')
    L,g,p,q=S.symbols('L gamma psi psi1')
    e=S.expand(((L+3*g+p)**2+q+S.pi**2/2)/2)
    return {'family':'Gamma(s)^3 Gamma(a-s)','a':str(a),'z':str(z),
      'left':left,'right':right,'orientation':'upward; right minus left',
      'branch':branch,'crossed_pole':0,'order':order,
      'residue_over_Gamma_a':str(e),'required_regular_jet_order':2,
      'decay':'polynomial times exp(-2*pi*abs(Im(s))); supplied family only',
      'authority':'exact symbolic coefficient; analytic justification in theory270-mellin.md',
      'automatic_promotions':0}
