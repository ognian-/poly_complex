"""Exact independent small receiver for nested integral folds."""
from itertools import product
from math import lcm
import sympy as sp
from theory257_adjudication import install, json_data, file_sha, ROOT

def add(x, y):
    return tuple((a+b) % 8 for a, b in zip(x, y))

def cosets(group, subgroup):
    return {min(add(x, a) for a in subgroup) for x in group}

def certificate():
    F = sp.Matrix([[1,1,0],[0,2,1],[0,0,2]])
    G = sp.Matrix([[8,-4,2],[-4,4,-2],[2,-2,3]])
    N = sp.Matrix([[1,0,0],[0,1,1],[0,0,2]])
    assert F.T*G*F == 8*sp.eye(3)
    assert all(G[:i,:i].det()>0 for i in (1,2,3))
    H = {tuple((k*v)%8 for v in (2,6,4)) for k in range(4)}
    A = {(0,0,0),(4,4,0)}
    D = set(product(range(8), repeat=3))
    def perp(S):
        return {x for x in D if all(sum(a*b for a,b in zip(x,y))%8 == 0 for y in S)}
    AP, HP = perp(A), perp(H)
    assert A <= H <= HP <= AP
    dn = cosets(AP,A)
    # Enumerate quotient pairing after first reduction, not order-only arithmetic.
    hbar = cosets(H,A)
    hpbar = {x for x in dn if all(sum(a*b for a,b in zip(x,y))%8 == 0 for y in hbar)}
    staged = {min(min(add(add(x,h),a) for a in A) for h in hbar) for x in hpbar}
    direct = cosets(HP,H)
    assert staged == direct
    Pi = [F[:,i:i+1]*F.inv()[i:i+1,:] for i in range(3)]
    denominators = [int(lcm(*(int(x.q) for x in p))) for p in Pi]
    assert sum(Pi,sp.zeros(3)) == sp.eye(3)
    assert all(p*p == p and G*p == p.T*G for p in Pi)
    assert denominators == [4,4,2]
    assert lcm(*denominators)==4
    assert all(x.q==1 for x in N.inv()*F)
    assert abs((N.inv()*F).det())==abs(N.det())==2
    return {'schema':'Theory312IntegralComposition-v1',
            'F':[list(map(int,F.row(i))) for i in range(3)],
            'G':[list(map(int,G.row(i))) for i in range(3)],
            'stage_orders':[2,2], 'stage_exponents':[2,2],
            'total_glue_order':4, 'total_glue_exponent':4,
            'component_discriminant_order':len(D),
            'annihilator_orders':[len(AP),len(HP)],
            'staged_discriminant_orders':[len(dn),len(staged)],
            'projector_denominators':denominators,
            'staged_equals_direct_partition':True,
            'raised_state_warning':'integer dual loads need not be native states',
            'automatic_promotions':0}

if __name__ == '__main__':
    data=certificate()
    data['producer']={'path':'apoly/theory312_integral_composition.py',
                      'sha256':file_sha(ROOT/'apoly/theory312_integral_composition.py')}
    install('theory312-integral-composition.json',json_data(data))
    print('PASS nested gluing: nonsplit Z/4, exact staged discriminant partitions')
