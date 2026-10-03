"""Finite algebraic controls; source categorical/analytic claims stay scoped."""
from fractions import Fraction as F
from itertools import product
from math import factorial
import json

def cyclic_product(a,b):
    n=len(a)
    return [sum(a[i]*b[(k-i)%n] for i in range(n)) for k in range(n)]

cyclic_cases=0
for q in range(2,10):
    norm=[1]*q; difference=[-1,1]+[0]*(q-2)
    assert cyclic_product(norm,difference)==[0]*q
    assert sum(norm)==q and sum(difference)==0
    for z in range(-4,5):
        assert sum([z]*q)==z*q
        cyclic_cases+=1
    ranks={True:0,False:0}
    for i in range(1,9):
        for trivial in (True,False):
            ranks[trivial]=q**(i-1)-ranks[trivial]-(1 if i==1 and trivial else 0)
        assert ranks[True]-ranks[False]==(-1)**i

# Multiplication by p on finite torsion supplies both quotient and kernel.
torsion_cases=0
for p,n in product((2,3,5),range(1,21)):
    image={p*x%n for x in range(n)}
    kernel={x for x in range(n) if p*x%n==0}
    assert len(kernel)==n//len(image)
    assert (len(kernel)>1)==(n%p==0)
    torsion_cases+=1
assert 3%3==0  # trace of Id_3 is zero in characteristic three

period_cases=0
centers=[(F(0),F(0),F(0)),(F(1),F(2),F(-1)),(F(3),F(1),F(4))]
for i,j,k in product(range(3),repeat=3):
    ij=tuple(y-x for x,y in zip(centers[i],centers[j]))
    jk=tuple(y-x for x,y in zip(centers[j],centers[k]))
    ik=tuple(y-x for x,y in zip(centers[i],centers[k]))
    assert tuple(x+y for x,y in zip(ij,jk))==ik
    period_cases+=1
assert F(1,2).denominator!=1

radial_cases=0
for e,r in product((F(0),F(1,2),F(1),F(2)),(F(1,2),F(1),F(3))):
    den=1+2*e*r
    def derivative(n):
        return 2*(-1)**(n-1)*factorial(n)*(2*e)**(n-1)/den**(n+1)
    bilaplace=derivative(4)+4*derivative(3)/r
    assert bilaplace==192*e*e/(r*den**5)
    curvature=F(1,2)*(2*r/den)*bilaplace
    assert curvature==192*e*e/den**6
    dr=-2304*e**3/den**7
    ddr=32256*e**4/den**8
    metric_laplace=(2*r/den)*(ddr+2*dr/r)
    assert 2*metric_laplace==18432*e**3*(5*e*r-1)/den**9
    radial_cases+=1
assert F(-144,384)==F(-3,8)

quadratic_cases=0
def s(x):return x*(x+1)//2
for x,y in product(range(-6,7),repeat=2):
    assert s(x+y)==s(x)+s(y)+x*y
    quadratic_cases+=1
assert (s(1)-s(-1))%2==1  # literal functor-sign normalization mismatch

def mm(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
R=[[0]*4 for _ in range(4)];D=[[0]*4 for _ in range(4)]
# basis: (1,1),(a,1),(1,eps),(a,eps); right actions retain eps*a=-a*eps.
R[1][0]=1;R[3][2]=-1
D[2][0]=1;D[3][1]=1
zero=[[0]*4 for _ in range(4)]
assert mm(D,D)==zero and mm(R,R)==zero
assert mm(D,R)==[[-x for x in row] for row in mm(R,D)]
R_ordinary=[[0]*4 for _ in range(4)];R_ordinary[1][0]=1;R_ordinary[3][2]=1
assert mm(D,R_ordinary)!=[[-x for x in row] for row in mm(R_ordinary,D)]

print(json.dumps({'schema':'SeptemberFiniteControls-v1','phase':'PhaseGJ','passed':True,
 'cyclic_norm_cases':cyclic_cases,'finite_torsion_cases':torsion_cases,
 'oriented_period_telescope_cases':period_cases,'radial_curvature_cases':radial_cases,
 'quadratic_winding_cases':quadratic_cases,'signed_dual_number_matrix':True,
 'normalization_sign_separator':True,'automatic_promotions':0,'native_checker_calls':0,
 'scope':'Finite norm/rank, torsion, period, radial derivative and sign identities only; no group theorem, Liouville, classification or categorical equivalence certified.'},indent=2))
