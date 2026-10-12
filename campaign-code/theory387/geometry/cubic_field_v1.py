"""New number-field nonplane surface and algebraically closed diagonal plane ansatz."""
from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;t=time.time();D=json.load(open('theory329-scroll-receiver.json'))
R=PolynomialRing(QQ,'x',6);F=R(D['integral_cubic']);A=PolynomialRing(QQ,'a,b,c,u,v,w',order='lex');a,b,c,u,v,w=A.gens();Q=R.hom([u,v,w,a*u,b*v,c*w],A)(F)
co=[]
for i in range(4):
 for j in range(4-i):co.append(Q.coefficient({u:i,v:j,w:3-i-j}))
I=A.ideal(co);gb=I.groebner_basis();assert A(1)in gb
K=QuadraticField(2,'r');r=K.gen();S=PolynomialRing(K,'y',4);y=S.gens();G=R.hom([*y,r*y[0],r*y[1]],S)(F)
J=S.ideal([G.derivative(v)for v in y]);smooth=J.dimension()==0
assert smooth
out=dict(schema='Theory387CubicNumberField-v1',receiver='literal cubic329 polynomial',plane_ansatz='[u:v:w:a*u:b*v:c*w], a,b,c arbitrary over Qbar',plane_coefficient_equations=list(map(str,co)),groebner_basis=list(map(str,gb)),all_planes_in_this_new_algebraic_parameter_family_excluded=True,all_planes_excluded=False,number_field='Q(sqrt2)',surface_linear_equations=['x4=sqrt2*x0','x5=sqrt2*x1'],surface_cubic=str(G),gradient_affine_ideal_dimension=int(J.dimension()),smooth_projective_surface=True,proper_effective_surface=True,codimension2_class='h^2 by two independently declared hyperplane divisors',independent_target='h^2 defined from hyperplane class before substitution',incidence_class='g',membership_mod_V='0',new_outside_V_producer=False,source_action_ordinals=[0,1],automatic_promotions=0,seconds=time.time()-t)
(P/'cubic-number-field-surface-v1.json').write_text(json.dumps(out,indent=2));print('PASS smooth field surface, all diagonal planes excluded',time.time()-t,flush=True)
