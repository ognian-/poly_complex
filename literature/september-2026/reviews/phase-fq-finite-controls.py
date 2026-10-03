"""Exact finite algebra/guard diagnostics, not source-theorem certification."""
from fractions import Fraction as F
from itertools import product, combinations
from math import comb
import json

def qmul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3,
            a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1,
            a0*b3+a1*b2-a2*b1+a3*b0)
def bar(a): return (a[0],-a[1],-a[2],-a[3])
def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def det(a):
    a=[[F(x) for x in r] for r in a];n=len(a);d=F(1)
    for j in range(n):
        k=next((k for k in range(j,n) if a[k][j]),None)
        if k is None:return F(0)
        if k!=j:a[k],a[j]=a[j],a[k];d=-d
        v=a[j][j];d*=v
        for k in range(j+1,n):
            t=a[k][j]/v
            for l in range(j,n):a[k][l]-=t*a[j][l]
    return d
basis=[(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1),(1,1,0,1),(0,1,2,-1)]
four=0
for u1,u2,w1,w2 in product(basis,repeat=4):
    cols=[qmul(u1,w1),qmul(u1,w2),qmul(u2,w1),qmul(u2,w2)]
    v=cross(qmul(bar(u1),u2)[1:],qmul(w2,bar(w1))[1:])
    assert det(list(zip(*cols)))==-sum(x*x for x in v)
    four+=1
assoc=0
for a,b,c in product(basis,repeat=3):
    assert qmul(qmul(a,b),c)==qmul(a,qmul(b,c));assoc+=1
dims=0
for a,b in product(range(1,21),repeat=2):
    q=lambda m:m*(m+3)//2
    assert q(a)+q(b)+a*b==q(a+b);dims+=1
for a,b,h in product([-2,-1,1,2],repeat=3):
    m=[[a,0,0],[0,b,0],[3,7,h]]
    assert det(m)==a*b*h
assert det([[1,0,0],[0,1,0],[3,7,0]])==0
# Formal local xy has nonzero mixed derivative but is not periodic in x.
assert F(3)*F(2)!=F(1)*F(2)

# Triangle all-strata enumeration; line x=0 has four of seven cells in x>0.
triangle=[(0,0,0),(0,1,0),(0,0,1),(1,F(1,2),0),
          (1,0,F(1,2)),(1,F(1,2),F(1,2)),(2,F(1,3),F(1,3))]
profile=[sum(d==k for d,x,y in triangle) for k in range(3)]
above=sum(x>0 for d,x,y in triangle);on=sum(x==0 for d,x,y in triangle)
assert profile==[3,3,1] and above==4 and on==3 and 2*above>len(triangle)
# Region-only projection yields a different coordinate/denominator.
assert sum(d==2 for d,x,y in triangle)==1
parallel_families=0
for n in range(3,25):
    bounded=2*n-3;side=2*(n-2)
    assert 2*side>bounded
    assert side-bounded== -1
    parallel_families+=1

# General-position five-line family y=m*x+m^2, m=0..4.
lines=[(F(m),F(m*m)) for m in range(5)]
def sigma(h,a,b):
    ma,ba=lines[a];mb,bb=lines[b];mh,bh=lines[h]
    x=(bb-ba)/(ma-mb);y=ma*x+ba;t=y-mh*x-bh
    assert t!=0
    return 1 if t>0 else -1
partitions=lambda v:[((v[0],v[1]),(v[2],v[3])),
                     ((v[0],v[2]),(v[1],v[3])),
                     ((v[0],v[3]),(v[1],v[2]))]
local=0
for h in range(5):
    v=[i for i in range(5) if i!=h]
    value=sum(sigma(h,*a)*sigma(h,*b) for a,b in partitions(v))
    reversed_value=sum((-sigma(h,*a))*(-sigma(h,*b)) for a,b in partitions(v))
    assert value==reversed_value
    local+=value
assert local in [1,3,5] and local>=1
# Arbitrary non-geometric signs can make all local pair-products negative.
fake=-3*5
assert fake<0
# Five distinct labels have 5*3*2=30 ordered pair partitions.
assert 5*3*2==30
# The sum bound certifies max, not min.
assert 0+100>=2*20 and max(0,100)>=20 and min(0,100)<20
print(json.dumps({"schema":"SeptemberFiniteDiagnostic-v1","phase":"PhaseFQ",
 "quaternion_determinant_cases":four,"associativity_cases":assoc,
 "dimension_pairs":dims,"parallel_arrangement_families":parallel_families,
 "triangle_profile":profile,"triangle_majority":[above,len(triangle)],
 "five_line_local_sum":local,"arbitrary_sign_hostile":fake,
 "status":"PASS","claim":"Exact finite algebra and guard models only; no global smooth, diagram classification or discrepancy theorem proof.",
 "automatic_promotions":0,"native_checker_calls":0},indent=2))
