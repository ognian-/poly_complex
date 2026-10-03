"""Finite identity/guard diagnostics, never source theorem certification."""
import json
from fractions import Fraction as Q
from math import isqrt

# Holder spatial radius epsilon^2 in dimension two and defect epsilon.
assert 1+2*2==5
# Weak convergence does not imply convergence on an atomic singleton.
assert [int(Q(1,n)==0) for n in range(1,20)] == [0]*19
assert int(Q(0)==0) == 1

# Matching opposite outward-normal fluxes cancel; erasing signs doubles.
for f in range(-4,5):
    assert f + (-f) == 0 and f+f == 2*f
# A quadratic Taylor coefficient is half the ordinary Hessian.
for a in range(-4,5):
    coefficients=[0,0,a]
    derivative=[(i+1)*coefficients[i+1] for i in range(2)]
    second=[derivative[1]]
    assert second==[2*a]
assert -2+2==0
# A strip-restricted indicator can have a zero global essential infimum.
assert min([0,1,1])==0 and min([1,1])==1

# Mixed perturbations and radius-dependent cubic coefficient.
eta_order=2
assert 1+eta_order==3 and 2*eta_order==4
radius=Q(2);assert radius**2==4 and radius**2!=1
# Weighted certificate margin for the source's fixed 2x2 block.
F=[[Q(5,3),Q(1)],[Q(1),Q(2,3)]]
assert F[0][0]>0 and F[0][0]*F[1][1]-F[0][1]*F[1][0]>0
for n in range(7):
    z=Q(1,2)
    for _ in range(n):z*=z
    assert z==Q(1,2**(2**n))
    gain=Q(2,3)*z
    assert gain.denominator.bit_length()>2**n

# Exact Galerkin complement in one fixed SPD energy form.
cases=0
def mm(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return [list(c) for c in zip(*A)]
def mv(A,v):return [sum(a*b for a,b in zip(row,v)) for row in A]
for aa in range(2,6):
    A=[[Q(aa),Q(1)],[Q(1),Q(aa+1)]]
    P=[[Q(1),Q(1,aa)],[Q(0),Q(0)]]
    assert mm(P,P)==P and mm(tr(P),A)==mm(A,P)
    for u0 in range(-2,3):
        for v0 in range(-2,3):
            u=[Q(u0),Q(1)];v=[Q(v0),Q(2)]
            pu=mv(P,u);pv=mv(P,v)
            h=[pu[i]+v[i]-pv[i] for i in range(2)]
            assert mv(A,[h[i]-u[i] for i in range(2)])[0]==0
            cases+=1
J=[Q(1),Q(1)];b=[Q(1),Q(0)];xi=Q(1,2)
res=[J[i]*xi-b[i] for i in range(2)]
assert any(res) and sum(J[i]*res[i] for i in range(2))==0

# Critical active-length power is monomial-specific.
for k in [3,4,5,7]:
    ak=Q(2*(k-1),k-2);sc=Q(k-2,3*k-4)
    assert sc*(1+ak)==1
# Antipodal normals forbid an unrestricted determinant/distance comparison.
n=[1,0];nn=[-1,0]
assert n[0]*nn[1]-n[1]*nn[0]==0 and sum((a-b)**2 for a,b in zip(n,nn))==4

# Fixed graph-metric Lagrangian: derivative at +/-v is +/- A v.
for rt in [5,7,11,13]:
    aa=Q(rt*rt-1,24);A=[[aa,Q(0)],[Q(0),aa]]
    v=[Q(2),Q(2)];d=Q(3);B=[[d*z for z in row] for row in A]
    assert 1+sum(z*z for z in v)==d*d
    vBv=sum(a*b for a,b in zip(v,mv(B,v)))
    assert 1+vBv==rt*rt
    for sign in [-1,1]:
        q=[sign*z for z in v]
        denominator2=1+sum(a*b for a,b in zip(q,mv(B,q)))
        denominator=isqrt(denominator2.numerator)
        assert denominator2.denominator==1 and denominator*denominator==denominator2
        at=[Q(rt,3)*z/denominator for z in mv(B,q)]
        assert at==[sign*z for z in mv(A,v)]
# Superfast waist dominates each tested fixed inverse-radius power.
for power in range(1,13):
    exponents=[-2**k+power*k for k in range(12,19)]
    assert all(b<a for a,b in zip(exponents,exponents[1:]))

print(json.dumps({'status':'PASS','energy_complement_cases':cases,
    'quadratic_normalizations':9,'repeated_squaring_cases':7,
    'critical_powers':4,'graph_metric_gradient_cases':8,
    'automatic_promotions':0,'native_checker_calls':0,
    'claim':'Finite local identities and hostile guards only; no source theorem certified.'}))
