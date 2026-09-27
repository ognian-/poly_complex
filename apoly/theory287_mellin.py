"""Bounded paired-Gamma analytic receiver with exact symbolic certificates."""
from fractions import Fraction
from pathlib import Path
import json
import re
import sympy as s
ROOT=Path(__file__).resolve().parents[1]
ELL=s.Symbol('ell')
P={1:s.Integer(1),2:-ELL,3:(ELL**2+s.pi**2)/2,4:-ELL**3/6-2*s.pi**2*ELL/3}

def rational(value):
    if not isinstance(value,str) or not re.fullmatch(r'-?[0-9]{1,2}(?:/[1-9][0-9]?)?',value):
        raise ValueError('bounded rational string required')
    f=Fraction(value)
    if abs(f.numerator)>32 or f.denominator>16:raise ValueError('rational bound')
    return s.Rational(f.numerator,f.denominator)

def paired_contour(value):
    if not isinstance(value,dict) or set(value)!={'r','log_real','log_imag_pi','truncation','branch','coefficient'}:
        raise ValueError('exact paired contour fields required')
    r=value['r']
    if type(r) is not int or not 1<=r<=4:raise ValueError('multiplicity r=1..4')
    if value['branch']!='supplied-log' or value['coefficient']!='Q':raise ValueError('supplied logarithm and rational parameter coefficients required')
    u,v,T=map(rational,(value['log_real'],value['log_imag_pi'],value['truncation']))
    if T<1 or abs(v)>=r:raise ValueError('T>=1 and strict |theta|<r*pi required')
    ell=u+s.I*s.pi*v;delta=s.pi*(r-abs(v));poly=P[r]
    removable=u==0 and v.q==1 and int(v)%2==r%2
    val=-s.diff(poly,ELL).subs(ELL,ell) if removable else poly.subs(ELL,ell)/(1-(-1)**r*s.exp(ell))
    tails={str(c):str((2*s.pi)**r*s.exp(-c*u-delta*T)/(s.pi*delta)) for c in (s.Rational(1,2),s.Rational(3,2))}
    cap=(2*s.pi)**r*s.exp(-min(u/2,3*u/2)-delta*T)/(s.pi*(1-s.exp(-2*s.pi))**r)
    return {'schema':'Theory287PairedContourCertificate-v1','status':'constructed_guarded_contour',
      'input':value,'ell':str(ell),'pole_order':r,'factor_occurrences':2*r,'required_jet':r-1,
      'residue_at_one':str((-1)**r*s.exp(-ell)*poly.subs(ELL,ell)),
      'collision_polynomial':str(poly),'value':str(s.simplify(val)),'removable_value_used':bool(removable),
      'vertical_tail_bounds':tails,'horizontal_cap_bound':str(cap),'positive_decay':str(delta),
      'orientation':'right upward minus left upward','numerical_integration':False,
      'authority':'symbolic instance of written analytic contour theorem','automatic_promotions':0}

def build():
    h=s.Symbol('h');checks=[]
    for r in range(1,5):
        exact=s.expand(s.series((s.pi*h/s.sin(s.pi*h))**r*s.exp(-ELL*h),h,0,r).removeO()).coeff(h,r-1)
        assert s.simplify(exact-P[r])==0
        for j in range(-r+1,r):
            if j%2==r%2:assert s.simplify(P[r].subs(ELL,s.I*s.pi*j))==0
        checks.append({'r':r,'polynomial':str(exact),'independent_sine_taylor':True})
    example={'r':4,'log_real':'0','log_imag_pi':'0','truncation':'2','branch':'supplied-log','coefficient':'Q'}
    packets=[paired_contour({**example,'r':r}) for r in range(1,5)]
    packets += [paired_contour({**example,'r':3,'log_imag_pi':'1'}),paired_contour({**example,'log_imag_pi':'2'})]
    hostile=[]
    for patch in ({'log_imag_pi':'4'},{'r':0},{'r':True},{'branch':'principal'},{'truncation':'0'},{'log_real':'exp(1)'},{'coefficient':'C'}):
        try:paired_contour({**example,**patch})
        except ValueError as e:hostile.append({'patch':patch,'rejected':str(e)})
        else:raise AssertionError(patch)
    result={'schema':'Theory287Mellin-v1','exact_checks':checks,'packets':packets,'hostile_controls':hostile,
      'all_integer_r_proof':'theory287-mellin.md','native_bound':[1,4],'automatic_promotions':0}
    (ROOT/'theory287-mellin.json').write_text(json.dumps(result,indent=2)+'\n');print({'checks':len(checks),'packets':len(packets),'rejections':len(hostile)})
if __name__=='__main__':build()
