"""Replay displayed algebraic witnesses and independently recover marked 4A."""
from sage.all import *
from pathlib import Path
import json, hashlib
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
cp=ROOT/'campaign-code/theory436/octic/linkage-scroll-certificate-v1.json'
d=json.load(open(cp));QQx=PolynomialRing(QQ,'x');L=NumberField(QQx(d['field_polynomial']),'a')
R=PolynomialRing(L,6,'x');x=R.gens();T=R(d['coordinate_product']);q=list(map(R,d['unsaturated_Q']))
count=0
for row in d['saturation_memberships']:
    assert T**row['coordinate_product_power']*R(row['generator'])==sum(R(a)*b for a,b in zip(row['multipliers'],q))
    count+=1
for row in d['exact_ideal_equalities']:
    left=list(map(R,row['left_generators']));right=list(map(R,row['right_generators']))
    for f,lifts in zip(left,row['left_in_right_lifts']):
        assert f==sum(R(a)*b for a,b in zip(lifts,right));count+=1
    for f,lifts in zip(right,row['right_in_left_lifts']):
        assert f==sum(R(a)*b for a,b in zip(lifts,left));count+=1

# Target primality has a direct Segre-Veronese proof, independent of is_prime.
Y=PolynomialRing(QQ,6,'y');y=Y.gens();target=Y.ideal(list(map(Y,d['scroll']['target_ideal']['generators'])))
P=PolynomialRing(QQ,names=('lam','mu','p','q'));lam,mu,p,q=P.gens()
conic=[2*p*q,p*p-q*q,p*p+q*q]
phi=Y.hom([lam*v for v in conic]+[mu*v for v in conic],P)
assert all(phi(g)==0 for g in target.gens())
hs=target.hilbert_series();h=hs.parent().gen()
assert hs==(1+3*h)/(1-h)**3
# Image degree n piece = H0(P1 x P1,O(n,2n)), dimension (n+1)(2n+1).
# Equality of Hilbert series proves the displayed ideal is exactly the prime kernel.

# Source-standard Omega picks up -1 under swapping x1/x3; inherited Omega
# is -Omega_standard. These cancel, so old-frame polynomial is Q(sigma x).
z=L(d['zeta8']);c=L(d['c']);sqrt2=L(d['sqrt2']);ii=z*z
assert z**4==-1 and c*c==z+z**3 and sqrt2**2==2
x0,x1,x2,x3,x4,x5=x
Q=-2048*sqrt2*(x0**4-x1**4)*(x3**4-x4**4)*x2*x5*(x2**4*x5**4-2*x0*x0*x1*x1*x3*x3*x4*x4)
sigma=R.hom([x0,x3,x2,x1,x4,x5],R)
assert sigma(x0**8+x1**8-x2**8+x3**8+x4**8-x5**8)==x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
projected={}
ann={tuple(n*a%8 for a in (-1,-1,2,2)) for n in (1,3,5,7)}
for ex,co in sigma(Q).dict().items():
    if tuple((ex[j]+1)%8 for j in (3,4,2,5)) in ann:projected[ex]=co
projected=R(projected)
alphas=[[1,1,6,5,5,6],[3,3,2,7,7,2],[5,5,6,1,1,6],[7,7,2,3,3,2]]
m=[prod(xx**(a-1) for xx,a in zip(x,alpha)) for alpha in alphas]
PA=2048*c*c*ii*(m[0]+m[2])-4096*c*c*ii*(m[1]+m[3])
assert projected==PA # A has inherited-frame residue polynomial PA/4.
assert -projected!=PA # wrong permutation volume sign genuinely fails.
square=-16*(projected*projected).monomial_coefficient(prod(xx**6 for xx in x))/8**7
assert square==512
out={'schema':'Theory436IndependentDisplayedCertificateReview-v1','status':'PASS','automatic_promotions':0,
    'exact_polynomial_lifts_verified':count,'target_prime_kernel_independently_identified':'Segre-Veronese P1 x P1 via O(1,2)',
    'target_Hilbert_series':str(hs),'marked_comparison':'e sigma^*([S]-16h^2)=4A',
    'marked_square':512,'wrong_volume_sign_rejected':True,
    'certificate_sha256':hashlib.sha256(cp.read_bytes()).hexdigest()}
with (HERE/'independent-certificates-output-v1.json').open('x') as f:json.dump(out,f,indent=2);f.write('\n')
print(json.dumps(out,indent=2))
