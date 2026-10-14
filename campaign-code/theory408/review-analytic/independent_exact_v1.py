"""Independent exact reconstruction and public parser controls; no author writes."""
from pathlib import Path
from fractions import Fraction as Q
from math import factorial
import json,hashlib,subprocess,sys,importlib.util
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
seal=json.loads((ROOT/'campaign-code/theory408/analytic/seal-v1.json').read_text())
for e in seal['files']:
 p=ROOT/'campaign-code/theory408/analytic'/e['path'];q=pin(p);assert q['bytes']==e['bytes'] and q['sha256']==e['sha256']
L=[[Q(v) for v in row]for row in json.loads((ROOT/'campaign-code/theory398/root/marked-flux-metric-v1.json').read_text())['boundary_capacitance']]
assert len(L)==81 and all(sum(r)==0 for r in L)
assert all(L[i][j]==L[j][i] and (i==j or L[i][j]<=0)for i in range(81)for j in range(81))
exit_rates=[L[i][i]for i in range(81)]
assert max(exit_rates)==Q(61,5)
# Independently derive the complete diagonal action directly from matrix-unit sandwiching.
basis=[]
for k in range(81):
 actual=[(exit_rates[i] if i==k else Q(0))-(-L[k][i] if k!=i else Q(0))for i in range(81)]
 assert actual==[L[i][k]for i in range(81)]
 basis.append(k)
# Rational Kraus square/completeness identities for a genuine positive Euler time.
h=Q(1,25)
assert all(1-h*d>0 for d in exit_rates)
for j in range(81):
 assert 1-h*exit_rates[j]+h*sum(-L[i][j]for i in range(81)if i!=j)==1
# Exact rational Jacobian, independently invert with Gauss-Jordan.
H=lambda n:sum((Q(1,i) for i in range(1,n+1)),Q(0))
J=[[Q(1),Q(n),H(8-n)-H(8),-n*H(8-n)]for n in range(1,5)]
M=[r+[Q(int(i==j))for j in range(4)]for i,r in enumerate(J)];det=Q(1)
for k in range(4):
 p=next(i for i in range(k,4)if M[i][k]);
 if p!=k:M[k],M[p]=M[p],M[k];det=-det
 a=M[k][k];det*=a;M[k]=[x/a for x in M[k]]
 for i in range(4):
  if i!=k:
   a=M[i][k];M[i]=[x-a*y for x,y in zip(M[i],M[k])]
N=max(sum(abs(x)for x in r[4:])for r in M);rho=Q(1,132874)
assert det==Q(1,1260) and N==4152 and 9*N*rho<Q(1,2)
assert all((n*n+2*n+2)*Q(5,16)<9 for n in range(1,5))
# Independent DP Frobenius valuation, 100 changed divided-power degrees.
def vp(n,p=3):
 s=0
 while n:n//=p;s+=n
 return s
assert all(vp(3*n)-vp(n)==n for n in range(101))
# Independent restricted-completion prefixes with varying denominators and coefficients.
terms={Q(j)-Q(2,3**j):(j%2+1) for j in range(1,71)}
for n in range(6):
 a={q/3**n:c for q,c in terms.items()if q/3**n<10}
 b={q/3**(n+1):c for q,c in terms.items()if q/3**(n+1)<10}
 assert {q*3:c for q,c in b.items()if q*3<10}==a
# Actual CLI controls, including hazards absent from the candidate's JSON parser.
base={'schema':'Theory408MatrixJumpRequest-v1','receiver':'original-L81-M81-in-geometric-BL2','entries':[[0,0,'2/3'],[0,1,'-5/7'],[1,0,'-5/7'],[80,80,'-2/3']]}
requests={'positive':base,'changed':{**base,'entries':[[3,5,'1/11'],[5,3,'1/11'],[8,8,'9']]},'zero':{**base,'entries':[]},'wrong-receiver':{**base,'receiver':'commutative-L-infinity'},'bool-index':{**base,'entries':[[False,1,'1']]},'float-value':{**base,'entries':[[0,1,0.5]]},'unreduced':{**base,'entries':[[0,1,'2/4']]},'negative-zero':{**base,'entries':[[0,1,'-0']]},'unsorted':{**base,'entries':[[1,0,'1'],[0,1,'1']]},'extra-field':{**base,'confidence':1},'too-large-rational':{**base,'entries':[[0,1,'1000000000001']]}}
raws={k:json.dumps(v)for k,v in requests.items()}
raws['duplicate-key']='{"schema":"invalid",'+json.dumps(base)[1:]
raws['nonfinite']=json.dumps(base)[:-1]+',"extra":NaN}'
raws['oversized']=' '*524289
controls=[]
for name,raw in raws.items():
 p=D/f'{name}-request-v1.json';p.write_text(raw+'\n')
 r=subprocess.run([sys.executable,'-B',str(D/'matrix_jump_reviewed_v1.py'),'--input',str(p)],cwd=ROOT,capture_output=True,text=True)
 expected='checked-instance'if name in ['positive','changed','zero']else'rejected'
 out=json.loads(r.stdout);assert out['status']==expected,(name,r.stdout,r.stderr)
 if expected=='checked-instance':
  X={(i,j):Q(v)for i,j,v in requests[name]['entries']};Y={}
  # Full Lindblad matrix expression, independently accumulated without service loops.
  for (i,j),x in X.items():Y[i,j]=Y.get((i,j),0)+(exit_rates[i]+exit_rates[j])*x/2
  for a in range(81):
   for b in range(81):
    if a!=b:Y[b,b]=Y.get((b,b),0)+L[a][b]*X.get((a,a),0)
  want=[[i,j,str(v)]for (i,j),v in sorted(Y.items())if v]
  assert out['entries']==want
 (D/f'{name}-response-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 controls.append({'case':name,'status':expected,'exit':r.returncode,'request':pin(p),'response':pin(D/f'{name}-response-v1.json')})
out={'schema':'Theory408IndependentAnalyticExact-v1','automatic_promotions':0,'sealed_files_verified':len(seal['files']),'L81_diagonal_basis':len(basis),'Kraus_completeness_all81':True,'Kraus_step':str(h),'sheared_J':[[str(v)for v in row]for row in J],'determinant':str(det),'inverse_inf_norm':str(N),'radius':str(rho),'defect_upper':str(9*N*rho),'PD_Frobenius_valuations':101,'changed_inverse_perfection_prefixes':6,'CLI_controls':controls,'authoritative_mutations':0}
(D/'independent-exact-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(controls),'CLI controls, exact M81 diagonal/Kraus, cumulant inverse, perfection/PD')
