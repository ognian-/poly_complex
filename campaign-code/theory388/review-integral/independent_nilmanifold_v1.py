"""Independent coordinate-Christoffel review of the added nilmanifold model."""
from pathlib import Path
import json,hashlib,subprocess
import sympy as S
D=Path(__file__).parent;R=D.parent/'root';t,u,v,a,b,c,r=S.symbols('t u v a b c r',real=True,nonzero=True);coords=[t,u,v]
g=S.Matrix([[1,0,0],[0,r*r,-r*r*t],[0,-r*r*t,1+r*r*t*t]]);inv=g.inv();J=S.Matrix([[1,0,0],[0,1,a],[0,0,1]])
assert S.simplify(J.T*g.subs(t,t+a)*J-g)==S.zeros(3)
Gamma=[[[S.simplify(sum(inv[k,l]*(S.diff(g[l,j],coords[i])+S.diff(g[l,i],coords[j])-S.diff(g[i,j],coords[l]))for l in range(3))/2)for j in range(3)]for i in range(3)]for k in range(3)]
# Standard coordinate Ricci from Christoffels, independent of left-algebra code.
Ric=S.Matrix(3,3,lambda i,j:S.simplify(sum(S.diff(Gamma[k][i][j],coords[k])-S.diff(Gamma[k][i][k],coords[j])+sum(Gamma[k][i][j]*Gamma[l][k][l]-Gamma[l][i][k]*Gamma[k][j][l]for l in range(3))for k in range(3))))
E=S.Matrix([[1,0,0],[0,1/r,t],[0,0,1]])
assert S.simplify(E.T*g*E)==S.eye(3)
ric_frame=S.simplify(E.T*Ric*E);assert ric_frame==S.diag(-r*r/2,r*r/2,-r*r/2)
drift=[S.simplify(sum(S.diff(inv[i,j],coords[i])for i in range(3)))for j in range(3)];assert drift==[0,0,0]
def lap(f):return S.expand(sum(inv[i,j]*S.diff(f,coords[i],coords[j])for i in range(3)for j in range(3)))
deck={t:t+a,u:u+a*v+c,v:v+b};f=t*t*u+v**3+t*u*v
assert S.simplify(lap(f.subs(deck,simultaneous=True))-lap(f).subs(deck,simultaneous=True))==0
svc=R/'nilmanifold_metric_v1.py';pins={'path':str(svc),'sha256':hashlib.sha256(svc.read_bytes()).hexdigest()};cases=[]
for name,scale,expected in [('fresh-positive','5/4','checked'),('fresh-changed','7/3','checked'),('hostile-zero','0','guard-rejected'),('hostile-negative','-2','guard-rejected'),('hostile-bool',True,'guard-rejected'),('hostile-float',1.0,'guard-rejected')]:
 inp={'schema':'HeisenbergMetricInput-v1','central_scale':scale};p=D/('nil-'+name+'-input.json');p.write_text(json.dumps(inp)+'\n');proc=subprocess.run(['./campaign-code/theory361/run-python.sh',str(svc),'--input',str(p)],text=True,capture_output=True,timeout=60);o=json.loads(proc.stdout);assert o['status']==expected and proc.returncode==(0 if expected=='checked'else 2);op=D/('nil-'+name+'-output.json');op.write_text(proc.stdout)
 if expected=='checked':assert S.Matrix(o['ricci_operator'])==ric_frame.subs(r,S.Rational(scale)) and S.Rational(o['volume_density'])==S.Rational(scale)
 cases.append({'name':name,'expected':expected,'observed':o['status'],'input':str(p),'output':str(op),'passed':True})
out={'schema':'Theory388IndependentNilmanifoldReview-v1','automatic_promotions':0,'implementation_pin':pins,'fresh_contract_checks':cases,'coordinate_Ricci_tensor':str(Ric),'orthonormal_frame_columns':str(E),'Ricci_operator':str(ric_frame),'scalar_curvature':str(S.simplify((inv*Ric).trace())),'Laplacian_drift':list(map(str,drift)),'polynomial_deck_covariance_check':True,'classification':'admitted-scoped','reviewed_statement':'For positive rational central scale r, the metric dt^2+r^2(du-t dv)^2+dv^2 descends under the specified integral Heisenberg left action to a compact quotient. Its coordinate Laplacian and frame Ricci operator are the displayed ones.','qualification':'The metric varies with t in coordinates and does not give a single invariant positive metric on the unipotent H1 representation. This is the actual nilmanifold quotient, not the mapping torus of a Heisenberg-group automorphism and not an original Work2 generator adapter.','compact_quotient_proof':'Integral translations act freely: t+a=t forcesa=0, v+b=v forcesb=0, thenu+c=u forcesc=0. A compact set intersects only finitely many translates, since bounded t,v,u bound a,b,c. Reduce t and v moduloZ, thenu moduloZ to obtain a fundamental cube with sheared A-face identification. Invariant density r dt du dv gives volume r.','service_recommendation':'admit scoped checked-instance service after final packet pins are verified','retained_residual':'Original Work2 commuting2-cell still forbids A,B assignment. No specified original physical generator/intertwiner or six-source benchmark parent is closed.'}
(D/'independent-nilmanifold-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('NILMANIFOLD COORDINATE REVIEW PASSED')
