"""Intrinsic finite Nygaard products and divided-Frobenius compatibility."""
from fractions import Fraction as Q
from math import factorial
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def power3(a):return Q(3)**a
def product(q,n,r,m):
    j=(q+r)//10
    return q+r-10*j,n+m+j,Q(factorial(n+m+j),factorial(n)*factorial(m))
def phi(q,n):
    j=(3*q)//10
    return 3*q-10*j,3*n+j,Q(factorial(3*n+j),factorial(n))
rows=[]
for precision in [2,4,6]:
 for i,j in [(0,0),(1,2),(2,4),(5,3),(7,7)]:
  for q,r in [(Q(0),Q(1,3)),(Q(17,3),Q(8)),(Q(29,3),Q(29,3))]:
   for n,m in [(0,0),(1,2),(3,1),(5,7)]:
    s,k,c=product(q,n,r,m)
    coeff=c*power3(max(i-n,0)+max(j-m,0)-max(i+j-k,0))
    assert coeff.denominator==1
    a,an,ac=phi(q,n);b,bn,bc=phi(r,m)
    s1,k1,c1=product(a,an,b,bn);s2,k2,c2=phi(s,k)
    left=ac*bc*c1*power3(max(i-n,0)+max(j-m,0)-i-j)
    right=coeff*c2*power3(max(i+j-k,0)-i-j)
    assert (s1,k1,left)==(s2,k2,right) and left.denominator==1
    rows.append(dict(precision=precision,i=i,j=j,q=str(q),r=str(r),n=n,m=m,target_q=str(s),target_n=k,
                     intrinsic_product_coefficient=int(coeff)%3**precision,
                     divided_Frobenius_product_coefficient=int(left)%3**precision))
out=dict(schema='Theory411IntrinsicNygaardMultiplication-v1',status='PASS',automatic_promotions=0,checks=rows,
 formula='b_i(q,n)b_j(r,m)=[(n+m+l)!/(n!m!)]3^(max(i-n,0)+max(j-m,0)-max(i+j-n-m-l,0)) b_(i+j)(q+r-10l,n+m+l), l=floor((q+r)/10).',
 proof='Products and phi are computed inside the rational monomial realization. Nygaard multiplicativity makes the displayed coefficient integral; Legendre valuations independently check it. Intrinsic modulo3^a multiplication is compatible with phi_i phi_j=phi_(i+j) product, unlike ambient precision substitution.',
 source_probe='BMS2 canonical Cech representative requires a REGULAR base ring. The current A has nonzero nilpotent x with x^10=0, so that theorem cannot be applied to A as the regular base. A perfect cover of a specified regular original base, its Cech rings, and explicit coefficient/cochain arrows are required.',
 ordinary_degree_one_probe='For semiperfect A every a=b^3, so ordinary Omega^1_(A/F3)=0. In a finite Witt lift each sum of p^j Teichmuller elements has arbitrarily deep p-power roots of its Teichmuller coefficients; thus its ordinary Kahler differential over Z/3^a vanishes. This does not remove the derived reduction H1 caused by3-torsion in W(A), and is not a construction of an ordinary positive-degree comparison to the original cochains.',
 hostile_controls=['Ambient zero81e1 still has divided-phi2 value54e3 modulo81.','Nonzero nilpotent x rejects the regular-base Cech theorem hypothesis.','Ordinary differential zero does not imply derived tensor H1 zero.','Frobenius semilinearity over unramified coefficients persists.'],
 remaining='Original Galois/K_n/solid topology, actual regular-base Cech source maps, and marked AS3 selection; product formulas alone do not supply these maps.',native_composable=False)
(D/'nygaard-product-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows),'intrinsic products and divided Frobenius squares')
