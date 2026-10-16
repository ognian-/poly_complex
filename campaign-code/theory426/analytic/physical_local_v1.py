"""A local analytic physical family beyond fixed leading-profile obstructions."""
import sympy as S,json,ast,hashlib
from pathlib import Path
D=Path(__file__).parent;r,y=S.symbols('r y',positive=True)
p=Path('campaign-code/theory424/analytic/physical_gaussian_jet_v1.py');node=next(x for x in ast.parse(p.read_text()).body if isinstance(x,ast.FunctionDef)and x.name=='curl');ns=dict(S=S,r=r,y=y);exec(compile(ast.Module(body=[node],type_ignores=[]),str(p),'exec'),ns)
B=S.Function('B')(r);C=S.Function('C')(r);q=ns['curl'](B*y+C);q1=S.factor(q.coeff(y,1));q0=S.factor(q.coeff(y,0));assert S.Poly(q,y).degree()<=1
F=S.solve(q1,S.diff(B,r,4))[0];G=S.solve(q0,S.diff(C,r,4))[0]
assert S.factor(S.diff(q1,S.diff(B,r,4)))==1
assert S.factor(S.diff(q0,S.diff(C,r,4)))==1
x=S.symbols('x');N=13
rows=[]
for initial in [[1,1,0,0,0,0,0,0],[2,-1,1,0,0,1,0,0],[1,0,2,1,0,0,1,0]]:
 bs=[S.Rational(initial[j])/S.factorial(j)for j in range(4)];cs=[S.Rational(initial[j+4])/S.factorial(j)for j in range(4)]
 for n in range(N-3):
  bp=sum(bs[j]*x**j for j in range(len(bs)));cp=sum(cs[j]*x**j for j in range(len(cs)))
  subs={r:1+x}
  for j in range(4):subs[S.diff(B,r,j)]=S.diff(bp,x,j);subs[S.diff(C,r,j)]=S.diff(cp,x,j)
  fn=S.series(F.subs(subs,simultaneous=True),x,0,n+1).removeO().expand().coeff(x,n)
  gn=S.series(G.subs(subs,simultaneous=True),x,0,n+1).removeO().expand().coeff(x,n)
  fac=S.factorial(n)/S.factorial(n+4);bs.append(S.cancel(fn*fac));cs.append(S.cancel(gn*fac))
 bp=sum(bs[j]*x**j for j in range(len(bs)));cp=sum(cs[j]*x**j for j in range(len(cs)))
 subs={r:1+x}
 for j in range(5):subs[S.diff(B,r,j)]=S.diff(bp,x,j);subs[S.diff(C,r,j)]=S.diff(cp,x,j)
 rr=[S.series(f.subs(subs,simultaneous=True),x,0,N-3).removeO().expand()for f in [q1,q0]];assert rr==[0,0]
 rows.append(dict(initial=list(map(str,initial)),B_coefficients=list(map(str,bs)),C_coefficients=list(map(str,cs)),curl_vanishes_through_degree=N-4,radial_squared_speed_at_r1=str(2*initial[0]),radial_squared_speed_derivative_at_r1=str(2*initial[1])))
out=dict(schema='Theory426PhysicalLocalAnalytic-v1',status='PASS-EXACT-NORMAL-FORM-AND-CHANGED-JETS',receiver='Original r>0 density and force(0,r-1), stationary stream B(r)y+C(r) with unrestricted analytic B,C locally near any r0>0',B_fourth=str(F),C_fourth=str(G),leading_coefficients=['1','1'],local_existence='Both fourth-order equations form an analytic first-order system on r>0, with no division by B or C. Every real8tuple at every r0>0 has a unique local real-analytic B,C solving the exact curl equation. The momentum residual is closed, so locally a pressure exists. This proves genuine local physical solutions, not only compatible jets.',changed_jets=rows,new_endpoint_facet='d(r_i²)/dt=2B(r_i); because B is no longer spatially constant, different initialized radii need not share squared-radius increments. This removes the old constant-B family obstruction locally, without solving actual12 terminal/boundary constraints.',not_replayed='The completed418 zero-radial shear and spatially constant B(t) branch are inputs. These changed nonconstant radial jets solve the unrestricted linear-y stream normal form.',hostile='r0=0 is singular; arbitrary endpoint matching or global continuation is not inferred. Fixed higher leading Gaussian/cubic obstructions remain intact.',input_function=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()),remaining='Actual12 initialized endpoints and original boundary conditions, global continuation, higher-y/general-time alternatives, one physical iid clock and native EML/Fold lowering remain.',automatic_promotions=0,native_composable=False)
(D/'physical-local-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS local8parameter physical family')
