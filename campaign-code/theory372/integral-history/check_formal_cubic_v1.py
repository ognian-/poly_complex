from pathlib import Path
from math import comb
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
N=129

def inverse_coeffs(D,A,mod=None):
 if mod:
  inv=pow(D,-1,mod);norm=lambda n:n%mod
 else:
  assert D in(-1,1);inv=D;norm=lambda n:n
 h=[0]*(N+1)
 for n in range(1,N+1):
  cubic=sum(h[i]*h[j]*h[n-i-j]for i in range(1,n)for j in range(1,n-i))
  h[n]=norm(inv*((1 if n==1 else 0)-A*cubic))
 return h

def compose_both(h,D,A,mod=None):
 norm=(lambda n:n%mod)if mod else(lambda n:n)
 forward=[norm(D*h[n]+A*sum(h[i]*h[j]*h[n-i-j]for i in range(1,n)for j in range(1,n-i)))for n in range(N+1)]
 backward=[norm(sum(h[n-2*j]*comb(n-2*j,j)*D**(n-3*j)*A**j for j in range(n//3+1)))for n in range(N+1)]
 target=[0,1]+[0]*(N-1);assert forward==target and backward==target
 return forward,backward
rows=[]
for D,A,mod in [(1,1,None),(1,1,2),(1,1,3),(5,2,6),(2,3,5)]:
 h=inverse_coeffs(D,A,mod);compose_both(h,D,A,mod);rows.append(dict(D=D,A=A,coefficient_ring='Z'if mod is None else'Z/'+str(mod)+'Z',truncation_degree=N,coefficients=h,composition_both_exact=True))
h3=rows[2]['coefficients'];expected=[0]*(N+1);k=0
while 3**k<=N:expected[3**k]=(-1)**k%3;k+=1
assert h3==expected
assert [(n*h3[n])%3 for n in range(1,N+1)]==[1]+[0]*(N-1)
# F9=F3[i]/(i²+1): (a+bi)^3=a-bi. Thus G(z)=z+z³=2a.
field=[(a,b)for a in range(3)for b in range(3)]
image={(a,b):((2*a)%3,0)for a,b in field};kernel=[z for z,value in image.items()if value==(0,0)];assert kernel==[(0,0),(0,1),(0,2)]
assert len(set(image.values()))==3 and all(sum(value==t for value in image.values())==3 for t in set(image.values()))
# Integer linear jet nonunit cannot be inverted over Z: coefficient-one equation2h1=1.
nonunit_hostile=dict(ring='Z',D=2,linear_coefficient_equation='2*h1=1',integer_solution=False,FracQ_formal_inverse=True)
lean=O/'cubic-formal-lean-output-v3.txt';txt=lean.read_text();assert 'error:' not in txt and 'sorryAx' not in txt and 'cubic_inverse_right' in txt
out=dict(schema='Theory372ArbitraryRingFormalCubicInverse-v1',status='PASS',automatic_promotions=0,coefficient_theorem='For ANY commutative ring R, D in R units and A in R, the zero-constant formal series P=D X+A X³ has a unique two-sided substitution inverse H. Recursive h_n=D^-1(delta_n1−A Σ_{i+j+k=n;i,j,k≥1}h_i h_j h_k). Every summand index<n, so no division by n,2,or3 occurs.',characteristic_guards='No characteristic exclusion for this FORMAL coefficient theorem; analytic/real-expLog/native realization remains separate.',rows=rows,char3_whole_series='H=Σ_{k≥0}(-1)^k X^(3^k) over every F3-algebra; Frobenius makes H+H³=X, and H(X+X³)=X by coefficient telescoping.',char3_derivative='H′=1, yet H≠X; derivative-only/low-jet Fold forgets nonzeroFrobenius tails.',char3_polynomial_not_invertible='X+X³ has degree3; composition with any nonconstant polynomial Q overF3 hasdegree3degQ, hence cannot equalX. A unit Jacobian/jet gives a formal inverse but not a polynomial inverse.',finite_extension_hostile=dict(field='F9=F3[i]/(i²+1)',map='z↦z+z³',Jacobian='1',kernel=kernel,image=list(sorted(set(image.values()))),all_fibres_size=3,base_F3_points='z↦2z is bijective on3base points; extensionfield exposes degree3 finiteetale cover',ArtinSchreier_comparison='G(iz)=−i(z³−z)'),nonunit_hostile=nonunit_hostile,Lean_boundary='ArbitraryCommRing two-sidedPowerSeries substitution inverse withunitlinearcoefficient, including actualZMod2,ZMod3,ZMod6 examples; explicitcoefficients/F9/analyticidentities are written+exactcomputed,not includedinLeanfile.',source_guards='2609.16580 inverse-descent lemma additionally requires domain, actual genericPOLYNOMIALinverse; thatsourceguardisnotremoved byformalexistence.',full_parent_closed=False,native_receiver_cast=False)
(O/'formal-cubic-all-characteristics-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status='PASS',truncation=N,rings=5,char3_kernel=kernel)))
