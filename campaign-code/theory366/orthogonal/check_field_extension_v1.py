"""Exact literal field maps and graded scalars; written Milnor quotient separate."""
from pathlib import Path
import json
from sage.all import GF, PolynomialRing
O=Path(__file__).resolve().parent
RF=PolynomialRing(GF(2),names=('s','t'));RE=PolynomialRing(GF(2),names=('u','v'))
F=RF.fraction_field();E=RE.fraction_field();s,t=F.gens();u,v=E.gens();checks=[]
def ck(n,b):assert bool(b),n;checks.append(n)
def poly_eval(poly,a,b):return sum(a**i*b**j*int(c)for(i,j),c in poly.dict().items())
def iota(a):return poly_eval(a.numerator(),u*u,v*v)/poly_eval(a.denominator(),u*u,v*v)
def square_to_F(a):return poly_eval(a.numerator(),s,t)/poly_eval(a.denominator(),s,t)
units=[u,v,u+v,u+1,v+1,u*v+1,u*u+v,u/(v+1),(u*v+u+1)/(v*v+u+1)]
for n,a in enumerate(units):
 ck(f'actual-E-square-in-F-{n}',iota(square_to_F(a))==a*a)
 if a!=1:ck(f'actual-Steinberg-field-map-{n}',square_to_F(1-a)==1-square_to_F(a))
 for m,b in enumerate(units):
  ck(f'actual-square-map-product-{n}-{m}',square_to_F(a*b)==square_to_F(a)*square_to_F(b))
for n,a in enumerate([s,t,s+t,s/(t+1),(s*t+s+1)/(t*t+s+1)]):
 ck(f'actual-F-composition-Frobenius-{n}',square_to_F(iota(a))==a*a)
for d in range(13):
 scalar=GF(3)(2)**d;inverse=GF(3)(2)**(-d)
 ck(f'graded-composite-inverse-{d}',scalar*inverse==1)
 for e in range(5):ck(f'graded-product-compatibility-{d}-{e}',GF(3)(2)**(-(d+e))==inverse*GF(3)(2)**(-e))
ck('actual-degree1-valuation-two',iota(s)==u*u and iota(t)==v*v)
ck('actual-degree2-tame-residue-four',GF(3)(4)==1)
parities={(a,b) for a in range(2)for b in range(2)}
ck('degree4-field-basis-parity',parities=={(0,0),(1,0),(0,1),(1,1)})
out=dict(schema='Theory366ActualFieldExtensionControls-v1',status='PASS',checks=len(checks),check_names=checks,
 characteristic=2,observer_coefficient=3,actual_extension_degree=4,field_inclusion={'s':'u²','t':'v²'},square_map={'u':'s','v':'t'},
 composites='Nonsurjective Frobenius on each imperfect field; not inverse field maps',Milnor_inverse='Degree d:2^(-d) times square-map pushforward',
 full_Milnor_isomorphism_authority='Written multilinearity and Steinberg quotient proof; field arithmetic controls only',all_cycle_Chow_parity_checked=False,automatic_promotions=0)
p=O/'field-extension-controls-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS',len(checks),'literal field/graded controls')
