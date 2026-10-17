"""Universal exact flex certificate, distinct from the four QQbar probes."""
from pathlib import Path
import json
from sage.all import *
D=Path(__file__).resolve().parent
R=PolynomialRing(QQ,names=('c2','c1','b','d','e','x'),order='degrevlex')
c2,c1,b,d,e,x=R.gens()
I=R.ideal(d*d-3*b+c2,2*d*e-3*b*b+c1,e*e-b**3)
f=x**3+c2*x*x+c1*x;A=x+b;B=d*x+e
q=3*b**4-4*c2*b**3+6*c1*b*b-c1*c1
assert I.reduce(A**3-B**2-f)==0
assert I.reduce(q)==0
assert I.reduce(3*f-A*f.derivative(x)-B*(-d*x+2*d*b-3*e))==0
assert I.reduce(A**3-(B+1)**2-f)!=0
S=PolynomialRing(QQ,names=('c2','c1'));a2,a4=S.gens()
T=PolynomialRing(S,'b');z=T.gen()
quartic=3*z**4-4*a2*z**3+6*a4*z*z-a4*a4
disc=quartic.discriminant().factor()
K=S.fraction_field();E=EllipticCurve(K,[0,a2,0,a4,0])
psi3=E.division_polynomial(3)
assert T(psi3(-z))==quartic
# Special chart is algebraically forced, not inferred from sampled fibers.
J=R.ideal(I.gens()+[d]);assert J.reduce(c1-3*b*b)==0 and J.reduce(c2-3*b)==0
# Source specialization and its exceptional chart.
U=PolynomialRing(QQ,names=('h','g','r'));h,g,r=U.gens();F=U.fraction_field()
b0=F(4)*r/3;c20=-F(4)*h/g;c10=-F(8)/(3*g)
q0=3*b0**4-4*c20*b0**3+6*c10*b0*b0-c10*c10
sourceq=4*g*g*r**4+16*g*h*r**3-12*g*r*r-3
assert F(9*g*g)*q0==F(64)*sourceq/3
out=dict(schema='Theory431DGRUniversalFlexCertificate-v1',status='PASS',
 identities={'cubic':str(A**3-B**2-f),'primitive_differential':str(3*f-A*f.derivative(x)-B*(-d*x+2*d*b-3*e))},
 defining_relations=[str(v)for v in I.gens()],division_polynomial=str(quartic),quartic_discriminant=str(disc),
 is_elliptic_three_division_polynomial=True,source_scaling='9*g^2*q(b=4r/3)=(64/3)*(4g^2r^4+16ghr^3-12gr^2-3)',
 exceptional_chart={'d':'0','c2':'3b','c1':'3b^2','e^2':'b^3','source_condition':'g=-2h^2, h nonzero'},
 universal_span_argument='When d=0, its nonzero constant differential and any other nonzero-slope row span. Otherwise all four rows could be proportional only if (3b^2-4c2*b+3c1)/(2*(3b-c2)) were constant at all four distinct roots; a nonzero quadratic cannot vanish at four roots.',
 guards=['Smooth source requires g*(3h^2+2g)!=0.','Choose algebraic b,d,e satisfying the relations; do not replace algebraic choices by decimal displays.','The four choices modulo sign are classical nonzero3torsion pairs of the base elliptic curve. No external novelty claim.','Curve-level degree3 maps and a Prym isogeny consequence do not supply its degree, polarized marking, original surface coordinates or original98mark.'],automatic_promotions=0)
(D/'dgr-flex-universal-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(out['status'],out['quartic_discriminant'])
