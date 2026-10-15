"""Exact rational-parameter instances of the actual moving degree-six quotient.

This returns an algebraic map over Q(lambda), lambda^2=lambda2.  It does not
select the original CM continuation branch, nor a target marked Hodge class.
"""
from sage.all import QQ, PolynomialRing, gcd
import re

def evaluate(request):
    if type(request) is not dict or set(request) != {'schema','receiver','ell'}:
        raise ValueError('exact request fields required')
    if request['schema'] != 'Theory418MovingOcticIsogenyRequest-v1' or request['receiver'] != 'actual-Theory296-normalized-elliptic-family':
        raise ValueError('original elliptic family receiver required')
    raw=request['ell']
    if type(raw) is not str or len(raw)>40 or re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',raw) is None:
        raise ValueError('canonical rational parameter required')
    ell=QQ(raw)
    if str(ell)!=raw or max(abs(ell.numerator()),ell.denominator())>10**6:
        raise ValueError('reduced rational parameter with numerator and denominator <=1000000 required')
    if ell**2==3:raise ValueError('parameter denominator vanishes')
    v=8/(ell**2-3);b=(3+2*ell)*v**2;u=b/8-1
    if 16*b*b*(64-4*b)==0:raise ValueError('singular source curve')
    R=PolynomialRing(QQ,'x');H=R.fraction_field();x=H.gen()
    f=x**3+8*x*x+b*x
    a2=QQ(-16);b2=64-4*b;X2=x+8+b/x;w=v+8+b/v
    if not w:raise ValueError('kernel quotient chart degenerates')
    t=6*w*w+4*a2*w+2*b2;ww=10*w**3+8*a2*w*w+6*b2*w
    A4=b2-5*t;A6=-4*a2*t-7*ww
    X3=x+t/(x-w)+4*(w**3+a2*w*w+b2*w)/(x-w)**2
    X6=X3(X2);Y6=X6.derivative();r=-2*w+2*b2/w
    lam2=(3*r-16)/8
    if not lam2:raise ValueError('target scaling degenerates')
    ut=(3*r*r-32*r+A4)/(8*lam2*lam2)-1
    bt=8*(1+ut)
    if 16*bt*bt*(64-4*bt)==0:raise ValueError('singular target curve')
    Xt=(X6-r)/lam2
    identities={
        'order3_division':3*v**4+32*v**3+6*b*v*v-b*b==0,
        'quotient2':f*X2.derivative()**2==X2**3+a2*X2**2+b2*X2,
        'quotient3':(x**3+a2*x*x+b2*x)*X3.derivative()**2==X3**3+a2*X3**2+A4*X3+A6,
        'target_curve':f*Y6**2/lam2**3==Xt**3+8*Xt**2+bt*Xt,
        'coprime_coordinates':gcd(Xt.numerator(),Xt.denominator()).degree()==0,
        'degree6':max(Xt.numerator().degree(),Xt.denominator().degree())==6,
        'differential_scale':Xt.derivative()==Y6/lam2,
        'wrong_target_translation_rejected':f*Y6**2/lam2**3!=(Xt+1)**3+8*(Xt+1)**2+bt*(Xt+1),
    }
    if not all(identities.values()):raise ValueError('exact construction identity failed')
    def rational_function(q):
        return dict(numerator_coefficients_ascending=[str(c) for c in q.numerator()],denominator_coefficients_ascending=[str(c) for c in q.denominator()])
    return dict(schema='Theory418MovingOcticIsogenyResponse-v1',status='PASS',request=request,
        coefficient_field=dict(base='QQ',extension_relation='lambda^2='+str(lam2),lambda_branch_selected=False),
        source=dict(equation='y^2=x^3+8*x^2+8*(1+u)*x',u=str(u)),
        target=dict(equation='Y^2=X^3+8*X^2+8*(1+ut)*X',ut=str(ut)),
        map=dict(X=rational_function(Xt),Y_over_y_times_lambda_cubed=rational_function(Y6)),
        exact_degree=6,checks=identities,
        graph_recipe=['Clear denominators in X-Xt(x) and lambda^3*Y-y*Y6(x).','Include both elliptic equations and saturate by map denominators before projective closure.'],
        residuals=['Chosen CM continuation branch and native octic finite cover are not supplied by a rational parameter.','This output does not compute the target surface ideal, original24 marked cycle class or exceptional correction of the degree64 map.'],
        native_composable=False,native_source_port=False,automatic_promotions=0)

# Independent mutation fixture.
