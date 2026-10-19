"""Exact generic curve/cover equations and differentials; no abelian identification."""
from pathlib import Path
import json
import sympy as s
a,t,w,xi,eta,u,X,v,z,W,h,x,y,Z,H,xe,ye=s.symbols('a t w xi eta u X v z W h x y Z H xe ye')
b=1+a*a;D=a*a-1;C=w*w-((t**3+b)**2-4*a*a);E=eta*eta-xi**3+1
target=v*v-(u*u-4*a*a)*(X**3-(u-b)**2)
out=s.expand(target.subs({u:t**3+b,X:t*t*xi,v:t**3*w*eta}))
out=s.rem(out,E,eta);out=s.rem(out,C,w);assert s.expand(out)==0
sextic=(t**3+(a-1)**2)*(t**3+(a+1)**2)
disc=s.factor(s.discriminant(sextic,t));assert disc!=0
form=s.cancel((s.diff(t**3+b,t)*s.diff(t*t*xi,xi))/(t**3*w*eta));assert form==3*t/(w*eta)
quartics=[]
for eps in (1,-1):
 xx=z+1/z;yy=W*(z+eps)/z**2
 expr=s.together(yy**2-(xx+2*eps)*(xx**3-3*xx+2*h)).as_numer_denom()[0]
 assert s.rem(expr,W**2-z**6-2*h*z**3-1,W)==0
 differential=s.cancel(s.diff(xx,z)/yy);assert differential==(z-eps)/W
 p=s.Poly((x+2*eps)*(x**3-3*x+2*h),x);aa,bb,cc,dd,ee=p.all_coeffs()
 I=12*aa*ee-3*bb*dd+cc*cc;J=72*aa*cc*ee+9*bb*cc*dd-27*aa*dd*dd-27*bb*bb*ee-2*cc**3
 j=s.factor(6912*I**3/(4*I**3-J**2));ja=s.factor(j.subs(h,b/D))
 quartics.append(dict(sign=eps,j=str(ja),differential=str(differential)))
assert s.cancel(s.sympify(quartics[0]['j'])+27*(a*a-1)*(9*a*a-1)**3/(a*a))==0
# Reciprocal quartic coordinate and displayed Weierstrass scaling.
Q=(x+2)*(x**3-3*x+2*h)
recip=s.expand(Z**4*Q.subs(x,1/Z-2));assert s.expand(recip-(1-6*Z+9*Z**2+2*(h-1)*Z**3))==0
rhs=xe**3+9*xe**2-24*xe/D+16/D**2
assert s.cancel((16/D**2)*recip.subs({h:b/D,Z:D*xe/4})-rhs)==0
assert s.expand((-3*xe+4/D)**2-rhs)==-xe**3
packet=dict(schema='Theory438ExplicitDonorCoverCheck-v1',status='PASS',generic_parameter_guard='a!=0,+1,-1',
 genus2_sextic_discriminant=str(disc),product_cover_degree=6,form_pullback_coefficient=str(form),
 elliptic_quartics=quartics,plus_weierstrass_rhs=str(rhs),plus_point_of_order3=['0',str(4/D)],
 correspondence_degree3='written Jacobian push-pull argument; not proved by this finite script',
 abelian_gluing_identified_with_actual_Kummer=False,automatic_promotions=0)
(Path(__file__).parent/'donor-cover-output-v1.json').write_text(json.dumps(packet,indent=2)+'\n')
print('PASS generic cover, quartic, differential, j, and cyclic3 point identities')
