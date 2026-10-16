"""Selected-origin sheet and native target-coordinate guard checks."""
from sage.all import QQ, PolynomialRing, NumberField
from pathlib import Path
import json

R=PolynomialRing(QQ,'ell');ell=R.gen();F=R.fraction_field();l=F(ell)
D1=l*l-3;D2=l*l+12*l+9
u=-(l*l-2*l-5)*(l*l+2*l+3)/D1**2
ut=(l*l-42*l-45)*(l*l+2*l+3)/D2**2
A=D2**2*(l+1)/(D1**2*(l-3)*(2*l+3))
assert A*A==(u*u-1)/(ut*ut-1)
W=PolynomialRing(QQ,'omega');K0=NumberField(W.gen()**2+2,'omega');om=K0.gen()
ell0=-1-om
assert A(ell0)==1
K=NumberField(R.gen()**2-3,'a');a=K.gen()
dt4limit=(D2**2*(l+1)/((l-3)*(2*l+3)))(a)/(4*(3+2*a))
assert dt4limit==-8*a
assert ut(a)*dt4limit==14
Q=PolynomialRing(K,'D');L=K.extension(Q.gen()**2+8*a,'d');d=L.gen();a=L(a)
S=PolynomialRing(L,names=('U','V','W'));U,V,Z=S.gens()
Xp=2*U**2*(2*U**4+(14-8*a)*V**4)
Yp=4*U*(Z**4+d*U**2*V**2)*(2*U**4+(14-8*a)*V**4)
B=V*Z**2;Ft=Z**8-U**8-V**8-14*U**4*V**4
def reduce_curve(poly,coefficient=14):
    out=S.zero()
    for powers,coef in poly.dict().items():
        u,v,z=powers;q,r=divmod(z,8)
        out+=coef*U**u*V**v*Z**r*(U**8+V**8+coefficient*U**4*V**4)**q
    return out
At=8*d;Bt=112-64*a
assert reduce_curve(Yp**2-Xp**3-At*Xp**2*B**2-Bt*Xp*B**4)==0
# Treating the native quotient as normalized by extra d factors fails.
wrong=reduce_curve(Yp**2-Xp**3-At*Xp**2*d*B**2-Bt*Xp*d*d*B**4)
assert wrong!=0
wrong_t=reduce_curve(Yp**2-Xp**3-At*Xp**2*B**2-Bt*Xp*B**4,coefficient=-14)
assert wrong_t!=0
out=dict(schema='Theory423OcticSelectedBranchGuards-v1',status='PASS',automatic_promotions=0,
 root_adjudicated=False,ratio_fourth_power=str(A),origin_ratio=1,
 selected_boundary=dict(s=2,dt_fourth_power='-8sqrt3',t=14),
 target_native_equation_identity=True,
 wrong_normalization_rejected=True,wrong_target_branch_rejected=True,
 primitive_ambient_coefficients=dict(smooth_ruled=112,original_degree16_CI=2,
    horizontal_boundary_support=32,cone=1),
 guard='These guards selecttheactualorigincomponent andnativecoordinates; original24classidentity andsingularprimitivecomparisonare notinferred.')
p=Path('campaign-code/theory423/root/octic-branch-checks-output-v1.json');assert not p.exists()
p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',selected_t=14,hostile_normalization=True,hostile_branch=True)))
