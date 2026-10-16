"""Current eight-parameter endpoint obstruction and unrestricted analytic CK escape."""
import sympy as S,json,hashlib
from pathlib import Path
D=Path(__file__).parent;r,y=S.symbols('r y',positive=True);psi=S.Function('psi')(r,y)
u=S.Matrix([S.diff(psi,y)/r,-S.diff(psi,r)/r]);res=r*(u.jacobian([r,y])*u)-S.Matrix([S.diff(r*S.diff(v,r),r)+r*S.diff(v,y,2)for v in u])-S.Matrix([0,r-1]);curl=S.expand(S.diff(res[1],r)-S.diff(res[0],y))
top=S.diff(psi,r,4);coef=S.diff(curl,top);assert coef==1
rhs=S.expand(top-curl);assert not rhs.has(top)
p=Path('campaign-code/theory402/integral-history/all-history-tubes-v1.json');old=json.load(open(p));rows=[]
for rec,path in zip(old['records'],old['paths']):rows.append(dict(id=rec['id'],start=path[0],end=path[-1]))
pair=next((a,b)for a in rows for b in rows if a['start'][0]==b['start'][0]and a['end'][0]!=b['end'][0])
assert pair[0]['start'][1]!=pair[1]['start'][1]
r0=1+S.Rational(pair[0]['start'][0]);y0=S.Rational(pair[0]['start'][1]);y1=S.Rational(pair[1]['start'][1]);v0=S.Rational(pair[0]['end'][0])-S.Rational(pair[0]['start'][0]);v1=S.Rational(pair[1]['end'][0])-S.Rational(pair[1]['start'][0])
velocity=v0+(v1-v0)*(y-y0)/(y1-y0);f0=S.integrate(r0*velocity,y)
# CK initial data psi(r0,y)=f0, psi_r=psi_rr=psi_rrr=0, deliberately not a finite-y polynomial solution ansatz.
subs={r:r0}
for a in range(4):
 for b in range(5-a):subs[S.diff(psi,r,a,y,b)]=S.diff(f0,y,b)if a==0 else 0
f4=S.factor(rhs.subs(subs,simultaneous=True));assert S.simplify(S.diff(f0,y).subs(y,y0)/r0-v0)==0 and S.simplify(S.diff(f0,y).subs(y,y1)/r0-v1)==0
out=dict(schema='Theory427PhysicalCauchyKowalevski-v1',status='PASS-EXACT-NONCHARACTERISTIC-PDE-AND-ORIGINAL-PAIR',receiver='Original rho=r>0 force(0,r-1), weighted-divergence stationary velocity (psi_y/r,-psi_r/r)',fourth_radial_coefficient=str(coef),normal_form_rhs=str(rhs),actual_initialized_pair=pair,eight_parameter_family_obstruction='For every426 stream B(r)y+C(r), dr/dt=B(r)/r is independent of y. Local uniqueness forces these two actual equal-r0 initial points to have equal radii at every common existence time. Their distinct requested final x make simultaneous realization impossible in the entire426family. The local8parameter existence result itself remains valid.',new_CK_data=dict(r0=str(r0),psi_value=str(f0),psi_r='0',psi_rr='0',psi_rrr='0',psi_rrrr=str(f4),distinct_actual_initial_horizontal_speeds=[str(v0),str(v1)]),existence='The curl equation is analytic and solved for psi_rrrr on r>0; all RHS derivatives have total order<=4 and radial order<4. Analytic Cauchy-Kowalevski gives a genuine analytic solution from any four analytic y-functions near this noncharacteristic line. A local pressure exists because the residual is closed. The new initial data yields distinct horizontal velocities at the actual same-r0 pair, escaping the y-independent uniqueness obstruction.',endpoint_guard='The prescribed initial speeds equal their unit-time horizontal displacements only as chosen numbers. No unit-time endpoint or full12 common-flow/boundary/clock realization is inferred. CK local existence must not be substituted for a global shooting solution.',input=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()),remaining='Certified common-time endpoint shooting/continuation for the actual12 points, original third-coordinate routing and boundary data, iid physical clock and original recorder lowering remain.',automatic_promotions=0,native_composable=False)
(D/'physical-ck-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual pair obstruction and noncharacteristic analytic PDE escape')
