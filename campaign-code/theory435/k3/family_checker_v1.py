"""Exact K3-family operands and a Kumar--Kuwata comparison mechanism.

Invoke with the Sage 10.9 Python interpreter and absolute paths; see README.md.
This checks finite algebra, not the written Chow-boundary proof.
"""
from sage.all import QQ, PolynomialRing
from sage.version import version as sage_version
from pathlib import Path
import argparse, json, hashlib


def checked_input(data):
    expected = {'schema', 'a', 'characteristic', 'boundary_policy', 'requested_claim'}
    if set(data) != expected:
        raise ValueError('exact request keys required')
    if data['schema'] != 'Theory435K3FamilyRequest-v1':
        raise ValueError('unsupported schema')
    if type(data['characteristic']) is not int or data['characteristic'] != 0:
        raise ValueError('only characteristic zero is covered')
    pair = data['a']
    if (not isinstance(pair, list) or len(pair) != 2 or
        any(type(z) is not int for z in pair) or pair[1] <= 0 or
        any(abs(z) > 10**6 for z in pair)):
        raise ValueError('a must be a bounded rational numerator/positive denominator')
    a = QQ(pair[0])/pair[1]
    if a in (0, 1, -1):
        raise ValueError('singular family: a=0,+1,-1 excluded')
    if data['boundary_policy'] != 'actual-coordinate-fibres':
        raise ValueError('actual contracted-curve classification required; arbitrary divisors forbidden')
    if data['requested_claim'] != 'rank-four-chow-summand':
        raise ValueError('checker does not certify transcendental identification or novelty')
    return a


def universal_graph():
    # a^2=c^3+1 is used as a polynomial substitution, not a numerical root.
    R = PolynomialRing(QQ, names=('V','w','u','t','c'), order='lex')
    V,w,u,t,c = R.gens(); F=R.fraction_field()
    b=c**3+1; d=c**3; P=t*(t*t-1)*(t*t-b)
    J=R.ideal([V*V-P+u**6,w**3-P]); G=J.groebner_basis()
    T=F(w*w+c*c*t*t)/(c*t*w)
    Z=F(c*(t**4-b)*(w+c*t))/(d*t*w*w)
    X=F(w)/u**2; Y=F(V)/u**3; k=F(2*(1+b))/d
    expressions={
        'Eomega':Y*Y-X**3+1,
        'Eplus':Z*Z-(T+2)*(T**3-3*T+k),
        'genus_two':F((t*t-b/t**2)**2)-(F(w)/t)**6-2*(1+b)*(F(w)/t)**3-d*d,
    }
    residuals={name:str(R(F(f).numerator()).reduce(G)) for name,f in expressions.items()}
    assert set(residuals.values()) == {'0'}
    wrong_Z=F(c*(t**4-b)*(w+c*t))/(3*t*w*w)
    wrong=R((wrong_Z**2-(T+2)*(T**3-3*T+k)).numerator()).reduce(G)
    assert wrong != 0
    # eta derivative gives dt/w=(3c^2/(2d))R dR/s; four trace factors upstairs.
    trace_reduced=F(-3*c*c)/d
    assert trace_reduced == -F(3)/c
    return {'parameter_relation':'a^2=c^3+1', 'residuals':residuals,
            'wrong_fixed_3_denominator_rejected':True,
            'wrong_fixed_3_residual_sha256':hashlib.sha256(str(wrong).encode()).hexdigest(),
            'reduced_holomorphic_trace':str(trace_reduced),
            'ideal_scope':'Localization at t*u*X; contraction is saturated affine graph, not a computed global resolution.'}


def kumar_kuwata(a):
    """Apply 1409.2931v3 (2.2)--(2.4) to the actual two elliptic factors."""
    k=2*(1+a*a)/(a*a-1)
    A=-3*(2*k+5); B=k*k+14*k+22
    Rt=PolynomialRing(QQ,'s'); s=Rt.gen(); K=Rt.fraction_field()
    R=PolynomialRing(K,names=('x2','x1'),order='lex'); x2,x1=R.gens(); F=R.fraction_field()
    ss=R(s)
    relation=x2**3-1-ss**6*(x1**3+A*x1+B)
    G=R.ideal(relation).groebner_basis()
    # Source c=0,d=-1; avoid colliding its coefficients with our cube root c.
    NX=-ss**2*(2*A*ss**4)*x1-3*(B*ss**6+1)-(A*ss**4)*x2
    DX=ss**2*(ss**2*x1-x2)
    NY=(6*(A*ss**4)*(B*ss**6+1)+6*(A*ss**4)*(A*ss**6*x1)
        -9*(B*ss**6+1)*(ss**4*x1*x1-x2*x2))
    DY=2*ss**3*(ss**2*x1-x2)**2
    X=F(NX)/DX; Y=F(NY)/DY
    D1=-16*(4*A**3+27*B**2); D2=QQ(-432)
    rhs=X**3+(D1*ss**6-864*B+D2/ss**6)/64
    remainder=R((Y**2-rhs).numerator()).reduce(G)
    assert remainder == 0
    hostile=R(((2*Y)**2-rhs).numerator()).reduce(G)
    assert hostile != 0
    # Quartic to short Weierstrass: U=3+(k-2)/(T+2), N=(k-2)Z/(T+2)^2.
    Q=PolynomialRing(QQ,'T'); T=Q.gen(); H=Q.fraction_field()
    cubic_x=3+H(k-2)/(T+2)
    cubic_y_squared=(k-2)**2*H((T+2)*(T**3-3*T+k))/(T+2)**4
    assert cubic_y_squared-cubic_x**3-A*cubic_x-B == 0
    j=-27*(a*a-1)*(9*a*a-1)**3/(a*a)
    assert j == 1728*4*A**3/(4*A**3+27*B**2)
    return {'source':'Kumar--Kuwata 1409.2931v3 equations (2.2)--(2.4)',
            'receiver':'A_a=Eplus_a times Eomega; F^(6) is a comparison object, not identified with S_a',
            'k':str(k),'Eplus_short_Weierstrass_A':str(A),'Eplus_short_Weierstrass_B':str(B),
            'Eplus_discriminant':str(D1),'j_Eplus':str(j),
            'quartic_conversion_residual':'0','source_map_residual':str(remainder),
            'incorrect_Y_scale_rejected':True,
            'j_zero_isogeny_jump':bool(j==0),
            'nonCM_certified_by_nonintegral_rational_j':bool(j.denominator()!=1),
            'not_certified':['S_a birational to F^(n)','marked integral lattice','novelty','source generic Mordell-Weil table at j=0']}


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--input',required=True);parser.add_argument('--output',required=True)
    args=parser.parse_args(); request_path=Path(args.input); data=json.loads(request_path.read_text())
    try:
        a=checked_input(data)
    except (ValueError, TypeError) as e:
        out={'schema':'Theory435K3FamilyReceipt-v1','accepted':False,'reason':str(e),
             'automatic_promotions':0,'native_composable':False}
    else:
        Q=PolynomialRing(QQ,'q');q=Q.gen();O=Q.quotient(q*q+q+1,'omega');omega=O.gen()
        scalar=sum((8 if n%3==0 else -4)*2*omega**n for n in range(6))
        assert scalar==48 and scalar/4==12
        out={'schema':'Theory435K3FamilyReceipt-v1','accepted':True,'a':str(a),
             'backend':'SageMath '+sage_version,'request_sha256':hashlib.sha256(request_path.read_bytes()).hexdigest(),
             'graph':universal_graph(),'literature_mechanism':kumar_kuwata(a),
             'curve_motive_scalars':{'old':str(scalar),'reduced':str(scalar/4)},
             'authority':'Exact finite algebra only; geometric Chow statement is separate written proof',
             'native_composable':False,'automatic_promotions':0}
    Path(args.output).write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'accepted':out['accepted'],'output':args.output,'a':out.get('a'),'reason':out.get('reason')}))


if __name__=='__main__': main()
