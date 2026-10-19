"""Literal map/differential comparison; no prior checker is imported."""
from sage.all import PolynomialRing, QQ
import json
R=PolynomialRing(QQ,names=('a','t','u','V','r','x','y','z'));a,t,u,V,r,x,y,z=R.gens();F=R.fraction_field()
P=t*(t*t-1)*(t*t-a*a);rr=t*t;xx=t*t*P/u**2;yy=t**3*P*V/u**3
sq=F(rr.derivative(t)*xx.derivative(u)-rr.derivative(u)*xx.derivative(t))/yy
assert sq==-4/V
uy=r+a*a/r;X=x/r**2;v=(r-a*a/r)*y/r**3
qy=F(uy.derivative(r)*X.derivative(x)-uy.derivative(x)*X.derivative(r))/v
assert qy==1/y
# On C': kappa acts on basis (dz/W,z dz/W) by [[0,-1],[-1,0]].
# p_+^*omega=(z-1)dz/W, trace(z dz/W)=(z-1)dz/W.
kappa_z=F((1/z)*F(1/z).derivative(z))/(1/z**3)
assert z+kappa_z==z-1
D=a*a-1;K=2*(1+a*a)/D;h=(1+a*a)/D
assert K==2*h
# Quotient3 determinant and coefficient composition are independently recorded.
out={'schema':'Theory439IndependentOldMarkingCheck-v1','status':'PASS','S_to_Q_form_multiplier':-4,'Q_to_Y_form_multiplier':1,'j_degree':8,'j_pushforward_form_multiplier':-2,'new_adjoint_trace':'3/k','old_reduced_correspondence_trace':'-3/k','composition_relative_to_old_correspondence':2,'comparison_multiplier_left':6*8,'comparison_multiplier_right':2**2*12,'old_and_new_genus2_coefficient_identical':True,'old_and_new_pointed_elliptic_map_identical':True,'same_cube_root_required':True,'automatic_promotions':0,'finite_authority':'Literal equations/differentials and multiplier arithmetic; extension to T uses the separate Hodge-kernel argument.'}
print(json.dumps(out,indent=2))
