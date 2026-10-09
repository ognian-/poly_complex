"""Exact chart identities for the endpoint modification; geometry is proved separately."""
import sympy as S
from theory257_adjudication import install,json_data

def endpoint_chart(block,chart):
    if type(block)is not str or block not in ('first','second'):raise ValueError('named endpoint block required')
    if type(chart)is not str or chart not in ('slope','R','z','A'):raise ValueError('named first-modification chart required')
    A,b,c,z,w,R,t,s,a,beta,gamma,zeta,omega,rho,q=S.symbols('A b c z w R t s a beta gamma zeta omega rho q')
    sign=1 if block=='first' else -1
    F=A**2+b**8+c**8-sign*t*b**4*c**4-z**8-w**8+R**8
    if chart=='slope':
        sub={A:s**4*a,b:s*beta,c:s,z:s*zeta,w:s*omega,R:s*rho}
        actual=a*a+beta**8+1-sign*t*beta**4-zeta**8-omega**8+rho**8
        normal=a*a+(beta**4-sign*t/2)**2-zeta**8-omega**8+rho**8*(1+s**8)
        assert S.expand(normal-actual-(t*t/4-1+s**8*rho**8))==0
        central=normal.subs({t:2,rho:0})
        assert S.rem(beta**4-sign,S.diff(beta**4-sign,beta),beta)!=0
        roots=beta**4-sign
        divisor=['s','rho'];scale=s;extra={'central_directions':str(roots),'direction_count':4,
          'coordinate_jacobian':str(4*beta**3),'completion_residual':'t^2/4-1+s^8*rho^8',
          'universal_coefficient':'1+s^8','old_exceptional_factor_retained':True}
    elif chart=='R':
        sub={A:s**4*a,b:s*beta,c:s*gamma,z:s*zeta,w:s*omega,R:s}
        actual=a*a+beta**8+gamma**8-sign*t*beta**4*gamma**4-zeta**8-omega**8+1
        divisor=['s'];scale=s;extra={'central_critical_constant':1}
    elif chart=='z':
        sub={A:s**4*a,b:s*beta,c:s*gamma,z:s,w:s*omega,R:s*rho}
        actual=a*a+beta**8+gamma**8-sign*t*beta**4*gamma**4-1-omega**8+rho**8
        divisor=['s','rho'];scale=s;extra={'central_critical_constant':-1}
    else:
        sub={A:q**4,b:q*beta,c:q*gamma,z:q*zeta,w:q*omega,R:q*rho}
        actual=1+beta**8+gamma**8-sign*t*beta**4*gamma**4-zeta**8-omega**8+rho**8
        divisor=['q','rho'];scale=q;extra={'central_critical_constant':1,
          'mu4_weights':[1,-1,-1,-1,-1,-1],'fixed_origin_on_hypersurface':False}
    assert S.expand(F.subs(sub)-scale**8*actual)==0
    return {'block':block,'chart':chart,'strict_transform':str(actual),
      'original_R_factors':divisor,'multiplicities':[1]*len(divisor),
      'exact_substitution_checked':True,'extra':extra,
      'authority':'exact local polynomial certificate, not a global resolution evaluator'}

def transition_certificate():
    lam,U,V,z,w,R=S.symbols('lam U V z w R',nonzero=True)
    # Projective affine transition; R need not have the same unit as z,w.
    generators=[U,V]+[z**i*w**j*R**(4-i-j)for i in range(5)for j in range(5-i)]
    transformed=[g.subs({U:U/lam**4,V:V/lam**4,z:z/lam,w:w/lam},simultaneous=True)for g in generators]
    units=[S.cancel(a/b)for a,b in zip(transformed,generators)]
    assert all(not u.free_symbols-{lam} for u in units)
    slope=[g.subs({U:U/lam**4,V:V/lam**4,z:z/lam,w:w/lam,R:R/lam},simultaneous=True)for g in generators]
    assert all(S.cancel(a/b)==lam**-4 for a,b in zip(slope,generators))
    return {'weighted_generators':len(generators),'affine_generator_units':[str(x)for x in units],
      'slope_common_unit':'lam^-4','requires':'lam invertible; labeled normals; quotient ideal descent separately proved'}

def build():
    rows=[endpoint_chart(b,c)for b in ('first','second')for c in ('slope','R','z','A')]
    assert all(len(r['original_R_factors'])==len(r['multiplicities'])for r in rows)
    install('theory269-hodge.json',json_data({'schema':'Theory269EndpointCharts-v1',
      'charts':rows,'transition':transition_certificate(),'original_endpoint_count':8,
      'separated_strict_lines':16,'second_quotient_sections':32,'new_rays_per_section':3,
      'second_repair_total_exceptional_ray_divisors':96,
      'central_surface_support':{'cycle_dimension':2,'center_dimension':1,'CH_2_center':0,
        'left_localization_map_injective_claimed':False,'joined_boundary_computed':False},
      'hostile_omitted_s_changes_divisor':True,'automatic_promotions':0,
      'authority':'polynomial checks and named counts; geometric and Chow arguments in theory269-hodge.md'}))
    print({'chart_identities':8,'transition_generators':17,'endpoints':8})
if __name__=='__main__':build()
