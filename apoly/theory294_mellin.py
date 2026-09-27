"""Actual Gamma-product heat receiver and a normalized octic period ratio.

Analytic integral/continuation proofs are separate from these exact jets.
"""
import sympy as s
from theory287_mellin import rational

u=s.Symbol('u')

def normalized_solutions(p,order=9):
    if type(p)is not int or p not in (1,3):raise ValueError('named p=1 or3 block')
    if type(order)is not int or not 1<=order<=15:raise ValueError('jet order1..15')
    a=s.Rational(p,8)
    E=sum(s.rf(a,j)**2/(s.rf(s.Rational(1,2),j)*s.factorial(j))*(u*u/4)**j
          for j in range(order//2+1))
    O=u*sum(s.rf(a+s.Rational(1,2),j)**2/(s.rf(s.Rational(3,2),j)*s.factorial(j))*(u*u/4)**j
          for j in range((order-1)//2+1))
    return E,O

def ratio_jet(p,order=9):
    E,O=normalized_solutions(p,order)
    return s.series(O/E,u,0,order+1).removeO().expand()

def schwarzian(p):
    a=s.Rational(p,8)
    P=(1+4*a)*u/(u*u-4);Q=4*a*a/(u*u-4)
    return s.factor(2*Q-s.diff(P,u)-P*P/2)

def period_service(value):
    if type(value)is not dict or set(value)!={'block','order','receiver','coefficient'}:
        raise ValueError('exact block/order/receiver/coefficient fields')
    if value['receiver']!='octic-marked-local-projective-period' or value['coefficient']!='Q':
        raise ValueError('named normalized local projective period only')
    p=value['block'];order=value['order'];jet=ratio_jet(p,order)
    return {'schema':'Theory294OcticProjectivePeriod-v1','input':value,
      'ratio_jet':[str(jet.coeff(u,n)) for n in range(order+1)],
      'normalization':'r(0)=0,rprime(0)=1,rsecond(0)=0',
      'Schwarzian':str(schwarzian(p)),
      'FoxH_packet':'Gamma(z) Gamma(p/8-z/2)^2; 0<Re(z)<p/4',
      'analytic_domain':'local germ at0, continued from actual positive integral',
      'full_compact_Betti_period_matrix':False,
      'cycle_producer':False,'automatic_promotions':0}

def product_heat(value):
    if type(value)is not dict or set(value)!={'shape_a','shape_b','power_a','power_b','receiver','coefficient'}:
        raise ValueError('exact Gamma-product fields')
    if value['receiver']!='independent-gamma-product-positive-trace' or value['coefficient']!='Q':
        raise ValueError('named positive product receiver only')
    a,b,nu,mu=[rational(value[k]) for k in ('shape_a','shape_b','power_a','power_b')]
    if any(not s.Rational(1,8)<=x<=2 for x in (a,b,nu,mu)):raise ValueError('positive rational range[1/8,2]')
    ra,rb=a/nu,b/mu;r=min(ra,rb)
    if ra==rb:
        logcoef=s.gamma(r)/(nu*mu*s.gamma(a)*s.gamma(b))
        constant=logcoef*(-s.polygamma(0,r)-s.EulerGamma*(nu+mu))
        leading={'exponent':str(r),'log_degree':1,'log_coefficient':str(logcoef),'constant_coefficient':str(constant)}
    else:
        coef=s.gamma(ra)*s.gamma(b-mu*ra)/(nu*s.gamma(a)*s.gamma(b)) if ra<rb else s.gamma(rb)*s.gamma(a-nu*rb)/(mu*s.gamma(a)*s.gamma(b))
        leading={'exponent':str(r),'log_degree':0,'coefficient':str(coef)}
    return {'schema':'Theory294GammaProductHeat-v1','input':value,
      'operator':'Delta=x^nu y^mu on independent probability Gamma product measure',
      'Mellin':'Gamma(z)Gamma(a-nu*z)Gamma(b-mu*z)/(Gamma(a)Gamma(b))',
      'strip_upper':str(r),'kernel_trace_rank':0,'trace_rank':1,
      'log_determinant':str(nu*s.polygamma(0,a)+mu*s.polygamma(0,b)),
      'leading_large_time':leading,'leading_only_not_global_error_bound':True,
      'group_or_tube_identification':False,'L2_torsion':False,'automatic_promotions':0}

def audit():
    expected=(u*u+11)/(2*(u*u-4)**2)
    for p in (1,3):
        assert s.cancel(schwarzian(p)-expected)==0
        E,O=normalized_solutions(p,13);a=s.Rational(p,8)
        for y in (E,O):
            residual=s.expand((4-u*u)*s.diff(y,u,2)-(1+4*a)*u*s.diff(y,u)-4*a*a*y)
            assert all(residual.coeff(u,n)==0 for n in range(11))
    assert ratio_jet(1,11)==ratio_jet(3,11)
    assert ratio_jet(1,3)==u+s.Rational(11,192)*u**3
    collision=product_heat({'shape_a':'1','shape_b':'1','power_a':'1','power_b':'1',
        'receiver':'independent-gamma-product-positive-trace','coefficient':'Q'})
    assert collision['leading_large_time']['log_coefficient']=='1'
    assert collision['leading_large_time']['constant_coefficient']=='-EulerGamma'
    return {'schema':'Theory294Mellin-v1','period':period_service({'block':1,'order':9,
        'receiver':'octic-marked-local-projective-period','coefficient':'Q'}),
        'collision':collision,'two_normalized_ratios_equal_through_order':11,
        'all_orders_equality_authority':'identical Schwarzian plus identical three initial values; written proof',
        'normalization_necessary':True,'automatic_promotions':0}

if __name__=='__main__':
    import json
    print(json.dumps(audit(),indent=2,sort_keys=True))
