"""An explicit geometric family for the two anti-conic orbits."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
F=FunctionField(QQ,'r');r=F.gen();R=PolynomialRing(F,'b');b=R.gen()
lam=r*r+1/(r*r);L=lam-2
f=b**4-8*b**3+(6*lam+12)*b*b-(8*lam+16)*b-3*lam*lam+4*lam+20
assert f.is_irreducible()
K=F.extension(f,'b');bb=K.gen();rr=K(r)
ee=(bb**3-6*bb*bb+(6+3*K(lam))*bb-8)/(2*K(lam-2))
assert ee*ee+2*ee-3*bb*bb-3==0
den=2*ee-3*bb; gg2=rr**5/den
assert den!=0
P=PolynomialRing(K,['x','c','g']);x,c,g=P.gens()
AA=c*(x*x+bb*x+1);BB=g*(x**3+ee*x*x+ee*x+1)
J=P.ideal([c**3-gg2,g*g-gg2])
identity=BB*BB-AA**3-rr**5*(x**5-K(lam)*x**3+x)
remainder=P(0)
for powers,coef in identity.dict().items():
 px,pc,pg=powers
 remainder+=coef*x**px*c**(pc%3)*g**(pg%2)*gg2**(pc//3+pg//2)
assert remainder==0
disc=f.discriminant();assert disc==-110592/r**12*(r-1)**8*(r+1)**8*(r*r+1)**4
normden=(2*(b**3-6*b*b+(6+3*lam)*b-8)/(2*(lam-2))-3*b).resultant(f)
assert normden==-27/r**4*(r-1)**4*(r+1)**4
# Cubic resolvent of depressed quartic. This identifies the actual cover input.
Z=PolynomialRing(F,'z');z=Z.gen()
res=z**3-6*L*z*z+12*L*L*z-72*L**3-256*L*L
assert res==(z-2*L)**3-64*L*L*(L+4)
assert L*L*(L+4)==(r*r-1)**4*(r*r+1)**2/r**6
conic_disc_norm=(b*b-4).resultant(f)
def pin(p):
 p=Path(p);v=p.read_bytes();return dict(path=str(p),bytes=len(v),sha256=sha256(v).hexdigest())
o=dict(schema='Theory416AntiConicGeometricFamily-v2',status='EXACT_FAMILY_IDENTITY',automatic_promotions=0,
 receiver='V²+u⁶=t*z*(t²-z²)*(t²-a²*z²), r^4=a²',
 pins=[pin(__file__),pin(D/'anti-conic-family-source-question-v1.json'),pin('../poly-assist/sources/arxiv/2609.33491/source/sections/monodromy.tex')],
 parameter_cover=dict(r_relation='r^4=a²',lambda_formula='r²+r^(-2)',quartic=str(f),e_formula='(b³−6b²+(6+3lambda)b−8)/(2(lambda−2))',c_and_g='c³=g²=r⁵/(2e−3b)'),
 conic='u²+c*((t/r)²+b*(t/r)*z+z²)',sheet='V−g*((t/r)³+e*(t/r)²*z+e*(t/r)*z²+z³)',
 identity='B²−A³=t*z*(t²-z²)*(t²-a²*z²)',identity_verified_exactly=True,
 quartic_irreducible_over_Qr=True,quartic_discriminant_factorization=str(disc.factor()),radicand_denominator_norm=str(normden.factor()),
 cubic_resolvent=str(res),resolvent_identity='(z−2L)^3=64 L²(L+4), L=lambda−2',
 comparison_with_tau_cover='On r²=a, a cube root of L²(L+4) is s_plus^4*s_minus^2/a with s_plus³=a−1,s_minus³=a+1. This is an actual common cubic resolvent operand; it does not identify all square/Kummer extensions.',
 conic_degeneracy_norm=str(conic_disc_norm.factor()),
 guards=['Only the named smooth parameter locus with nonzero denominators is asserted.','Extra zeros of the conic discriminant can occur at smooth K3 fibers; retain entire divisor on continuation.','No complete96 label matching or full NS monodromy is inferred before certified continuation.','Square quartic discriminant excludes importing the source genericS4 theorem over complex constants.','Family equations and source Kummer transfer are written/exact computational authority, not Lean or native composition.'])
(D/'anti-conic-family-v2.json').write_text(json.dumps(o,indent=2)+'\n')
print('PASS exact family, quartic/resolvent and norm identities',flush=True)
