"""Exact companions to the native two-direction conormal separator."""
import sympy as sp
from theory291_solid import section

def audit():
    theta,s,h,h_next,b=sp.symbols('theta s h h_next b')
    H=section([h,h,h_next]); S=sp.diag(s,h-s,h-s)
    Theta=sp.diag(theta,1-theta,1-theta)
    c=H*S-S*H; d=H*Theta-Theta*H
    assert sp.expand(c[0,2]-(h-2*s)*(h_next-h))==0
    assert sp.expand(d[0,2]-(1-2*theta)*(h_next-h))==0
    assert sp.expand((c[0,2]-b*d[0,2]).subs(h,2*s+b*(1-2*theta)))==0
    # Jacobi uses actual [s,theta]=0; it does not imply [c,theta]=0.
    assert (c*Theta-Theta*c-d*S+S*d).applyfunc(sp.expand)==sp.zeros(3)
    assert c*Theta-Theta*c!=sp.zeros(3)
    return {'schema':'Theory294NativeConormalDirections-v1',
        'scalar_b':'(h-2s)/(1-2theta) in T, transcendental over L',
        'leading_ratio':'rho1(c)[0,2]/rho1(d)[0,2]=b',
        'native_L_left_conormal_rank_at_least':2,
        'old_c_in_E_skew_d_series':False,
        'new_d_in_L_left_c_series':False,
        'native_compatibility':'[c,theta]=[d,s]',
        'native_unit_association':'c=Psi(b)d; d=Psi(b)^(-1)c with b in T nonzero',
        'principal_native_left_ideals_equal':True,
        'coefficient_belongs_to_L':False,
        'joint_algebra_presentation_complete':False,
        'whole_completion_faithful':False,
        'solid_comparison':False,'automatic_promotions':0}

if __name__=='__main__':
    import json
    print(json.dumps(audit(),indent=2,sort_keys=True))
