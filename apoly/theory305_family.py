"""Exact quartic-wall identities; integrality/reducedness uses the written proof."""
import sympy as s


def checks():
    R1,R2,Q1,Q2=s.symbols('R1 R2 Q1 Q2');I=s.I
    f1=R1-Q1+I*(R2+Q2);f2=R2-Q2-I*(R1+Q1)
    r=R1+I*R2;q=Q1-I*Q2
    assert s.expand(f1-(r-q))==0
    assert s.expand(f2-(-I*r-I*q))==0
    change=s.Matrix([[1,-1],[-I,-I]])
    assert change.det()==-2*I
    x,y,l=s.symbols('x y l')
    product=s.expand(s.prod(x-I**j*l*y for j in range(4)))
    residual=s.rem(s.Poly(product-x**4-I*y**4,l),s.Poly(l**4+I,l)).as_expr()
    assert residual==0
    u,v,r0,t=s.symbols('u v r t')
    pulled=I*(u**8+v**8)+(r0**8+t**8)
    derivatives=[s.diff(pulled,w) for w in (u,v,r0,t)]
    assert all(s.Poly(d,w).degree()==7 for d,w in zip(derivatives,(u,v,r0,t)))
    return {'schema':'Theory305NativeQuarticWall-v1','wall_parameter':'i',
            'row_change_determinant':str(change.det()),'quartic_generators':['R1+iR2','Q1-iQ2'],
            'component_factor':'x_(1,3)-i^j*eta^-1*x_(2,3),j=0..3,eta=exp(pi*i/8)',
            'parameter_field_contains':['i','a','eta'],'a_fourth_power':2,'eta_eighth_power':-1,
            'factorization_residual':str(residual),'component_count':4,'component_degree':16,'total_degree':64,
            'component_dimension':3,'ambient_dimension':6,
            'pulled_back_quartic':str(pulled),'gradient':list(map(str,derivatives)),
            'multiplicity_each':1,'integrality_authority':'written invariant-domain argument; independent review pending',
            'new_integral_lattice_rank_claimed':False,'old_rational_interface_unchanged':True,
            'automatic_promotions':0}


if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory305-family.json',json_data(checks()))
