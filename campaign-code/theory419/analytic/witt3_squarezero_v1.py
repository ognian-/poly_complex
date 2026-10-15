"""Universal integral Witt polynomials before reducing on the actual singular receiver."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
Z=PolynomialRing(ZZ,names=('a0','a1','a2','b0','b1','b2'));aa=list(Z.gens()[:3]);bb=list(Z.gens()[3:]);p=3

def ghost(v,n):return sum(p**i*v[i]**(p**(n-i))for i in range(n+1))
def universal(op):
 out=[]
 for n in range(3):
  v=ghost(aa,n)+ghost(bb,n)if op=='add'else ghost(aa,n)*ghost(bb,n)
  v-=sum(p**i*out[i]**(p**(n-i))for i in range(n))
  assert all(c%p**n==0 for c in v.coefficients());out.append(Z(v/p**n))
 return out
adds=universal('add');muls=universal('mul')
P=PolynomialRing(GF(3),names=('t','e'));t,e=P.gens();B=PolynomialRing(GF(3),names=('t','d'));tt,d=B.gens()
def tr(f):return P(sum(c*t**ex[0]*e**ex[1]for ex,c in P(f).dict().items()if ex[1]<10))
def tb(f):return B(sum(c*tt**ex[0]*d**ex[1]for ex,c in B(f).dict().items()if ex[1]<27))
def evaluate(polys,a,b,ring,red):return tuple(red(ring(f(*(list(a)+list(b)))))for f in polys)
def add(a,b):return evaluate(adds,a,b,P,tr)
def mul(a,b):return evaluate(muls,a,b,P,tr)
def image(a):return tuple(tb(B(z(tt,d**3)))for z in a)
vals=[(t+e,t*t+e**8,e**9),(1+t*e,e**9,t+1),(t**4*e**9,t**7*e**9,t**11*e**9),(e**8+t,e+t**5,1+e),(e**9,0,0),(0,e**9,0),(0,0,e**9)]
vals=[tuple(map(P,v))for v in vals];checks=0
for a in vals:
 for b in vals:
  for polys,fn in [(adds,add),(muls,mul)]:
   assert image(fn(a,b))==evaluate(polys,image(a),image(b),B,tb);checks+=1
I=(t*e**9,(t*t+1)*e**9,t**7*e**9);J=(e**9,t**4*e**9,(t+1)*e**9)
assert add(I,J)==tuple(tr(x+y)for x,y in zip(I,J));assert mul(I,J)==(0,0,0)
scalar=(t+e,1+t*t,e+t**3)
prod=mul(scalar,I);formula=tuple(tr(scalar[0]**(3**j)*I[j])for j in range(3));assert prod==formula
assert tuple(tr(x**3)for x in I[:2])==(0,0)
assert (0,I[0],I[1])!=tuple(tr(t*z)for z in (0,e**9,e**9))
# Exact length3 Teichmuller coefficient action detects the second new twist.
z=(P(0),P(0),e**9);tz=mul((t,P(0),P(0)),z);assert tz==(0,0,t**9*e**9)and tz!=(0,0,t*e**9)
controls=[]
for j in range(10):
 for k in range(3):
  a=[P(0)]*3;a[k]=e**j;controls.append(dict(exponent=j,coordinate=k,killed=image(a)==(0,0,0)))
assert sum(q['killed']for q in controls)==3
out=dict(schema='Theory419Witt3SquareZero-v1',status='PASS',receiver='W3(F3[t,e]/e10) -> W3(F3[t,d]/d27), e maps d3 and t untruncated',universal_integral_addition=[str(z)for z in adds],universal_integral_multiplication=[str(z)for z in muls],ring_map_checks=checks,kernel_basis_controls=controls,coefficient_kernel='I^3 with I=(e9), addition coordinatewise and kernel product zero',general_scalar_action='x*y=(x0*y0,x0^3*y1,x0^9*y2) for y in I^3; higher x coordinates act trivially',F='coordinatewise cube into length2, hence zero on kernel',R='drop last coordinate',V='insert zero first coordinate from length2',hostile='[t] V^2(e9)=V^2(t^9 e9), not V^2(t e9)',source='Hesselholt Witt ghost polynomial construction and V,F naturality; actual singular adaptation implemented',remaining=['positive degree de Rham-Witt differential and full F,V,R,d quotient closure','PD/Nygaard and solid comparison','original AS3 integral crystal and deck marking comparison'],automatic_promotions=0,native_composable=False)
(D/'witt3-squarezero-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS98 ring map checks and length3 coefficient kernel')
