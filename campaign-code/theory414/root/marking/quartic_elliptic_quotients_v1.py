"""New explicit elliptic quotients, without an uncomputed period identification."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
R=PolynomialRing(QQ,['x','w','alpha']);x,w,alpha=R.gens();rows=[]
for d in [1,3]:
    Q=(x*x-1)*(x*x-4)-d*d*alpha*w*x-d*d*alpha*alpha*w*w
    Y=d*(2*alpha*w+x)
    f=4*x**4+(d*d-20)*x*x+16
    assert Y*Y-f==-4*Q
    T=PolynomialRing(QQ,'x');X=T.gen();ff=4*X**4+(d*d-20)*X*X+16
    assert gcd(ff,ff.derivative())==1
    # Binary-quartic invariant convention checked on y²=x⁴+1 (j=1728).
    I=(d*d-20)**2+12*4*16
    J=72*4*(d*d-20)*16-2*(d*d-20)**3
    j=QQ(1728)*4*I**3/(4*I**3-J**2)
    rows.append(dict(d=d,elliptic_quartic=str(ff),quartic_discriminant=str(ff.discriminant()),
        map=dict(x='t/z',Y='d*(2*alpha*u^2+t*z)/z^2'),degree=2,
        branch_points=4,quotient_genus=1,binary_quartic_invariants=dict(I=I,J=J),j_invariant=str(j)))
out=dict(schema='Theory414QuarticEllipticQuotients-v1',status='PASS',automatic_promotions=0,
    rows=rows,source='Internal consequence of the newly proved smooth tau quartics.',
    remaining='Actual integral period/pullback and polarized comparison with the separately marked compiler elliptic factors; no identification by genus or j alone.')
(D/'quartic-elliptic-quotients-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(rows))
