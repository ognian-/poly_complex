from pathlib import Path
import hashlib,json,subprocess
import sympy as S
D=Path(__file__).parent;R=D.parent/'root';freeze=json.loads((R/'nilmanifold-freeze-v1.json').read_text());pins=[]
def inspect(v):
 if isinstance(v,dict):
  if {'path','sha256'}.issubset(v):
   p=Path(v['path']);raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==v['sha256'];pins.append(v)
  else:
   for x in v.values():inspect(x)
 elif isinstance(v,list):
  for x in v:inspect(x)
inspect(freeze)
t,u,v=S.symbols('t u v',real=True);AA,CC=S.symbols('A C',positive=True);coords=[t,u,v]
def coordinate_ricci(g):
 inv=g.inv();Gamma=[[[S.simplify(sum(inv[k,l]*(S.diff(g[l,j],coords[i])+S.diff(g[l,i],coords[j])-S.diff(g[i,j],coords[l]))for l in range(3))/2)for j in range(3)]for i in range(3)]for k in range(3)]
 return S.Matrix(3,3,lambda i,j:S.simplify(sum(S.diff(Gamma[k][i][j],coords[k])-S.diff(Gamma[k][i][k],coords[j])+sum(Gamma[k][i][j]*Gamma[l][k][l]-Gamma[l][i][k]*Gamma[k][j][l]for l in range(3))for k in range(3))))
g=S.Matrix([[AA,0,0],[0,CC,-CC*t],[0,-CC*t,AA+CC*t*t]]);Ric=coordinate_ricci(g);frame=S.Matrix([[1,0,0],[0,1,t],[0,0,1]]);fixed=S.simplify(frame.T*Ric*frame);assert fixed==S.diag(-CC/(2*AA),CC*CC/(2*AA*AA),-CC/(2*AA))
r,q=S.symbols('r q',positive=True);s=S.symbols('s',nonnegative=True);Ap=CC/AA;Cp=-CC*CC/(AA*AA)
assert S.simplify(Ap.subs({AA:q,CC:r*r/q})-r*r/q**2)==0
assert S.simplify(Cp.subs({AA:q,CC:r*r/q})-(-r*r/q**2)*(r*r/q**2))==0
assert S.diff((1+3*r*r*s),s)==3*r*r
lor=S.Matrix([[1,0,0],[0,-r*r,r*r*t],[0,r*r*t,1-r*r*t*t]]);LR=coordinate_ricci(lor);E=S.Matrix([[1,0,0],[0,1/r,t],[0,0,1]]);lop=S.simplify(S.diag(1,-1,1)*E.T*LR*E);assert lop==S.diag(r*r/2,-r*r/2,r*r/2)
ri=S.diag(-r*r/2,r*r/2,-r*r/2);der=S.diag(r*r,2*r*r,r*r);assert ri==(-3*r*r/2)*S.eye(3)+der and der[1,1]==der[0,0]+der[2,2]
# Integer dilation respects the nonabelian cocycle. The lattice covolume is n*n*n^2.
n,a,b,c,aa,bb,cc=S.symbols('n a b c aa bb cc',integer=True)
lhs=n*n*(c+cc+a*bb);rhs=n*n*c+n*n*cc+(n*a)*(n*bb);assert S.expand(lhs-rhs)==0
svc=R/'nilmanifold_metric_v1.py';cases=[]
for name,scale,extra in [('final-positive','5/4',{}),('final-changed','7/3',{}),('hostile-signature','1',{'signature':[1,-1,1]}),('hostile-low','1/17',{})]:
 p=D/('nil-'+name+'-input.json');obj={'schema':'HeisenbergMetricInput-v1','central_scale':scale,**extra};p.write_text(json.dumps(obj)+'\n');proc=subprocess.run(['./campaign-code/theory361/run-python.sh',str(svc),'--input',str(p)],capture_output=True,text=True,timeout=60);out=json.loads(proc.stdout);expected='guard-rejected'if'hostile'in name else'checked';assert out['status']==expected;op=D/('nil-'+name+'-output.json');op.write_text(proc.stdout);cases.append({'input':str(p),'output':str(op),'expected':expected,'observed':out['status'],'returncode':proc.returncode})
source=json.loads((R/'nilmanifold-source-read-v1.json').read_text());sp=[]
for src in source['sources']:
 p=Path(src['path']);raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==src['sha256'];sp.append(src)
result={'schema':'Theory388IndependentNilmanifoldFlowReview-v1','id':'t388-heisenberg-varying-metric-ricci-flow','automatic_promotions':0,'advisory_only':True,'classification':'admitted-scoped','reviewed_statement':json.loads((R/'nilmanifold-candidate-v1.json').read_text())['statement'],'qualification':'The positive metric, descended Laplacian, coordinate-curvature and forwardRicci-flow formulas are independently reconstructed. Nilmanifold torus mapping torus has dimension3; a mapping torus of a whole Heisenberg-group automorphism would have dimension4. Continuous soliton dilation fails lattice preservation; integern gives finite indexn^4, not compact diffeomorphism.','reviewed_current_guards':['Positive realr for written geometry; rational1/16<=r<=16 for callable','Laplacian sign is divgrad, hence nonpositive spectral convention on compactL2','Lorentz central-timelikeRicci pattern is the opposite operator sign and supplies no positive heat generator','No originalWork2 map, generatorintertwiner, Gamma law, propertyT orChow result'],'retained_residual':'Explicit orientation pairing with the10-term barcycle remains pending. Compare evolving heat operators with finite-cover correspondences while retaining original commutator and source-generator obstructions.','fixed_coframe_Ricci':str(fixed),'Ricci_flow_ODE':['A_dot=C/A','C_dot=-C^2/A^2'],'solution':['A=q=(1+3r^2s)^(1/3)','C=r^2/q'],'volume_ratio':'q^(1/2)','lorentz_Ricci_operator':str(lop),'dilation_derivation':str(der),'integer_lattice_indices':{'2':16,'3':81,'general':'n^4'},'final_packet_pin_checks':len(pins),'frozen_packet':{'path':str(R/'nilmanifold-freeze-v1.json'),'sha256':hashlib.sha256((R/'nilmanifold-freeze-v1.json').read_bytes()).hexdigest()},'fresh_final_implementation_checks':cases,'source_pins':sp,'proof_and_evidence':[{'path':str(D/'independent-nilmanifold-v1.json'),'sha256':hashlib.sha256((D/'independent-nilmanifold-v1.json').read_bytes()).hexdigest()},{'path':str(D/'independent_nilmanifold_flow_v1.py'),'sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}],'service_admission_recommendation':'admitted-scoped checked-instance with exact field/rational guards; mathematical admission remains root only','root_admitted':False,'broad_parent_closed':False}
(D/'nilmanifold-review-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('FROZEN NILMANIFOLD FLOW REVIEW PASSED',len(pins))
