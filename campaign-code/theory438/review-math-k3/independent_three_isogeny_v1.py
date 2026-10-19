"""Fresh generic reconstruction from the chord law and differential trace."""
from pathlib import Path
from hashlib import sha256
import json
import sympy as S
P=Path(__file__).resolve().parent;R=P.parents[2]
a,x,y,X,Z,q,zeta=S.symbols('a x y X Z q zeta');D=a*a-1;h=(a*a+1)/D
plus=x**3+9*x*x-24*x/D+16/D**2
chord_plus=((y-4/D)/x)**2-9-x
chord_minus=((y+4/D)/x)**2-9-x
f=S.cancel(S.expand(x+chord_plus+chord_minus).subs(y*y,plus))
g=S.diff(f,x)
target=X**3+9*X*X+216*X/D+(1728*a*a-2160)/D**2
assert S.cancel(plus*g*g-target.subs(X,f))==0
assert S.cancel(f-(x-48/(D*x)+64/(D*D*x*x)))==0

# Reconstruct the minus Weierstrass model from its actual quartic, not its j.
quartic=(q-2)*(q**3-3*q+2*h)
reciprocal=S.cancel(Z**4*quartic.subs(q,2+1/Z))
scale=4*a*a/D
minus=X**3+9*X*X+24*a*a*X/D+16*a**4/D**2
assert S.cancel(scale**2*reciprocal.subs(Z,X/scale)-minus)==0
assert S.cancel(S.diff(2+1/Z,Z)*Z**2)==-1
isox=-(X+12)/3
assert S.cancel(-target/27-minus.subs(X,isox))==0
betax=-(f+12)/3
assert S.cancel(S.diff(betax,x)/g)==-S.Rational(1,3)

# No exceptional allowed parameter cancels f's denominator or singularizes
# either curve: the discriminants have only the stated excluded factors.
disc_plus=S.factor(S.discriminant(plus,x))
disc_minus=S.factor(S.discriminant(minus,X))
disc_target=S.factor(S.discriminant(target,X))
assert S.cancel(disc_plus*D**4/a**2)==-6912
assert S.cancel(disc_minus*D**4/a**6)==-6912
assert S.cancel(disc_target*D**4/a**6)==-5038848
n,d=S.cancel(f).as_numer_denom()
assert S.degree(n,x)==3 and S.degree(d,x)==2
assert S.factor(n.subs(x,0))==64
assert S.factor((-3*x+4/D)**2-plus)==-x**3

# Formal trace on e0=dz/W,e1=z dz/W, reduced in the Eisenstein field.
kap=S.Matrix([[0,-1],[-1,0]])
tau=S.diag(zeta,zeta*zeta)
ep=S.Matrix([-1,1]);em=S.Matrix([1,1]);ss=zeta-zeta*zeta
trace=(S.eye(2)+kap)*tau*em
assert trace==-ss*ep
assert S.rem(ss**2+3,zeta*zeta+zeta+1,zeta)==0
assert (S.eye(2)+kap)*S.diag(zeta*zeta,zeta)*em==ss*ep

# Hostile formula changes fail generic curve/differential identities.
assert S.cancel(-plus*g*g/27-minus.subs(X,-(f+11)/3))!=0
assert S.cancel(plus*g*g/9-minus.subs(X,betax))!=0
assert S.cancel(plus*g*g-target.subs(X,x-48/(D*x)))!=0

out=dict(schema='Theory438FreshThreeIsogenyReview-v1',status='PASS',automatic_promotions=0,
 checks=['chord-law reconstruction of f','actual codomain equation','minus quartic reciprocal and scale','actual codomain-to-minus isomorphism','beta differential','noncancellation and smoothness for every allowed a','exact3 flex','Jacobian trace including tau orientation'],
 discriminants=dict(plus=str(disc_plus),quotient=str(disc_target),minus=str(disc_minus)),
 minus_quartic_conversion=dict(Z='1/(x_quartic-2)',H='y_quartic/(x_quartic-2)^2',x_minus='(4a²/D)Z',y_minus='(4a²/D)H',differential='dx_minus/y_minus=-dx_quartic/y_quartic'),
 hostile_controls=['wrong translation12->11 fails','omitting sqrt(-3) fails','dropping double-pole term fails','tau inverse reverses derivative sign'],
 written_conclusion='alpha=beta as complex elliptic-curve homomorphisms because they have the same derivative; ker(alpha)=<P> on every permitted parameter',
 still_pending=['actual abelian gluing identification','old integral H1 marking','field descent of actual Kummer abelian carrier'])
(P/'independent-three-isogeny-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
