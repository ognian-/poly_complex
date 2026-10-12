"""Changed nonlinear, fixed-force and nilpotent realization controls."""
from pathlib import Path
import json
from sage.all import *
import sympy as s
D=Path(__file__).parent
def save(n,o):
 o.update(automatic_promotions=0);(D/(n+'.json')).write_text(json.dumps(o,indent=2,sort_keys=True,default=str)+'\n')
z,u,h=s.symbols('z u h');T=s.Matrix([z+5,u/(1+u*((z+5)**3-z**3)),h]);J=T.jacobian([z,u,h]);pt={z:s.Rational(1,3),u:s.Rational(2,5),h:0};j=J.subs(pt)
H=s.Matrix(json.load(open('campaign-code/theory387/root/native-cell-metric-v1.json'))['normalized_period_tensor']);p=s.Matrix([1,2,-1]);g=j.inv().T*H*j.inv();pushed=j*p
assert (pushed.T*g*pushed)[0]==(p.T*H*p)[0];bad=s.factor((p.T*g*p)[0]-(p.T*H*p)[0]);assert bad!=0
save('nonlinear-overlap-marked-jet-v1',dict(schema='Theory390NonlinearMarkedJet-v1',tests=[7],transition=list(map(str,T)),point={str(k):str(v)for k,v in pt.items()},jacobian=[list(map(str,r))for r in j.tolist()],full_metric=[list(map(str,r))for r in H.tolist()],transported_metric=[list(map(str,r))for r in g.tolist()],marked_column=list(map(str,p)),transported_column=list(map(str,pushed)),preserved_energy=str((p.T*H*p)[0]),constant_column_energy_defect=str(bad),proof='A tangent/marked column transports by J and the metric by J^{-T} H J^{-1}, so energy is exactly preserved. Retaining the original numerical column after a nonlinear change fails by the displayed nonzero rational defect.',remaining='This supplies an actual third-order rational overlap jet and tensor transport. It does not make all95 marked periods constant on a global carrier; poles and physical density are independent guards.'))
x,y,nu=s.symbols('x y nu',real=True);rho=1+x;ham=x*x*y*(1-x*x-y*y)**5;v=s.Matrix([s.diff(ham,y)/rho,-s.diff(ham,x)/rho]);force=s.Matrix([0,x]);assert s.simplify(s.diff(rho*v[0],x)+s.diff(rho*v[1],y))==0
acc=v.jacobian([x,y])*v;vis=s.Matrix([sum(s.diff(rho*s.diff(a,c),c)for c in[x,y])for a in v]);req=force-rho*acc+nu*vis;curl=s.diff(req[1],x)-s.diff(req[0],y);w=s.factor(curl.subs({x:s.Rational(1,4),y:s.Rational(1,5),nu:1}));assert w!=0
# Both velocity and its normal derivatives through order3 vanish at r=1.
save('changed-prescribed-force-seam-v1',dict(schema='Theory390PrescribedForceSeam-v1',tests=[36],force=['0','x'],force_selected_before_velocity=True,density='1+x; domain x>-1',hamiltonian=str(ham),velocity=list(map(str,v)),weighted_divergence=0,pressure_curl_witness=str(w),witness_point=['1/4','1/5'],viscosity=1,seam_proof='H=x²y(1-r²)^5 has factor(1-r²)^5, so its first derivatives, hence velocity on rho>0, vanish with all derivatives of order<=3 at the circle. Zero extension is C3. Nonetheless the fixed-force required pressure gradient has nonzero curl at the interior witness.',original_force_found=False,remaining='This is a changed force fixed prospectively and an exact integrability obstruction. The literal original physical force, full original density and all-state seam operator remain required.'))
F=GF(4,'a');a=F.gen();R=PolynomialRing(F,'e');e=R.gen();N=10;mod=e**N
unit=1+e;root=unit**11%mod;assert root**3%mod==unit
v=e+a*e**2+e**4;forcing=(v*v+v**3)%mod;assert forcing!=0
# All 4^3 changed small jets verify the same exact cube-root construction.
count=0
from itertools import product
for c in product(list(F),repeat=3):
 q=1+sum(c[i]*e**(i+1)for i in range(3));assert (q**11%mod)**3%mod==q;count+=1
save('nilpotent-kummer-realization-square-v1',dict(schema='Theory390NilpotentKummerSquare-v1',tests=[48],ring='F4[e]/e10',critical_jet=str(v),critical_forcing=str(forcing),unit=str(unit),explicit_cube_root=str(root),changed_jets_checked=count,proof='The nilpotent group1+(e) has exponent dividing16, because(1+n)^16=1 in characteristic2 and e10=0. Since3*11=33=1 mod16, q↦q11 is inverse to cubing on this group. Reduction therefore induces R×/(R×)^3 ≅ F4×/(F4×)^3. The reduction square with the Frobenius q↦q² commutes, and the nonzero critical jet maps to zero in the nilpotent Kummer kernel.',scope='Actual degree1 etale Kummer realization, since3 is invertible. This is not a proof about all Milnor-K groups or allorder critical recurrences.',remaining='An etale3-Kummer receiver loses this infinitesimal producer; a proposed faithful critical-jet realization must retain additional non-etale data.'))
print('full nonlinear marked jet, changed fixed-force obstruction,64 nilpotent Kummer jets')
