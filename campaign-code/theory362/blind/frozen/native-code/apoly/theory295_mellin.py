"""Uniform collision constants and guarded compact-contour check."""
import sympy as s

def contour_guard(r0,v0,v1,eta,d):
    args=list(map(s.Rational,(r0,v0,v1,eta,d)))
    r0,v0,v1,eta,d=args
    return bool(r0>0 and 0<v0<=v1 and 0<eta<min(r0/2,1/(4*v1)) and eta<d<1/v1-eta)

def audit():
    e,L,r,nu,mu=s.symbols('e L r nu mu',positive=True)
    # Required constant after pole cancellation, evaluated from local jets.
    term=s.gamma(r)*(1/(mu*e)-s.EulerGamma)/nu
    term+=s.gamma(r)*(1+e*s.polygamma(0,r))*(1-e*L)*(-1/(nu*e)-s.EulerGamma)/mu
    constant=s.expand(term).coeff(e,0)
    expected=s.gamma(r)/(nu*mu)*(L-s.polygamma(0,r)-s.EulerGamma*(nu+mu))
    assert s.simplify(constant-expected)==0
    assert s.expand(term).coeff(e,-1)==0
    assert contour_guard('1','1/2','2','1/10','1/4')
    assert not contour_guard('1','1/2','2','1/10','9/20')
    assert not contour_guard('1','1/2','2','1/10','1/20')
    return {'schema':'Theory295UniformCollision-v1','constant':str(expected),
      'compact_guard_example':{'r0':'1','v0':'1/2','v1':'2','eta':'1/10','d':'1/4'},
      'uniform_remainder':'C t^(-r-d), t>=1, |epsilon|<=eta',
      'C_explicit':False,'all_parameter_authority':'written compact-contour proof',
      'two_poles_required':True,'group_tube_cast':False,'automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory295-mellin.json',json_data(audit()))
