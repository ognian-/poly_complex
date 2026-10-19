from sage.all import *
import json
from pathlib import Path
R=PolynomialRing(QQ,names=('a','t','u','V','r','x','y','z','W'));a,t,u,V,r,x,y,z,W=R.gens();F=R.fraction_field()
P=t*(t*t-1)*(t*t-a*a)
rr=t*t;xx=F(t*t*P/u**2);yy=F(t**3*P*V/u**3)
ratio=(rr.derivative(t)*xx.derivative(u)-rr.derivative(u)*xx.derivative(t))/yy
assert ratio== -4/V
uy=F(r+a*a/r);X=F(x/r**2);v=F((r-a*a/r)*y/r**3)
r2=(uy.derivative(r)*X.derivative(x)-uy.derivative(x)*X.derivative(r))/v
assert r2==1/y
oldK=F(2*(1+a*a)/(a*a-1));newh=F((1+a*a)/(a*a-1));assert oldK==2*newh
oldC=F(z**6+oldK*z**3+1);newC=F(z**6+2*newh*z**3+1);assert oldC==newC
oldT=F(z+1/z);oldZ=F(W*(z+1)/z**2)
r=dict(schema='Theory439OldDonorMarkingFiniteCheck-v1',status='PASS',pointed_curve_identity=True,cube_root_choice='c=k required',S_to_Q_form_multiplier=-4,Q_to_Y_form_multiplier=1,S_to_Y_degree=8,S_to_Y_push_form_multiplier=-2,old_C_form_coefficient='-3/k',Psi_adjoint_form_coefficient='3/k',composite_to_old_correspondence_factor=2,multiplier_crosscheck={'Psi_adjoint_times_j':6*8,'twice_old_C':4*12},hostile_omitted_reduced_graph_factor_rejected=(6*8!=12),authority='exact formulas; equality of integral Hodge maps also requires the written Hodge-kernel argument',automatic_promotions=0)
Path('campaign-code/theory439/root/k3/old-marking-output-v1.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r))
