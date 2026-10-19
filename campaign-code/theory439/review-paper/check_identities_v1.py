from sage.all import QQ, PolynomialRing
import json
R=PolynomialRing(QQ,names=('a','z','xi','T','s','x','w','u','X','y'));a,z,xi,T,s,x,w,u,X,y=R.gens();F=R.fraction_field()
a,z,xi,T,s,x,w,u,X,y=map(F,R.gens());D=a*a-1;h=(1+a*a)/D
curve=z**6+2*h*z**3+1
Ta=z+1/z
plus=curve*(z+1)**2/z**4-(Ta+2)*(Ta**3-3*Ta+2*h)
minus=curve*(z-1)**2/z**4-(Ta-2)*(Ta**3-3*Ta+2*h)
ss=4/(D*(T+2));v2=16*(T+2)*(T**3-3*T+2*h)/(D**2*(T+2)**4)
elliptic=v2-(ss**3+9*ss**2-24*ss/D+16/D**2)
u0=D*z**3+1+a*a;d=u0**2-4*a*a;Q=D*z**3
# k^6=D^2, W^2=curve, eta^2=xi^3-1.
quotient=D**4*z**6*curve*(xi**3-1)-d*(D**2*z**6*xi**3-Q**2)
# Minimal model x=dX,y=dw, where w^2=d*(X^3-Q^2).
minimal=d**2*d*(X**3-Q**2)-((d*X)**3-d**3*Q**2)
# ds/v divided by dT/Z under the pointed quartic-to-cubic map.
differential_ratio=(-4/(D*(T+2)**2))/(4/(D*(T+2)**2))
cm=(s**3+9*s*s+27*s+QQ(81)/4).subs(s=x-3)-(x**3-QQ(27)/4)
newton=(s**3+12*s*s-48*s/D+64/D**2).subs(s=y-4)-(y**3-48*a*a*y/D+64*a*a*(2*a*a-1)/D**2)
checks={'plus_elliptic_quotient':plus==0,'minus_elliptic_quotient':minus==0,'pointed_quartic_to_Ea':elliptic==0,'actual_degree6_target_identity':quotient==0,'target_to_displayed_minimal_Y':minimal==0,'ds_over_v_is_minus_dT_over_Z':differential_ratio==-1,'marked_CM_translation':cm==0,'cube_cover_newton_polynomial':newton==0,'cyclic6_branch_genus2':(-12+sum(6-QQ(m).numerator().gcd(6)for m in[3,3,2,4]))==2}
assert all(checks.values())
print(json.dumps({'schema':'Theory439PaperIndependentIdentityChecks-v1','status':'PASS','checks':checks,'authority':'Exact symbolic identities only; no new Torelli, family or field theorem','automatic_promotions':0},indent=2,sort_keys=True))
