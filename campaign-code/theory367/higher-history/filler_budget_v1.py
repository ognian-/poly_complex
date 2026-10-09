"""Strict symbolic preallocation bounds for the literal five/seven recipes.

These bounds may abstain before an otherwise valid construction; a budget
stop is not an obstruction to the mathematical positive-degree family.
"""
from math import comb


def powers(values, length, max_degree=64):
    if type(values) not in (tuple,list) or len(values)!=length:
        raise ValueError('literal positive cover degree tuple')
    if any(type(v)is not int or v<1 for v in values):
        raise ValueError('positive exact integer cover degrees; booleans forbidden')
    if any(v>max_degree for v in values):
        raise ValueError('cover degree budget stop before allocation')
    return tuple(values)


def four_count(k,l):
    return 0 if min(k,l)==1 else 52+28*l+12*k*l


def correction_count(k):
    return 0 if k==1 else 16+4*k


def five_estimate(values):
    k,l,m=powers(values,3)
    D=four_count(k*l,m)+m*four_count(k,l)+four_count(k,l*m)+four_count(l,m)
    # Every four-simplex has5 faces. After collecting, polar/phase faces
    #number<=5D. Each of the two scalar tetrahedron corner cycles has<=4
    #faces, giving E<=5D+32 and G<=6D+32 before any collection.
    return {'domain4_count':D,'five_precollection_upper':6*D+32,
            'actual_l1_upper':6*D+32,'common_winding':k*l*m}


def seven_estimate(first,second,third):
    m,n=powers(first,2);p,q=powers(second,2);r,s=powers(third,2)
    G1=five_estimate([r,p,m])['five_precollection_upper']
    G2=five_estimate([s,q,n])['five_precollection_upper']
    # K has4 two-simplexes; Δ5×Δ2 has21 staircase shuffles.
    # Each H factor pair has dimensions4,3 and35 shuffles.
    cross=4*comb(7,5)*(G1+G2)
    H=comb(7,4)*(four_count(r,p)*correction_count(n)+correction_count(r)*four_count(q,n))
    return {'seven_precollection_upper':cross+H,'factor_five_bounds':[G1,G2],
            'H_expansion_count':H,'symbolic_only_before_allocation':True}


def guard_five(values,max_simplexes=100000):
    estimate=five_estimate(values)
    if estimate['five_precollection_upper']>max_simplexes:
        raise ValueError('five simplex budget stop before allocation')
    return estimate


def guard_seven(first,second,third,max_simplexes=2000000):
    estimate=seven_estimate(first,second,third)
    if estimate['seven_precollection_upper']>max_simplexes:
        raise ValueError('seven expanded simplex budget stop before allocation')
    return estimate
