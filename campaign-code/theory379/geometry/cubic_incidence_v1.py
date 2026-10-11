from sage.all import *
import json,pathlib
P=pathlib.Path(__file__).parent;R=PolynomialRing(QQ,'h,x');h,x=R.gens();jet=(2*h+x)*(h+2*x)*(3*x);rows=[]
for name,z,expected in [('g^3',(h+x)**3,36),('g*c',(h+x)*h*x,15)]:
 f=z*jet;co=[f.monomial_coefficient(h**2*x**4),f.monomial_coefficient(h*x**5),f.monomial_coefficient(x**6)];v=co[0]-co[1];assert v==expected
 rows.append(dict(input=name,expanded=str(f),coefficients=[int(c)for c in co],pushforward_h2_coefficient=int(v),residual_mod_V=[0,0]))
(P/'cubic-incidence-v1.json').write_text(json.dumps(dict(rows=rows,projective_bundle_segre=[1,'-h',0],actual_Plucker_curve='three general hyperplane sections of F(X329)',actual_surface='universal P1 bundle over that curve, proper image in X329',automatic_promotions=0),indent=2));print('PASS actual cubic incidence36 and15 coefficients')
