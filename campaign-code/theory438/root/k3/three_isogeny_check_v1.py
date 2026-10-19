from pathlib import Path
import json
import sympy as S
a,x,y,X,Y=S.symbols('a x y X Y');D=a*a-1
rhs=x**3+9*x*x-24*x/D+16/D**2
f=x-48/(D*x)+64/(D**2*x*x);g=S.diff(f,x)
target=X**3+9*X*X+216*X/D+(1728*a*a-2160)/D**2
assert S.cancel(rhs*g*g-target.subs(X,f))==0
# s²=-3: square of target y/(3s) is -Y²/27.
xminus=-(f+12)/3
minus=xminus**3+9*xminus*xminus+24*a*a*xminus/D+16*a**4/D**2
assert S.cancel(-rhs*g*g/27-minus)==0
assert S.cancel(S.diff(xminus,x)/g)==-S.Rational(1,3)
numer,denom=S.cancel(f).as_numer_denom();assert S.degree(numer,x)==3 and S.degree(denom,x)==2
assert S.gcd(S.Poly(numer,x),S.Poly(denom,x)).degree()==0
# Independent chord-law x coordinate sum, reduced using y²=rhs.
chord=((y-4/D)/x)**2-9-x+((y+4/D)/x)**2-9-x+x
assert S.cancel(S.expand(chord).subs(y*y,rhs)-f)==0
zeta=S.exp(2*S.pi*S.I/3)
# Use exact Eisenstein reduction for the differential trace coefficient.
z=S.symbols('z');assert S.rem((z*z-z)**2+3,z*z+z+1,z)==0
out=dict(schema='Theory438ThreeIsogenyExactCheck-v1',status='PASS',a_guard='a!=0,+1,-1',degree=3,
 plus_kernel=[['0','4/(a²−1)'],['0','−4/(a²−1)'],'O'],x_normalized=str(f),y_multiplier=str(g),
 quotient_equation=str(target),minus_x=str(xminus),minus_y='y*g(x)/(3*sqrt(-3))',
 differential_multiplier='-sqrt(-3)',jacobian_correspondence_kernel_identification='written trace and derivative argument',
 actual_abelian_gluing_identification=False,automatic_promotions=0)
(Path(__file__).parent/'three-isogeny-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS literal degree3 isogeny, exact minus-model map, chord law and differential')
