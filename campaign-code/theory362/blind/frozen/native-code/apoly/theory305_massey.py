"""Ordered normalized group cochains for a native Heisenberg Massey triple."""
import sympy as s


def mul(g, h):
    return (g[0]+h[0], g[1]+h[1], g[2]+h[2]+g[0]*h[1], g[3]+h[3])


def A(g): return g[0]
def B(g): return g[1]
def C(g): return -g[2]
def T(g): return g[3]
def U(g): return -g[0]*(g[0]-1)/s.Integer(2)
def R(g,h): return A(g)*C(h)+U(g)*B(h)


def d1(f,g,h): return f(h)-f(mul(g,h))+f(g)
def d2(f,g,h,k): return f(h,k)-f(mul(g,h),k)+f(g,mul(h,k))-f(g,h)


def symbolic_checks():
    g,h,k = [s.symbols(f'x{i} y{i} z{i} t{i}') for i in (1,2,3)]
    p,q,r = s.symbols('p q r')
    assert mul(mul(g,h),k) == mul(g,mul(h,k)) or all(s.expand(a-b)==0 for a,b in zip(mul(mul(g,h),k),mul(g,mul(h,k))))
    assert s.expand(d1(C,g,h)-A(g)*B(h)) == 0
    assert s.expand(d1(U,g,h)-A(g)*A(h)) == 0
    assert s.expand(d2(R,g,h,k)) == 0
    wrong = lambda a,b: A(a)*C(b)
    hostile = s.expand(d2(wrong,g,h,k))
    assert hostile == -g[0]*h[0]*k[1]
    transform = lambda v: (p*v[0],q*v[1],p*q*v[2],r*v[3])
    delta = s.expand(R(transform(g),transform(h))-p*p*q*R(g,h))
    correction = q*(p-p*p)/2
    assert s.expand(delta-correction*d1(C,g,h)) == 0
    return {'dC_equals_AB': True, 'dU_equals_AA': True, 'dR_equals_zero': True,
            'omitted_U_defect': str(hostile),
            'scaling_coboundary_coefficient': str(correction),
            'cochain_strict_naturality_claimed': False}


def bar_period(f,g,h):
    if mul(g,h) != mul(h,g):
        raise ValueError('commuting pair required for the two-term torus bar cycle')
    return s.simplify(f(g,h)-f(h,g))


def receipt():
    X,Y,Z,V = [(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
    pairs = [(X,Z),(Y,Z),(X,V),(Y,V)]
    periods = [int(bar_period(R,*pair)) for pair in pairs]
    at = lambda g,h: A(g)*T(h)
    tb = lambda g,h: T(g)*B(h)
    ambiguity = [[int(bar_period(f,*pair)) for pair in pairs] for f in (at,tb)]
    assert periods == [-1,0,0,0]
    assert s.Matrix(ambiguity).rank() == 2
    assert s.Matrix(ambiguity+[periods]).rank() == 3
    return {'schema': 'Theory305OrderedHeisenbergMassey-v1', 'checks': symbolic_checks(),
            'torus_order': ['XZ','YZ','XT','YT'], 'representative_periods': periods,
            'indeterminacy_period_rows': ambiguity,
            'full_indeterminacy_dimension': 2, 'zero_in_affine_set': False,
            'integral_class_primitive_by_period': True,
            'authority': 'literal symbolic identities plus native K(pi,1), Gysin and period proof; independent review pending',
            'strict_CE_to_ordered_DGA_map_constructed': False, 'automatic_promotions': 0}


if __name__ == '__main__':
    from theory257_adjudication import install, json_data
    install('theory305-massey.json', json_data(receipt()))
