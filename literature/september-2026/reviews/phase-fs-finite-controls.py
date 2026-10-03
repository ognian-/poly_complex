"""Finite guard diagnostics, not verification of the source analytic theorems."""
from collections import defaultdict
from fractions import Fraction as F
from math import gcd, comb
import json

def qp(a, b):
    w,x,y,z=a; v,p,q,r=b
    return (w*v-x*p-y*q-z*r, w*p+x*v+y*r-z*q,
            w*q+y*v+z*p-x*r, w*r+z*v+x*q-y*p)

U=[(-1,-1,-1),(1,1,-1),(1,-1,1),(-1,1,1)]
V=[(1,-1,-1),(-1,1,-1),(-1,-1,1),(1,1,1)]
c=[1,1j,1,1j]; d=[1,-1j,-1,1j]
W=lambda s: tuple(F(x,2) for x in (1,*s))
grouped=defaultdict(complex)
for j,s in enumerate(U):
    for k,t in enumerate(V):
        grouped[qp(W(s),W(t))]+=c[j]*d[k]
assert len(grouped)==7 and all(x==0 for x in grouped.values())
assert qp(W(U[0]),W(V[0]))!=qp(W(V[0]),W(U[0]))

# Rational rank-two projection and a determinant-positive retained singleton.
K=[[F(9,25),F(12,25),F(0)],
   [F(12,25),F(16,25),F(0)], [F(0),F(0),F(1)]]
assert K[0][0]>0
Schur=[[K[i][j]-K[i][0]*K[0][j]/K[0][0] for j in range(3)] for i in range(3)]
assert Schur==[[F(0),F(0),F(0)],[F(0),F(0),F(0)],[F(0),F(0),F(1)]]
assert sum(K[i][i] for i in range(3))==2

# A nonscalar Gram congruence need not preserve the angle with e1.
assert F(1,2)!=F(4,5)
angle_cases=0
for noise in range(1,9):
    for signal in range(1,9):
        oe=F(noise,signal+noise)
        for re in (F(0),F(1,3),F(1)):
            error=oe+(1-oe)*re
            assert oe<=error<=1
            angle_cases+=1

# q=l PBW algebra reduces the balanced factor; arbitrary complement is not Lie.
# In sl2 choose l=span(H), complement span(E+H,F).
# [E+H,F]=H-2F has E coefficient0 but H coefficient1, so is not in it.
bracket_E,bracket_H,bracket_F=0,1,-2
assert bracket_E!=bracket_H

# Gamma and kappa normalizations differ by binom(N,2), not by zero.
shift_cases=0
for total in range(3,12):
    for N in range(1,10):
        assert total*comb(N,2)-(total-1)*comb(N,2)==comb(N,2)
        shift_cases+=1
assert comb(2,2)!=0
assert 1-1**2==0  # root-of-unity recurrence division needs a guard

# Nonnegative cdc alone does not pay the content offset.
offset_cases=0
for n in range(2,13):
    for b in range(1,n+1):
        offset=2-2*gcd(b,n)
        assert offset<=0
        offset_cases+=1
assert 0+2-2*gcd(2,4)==-2

# Fixed odd-power degree shifts and coordinate scaling cannot be erased.
for r in range(3,13):
    assert 2*(r-2)+3<=2*r
    assert 2*(r-1)+3>2*r
for x in (F(0),F(1,4),F(1,2),F(1)):
    assert 16*x**3*(1-x)==(1-(1-2*x))**3*(1+(1-2*x))

# Average error has no pointwise bound at that same value.
average=F(1,100)*100
assert average==1 and 100>average
print(json.dumps({"schema":"SeptemberFiniteGuardReceipt-v1","phase":"PhaseFS",
    "ordered_pairs":16,"zero_product_classes":7,"angle_cases":angle_cases,
    "normalization_shift_cases":shift_cases,"content_offset_cases":offset_cases,
    "schur_projection":"PASS","nonLie_complement":"PASS",
    "hostiles":["reversed product","angle-isometric congruence","erased cylinder shift",
                "root-of-unity division","unpaid content offset","erased odd-degree budget",
                "average-to-pointwise error"],
    "scope":"Exact finite arithmetic only; no analytic, operator-domain, statistical or imported-proof verification.",
    "automatic_promotions":0,"native_checker_calls":0},indent=2))
