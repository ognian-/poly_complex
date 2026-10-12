"""Exact finite reductions of retained CM coset normalization and cohomological variance."""
import json

def mul(a,b,n):return ((a[0]*b[0]-a[1]*b[1])%n,(a[0]*b[1]+a[1]*b[0])%n)
def bar(a,n):return (a[0],-a[1]%n)
def inv(a,n):
 norm=(a[0]**2+a[1]**2)%n;v=pow(norm,-1,n);return (v*a[0]%n,-v*a[1]%n)
def act(a,s,v,n):return mul(a,bar(v,n) if s else v,n)
def co(a,s,v,n):return act(inv(bar(a,n),n),s,v,n)
def compose(a,s,b,t,n):return mul(a,bar(b,n) if s else b,n),(s+t)%2
rows=[];r=1
for depth in range(1,13):
 n=3**depth
 if depth>1:r=next(r+k*(n//3) for k in range(3) if ((r+k*(n//3))**2+2)%n==0)
 a=(r,1);assert mul(a,bar(a,n),n)==(n-1,0)
 for v in [(1,0),(0,1),(2,1),(4,7)]:
  v=tuple(x%n for x in v)
  assert act(a,1,act(a,1,v,n),n)==tuple(-x%n for x in v)
  assert co(a,1,co(a,1,v,n),n)==tuple(-x%n for x in v)
 count=0
 units=[(u%n,v%n) for u,v in [(1,0),(0,1),(1,1),(2,1),(4,3)] if (u*u+v*v)%3]
 for x in units:
  for s in [0,1]:
   for y in units:
    for t in [0,1]:
     z,w=compose(x,s,y,t,n)
     for v in [(1,0),(0,1),(1,2)]:assert co(x,s,co(y,t,v,n),n)==co(z,w,v,n);count+=1
 # Untwisted Tate scalar on H1 fails, as does declaring the coset an involution.
 hostile_coset=act((1,0),1,act((1,0),1,(1,0),n),n)!=(n-1,0)
 hostile_inverse=co((1,1),0,(1,0),n)!=act((1,1),0,(1,0),n)
 assert hostile_coset and hostile_inverse
 rows.append(dict(depth=depth,modulus=n,root_minus_two=r,a=[r,1],normalizer_determinant=1,cocycle_checks=count,coset_square='-identity',hostiles_rejected=2))
print(json.dumps(dict(status='PASS',schema='Theory385ActualCMNormalizerFiniteControls-v1',rows=rows,automatic_promotions=0,authority='Finite3-adic reductions of the written actual-Tate normalization; no algorithm for arbitrary Galois elements or period coordinates.'),indent=2,sort_keys=True))
