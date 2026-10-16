"""Receiver-local Gram inversion with integral radical retained, no cycle producer."""
from pathlib import Path
from hashlib import sha256
import json
from sympy import Matrix
ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'campaign-code/theory425/root'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
src=ROOT.parent/'poly-assist/sources/arxiv/2610.01731/source/HodgeStd-padic.tex'
assert sha256(src.read_bytes()).hexdigest()=='d702e389ce394a0dad7433f2e88480957a4f9e917203e5ab9bbb9fceb96ddb8d'
cpath=D/'ns-old-loop-coordinates-output-v1.json';spath=D/'ns-old-loop-saturation-output-v1.json'
c=json.loads(cpath.read_text());s=json.loads(spath.read_text())
C=Matrix(c['coordinates']);G=Matrix(c['gram']);U=Matrix(s['saturated_basis']);O=Matrix(s['original_in_saturation']);J=Matrix(s['saturated_pairing']);R=Matrix(s['pairing_radical_basis'])
half=Matrix([[1,1,1,1,1,1]])/2
u=(half-Matrix([[1,0,0,0,0,0]]))*C;v=C[3,:]
N=u.col_join(v).col_join(R)
piv=list(U.rref()[1]);T=N[:,piv]*U[:,piv].inv()
assert T*U==N and abs(T.det())==1 and all(x.q==1 for x in T)
NJ=T*J*T.T
expected=Matrix.zeros(6);expected[0,1]=-1;expected[1,0]=1
assert NJ==expected
TI=T.inv()
def evaluate(coefficients):
 if not isinstance(coefficients,list) or len(coefficients)!=6 or any(type(x)is not int or abs(x)>10**6 for x in coefficients):raise ValueError('six bounded integral saturation coordinates required')
 w=Matrix([coefficients]);out=w*TI
 assert all(x.q==1 for x in out) and out*N==w*U
 pair=w*J*T[:2,:].T
 assert Matrix([[-pair[0,1],pair[0,0]]])==out[:,:2]
 return {'quotient_coordinates':[int(x)for x in out[:,:2]],'retained_radical_coordinates':[int(x)for x in out[:,2:]],'integral98':[int(x)for x in w*U]}
checks=[]
for label,w in [('primitive_u',T[0,:]),('changed_u_plus_radical',T[0,:]+3*T[2,:]),('half_sum',half*O),('mixed',2*T[0,:]-3*T[1,:]+5*T[3,:]-7*T[5,:])]:
 val=evaluate([int(x)for x in w]);checks.append(dict(label=label,result=val))
assert checks[0]['result']['quotient_coordinates']==checks[1]['result']['quotient_coordinates']
assert checks[0]['result']['integral98']!=checks[1]['result']['integral98']
rejections=0
for bad in [[True,0,0,0,0,0],[0]*5,[0]*5+[1/2],[0]*5+[10**6+1]]:
 try:evaluate(bad)
 except ValueError:rejections+=1
 else:raise AssertionError('invalid input admitted')
assert G.rank()==2 and G.det()==0
out=dict(schema='Theory425RetainedGramQuotientAdapter-v1',status='PASS',source=pin(src),source_lines=[1721,1749],source_mechanism='Invert the nondegenerate rational Gram matrix of supplied classes to recover coordinates; retain supplied cycle and perfect-pairing hypotheses.',receiver='actual saturated C49 old-six integral98 lattice',inputs=[pin(cpath),pin(spath)],basis_change_to_retained_u_v_radical=[[int(x)for x in row]for row in T.tolist()],basis_change_determinant=int(T.det()),quotient_gram=[[0,-1],[1,0]],positive_changed_inputs=checks,hostile_schema_rejections=rejections,degenerate_full_six_gram_refused=True,source_specific_comparison='The six-class Gram is rank2 and cannot recover six coordinates. The unimodular two-class quotient supports the inversion ingredient, with all four radical coordinates retained separately. The source Hermitian algebraic-cycle-spanning premise is not supplied by C49 topology.',authority='Exact computational portable linear-algebra ingredient on the actual C49 lattice; no imported Hermitian cycle theorem, original comparison or algebraic-cycle producer.',new_public_service=False,native_composable=False,independent_execution_families=1,automatic_promotions=0,root_adjudicated=True,remaining='Use actual periods to constrain radical coordinates and supply original Work2/poly/object marking; for original Hermitian action supply the actual algebraic cycle basis and complete nondegenerate pairing.')
p=D/'gram-quotient-adapter-output-v1.json';p.write_text(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n');print(json.dumps({'status':'PASS','output':pin(p),'source_mechanism_implemented':True,'native_or_public_service_added':False}))
