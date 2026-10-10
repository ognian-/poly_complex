import os,json,pathlib,hashlib
os.chdir('/home/ogi-agent/github/poly_complex')
from sage.all import ZZ,QQ,matrix,vector,CyclotomicField
P=pathlib.Path('campaign-code/theory370/geometry');K=CyclotomicField(11);z=K.gen();n=10
def pin(p):
 b=pathlib.Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
J=matrix(ZZ,n,n,lambda i,j:1 if j==i+1 else -1 if i==j+1 else 0)
S=matrix(ZZ,n,n)
for j in range(n-1):S[j+1,j]=1
for i in range(n):S[i,n-1]=-1
assert J.det()==1 and S.transpose()*J*S==J and S**11==matrix.identity(ZZ,n)
assert sum((S**j for j in range(11)),matrix.zero(ZZ,n))==matrix.zero(ZZ,n)
cup=-J.inverse();rows=[]
for a in range(1,11):
 v=vector(K,[z**(a*j) for j in range(10)]);w=vector(K,[z**(-a*j) for j in range(10)])
 assert S.transpose()*v==z**a*v
 k=v*cup*w
 rows.append(dict(character=a,kappa_coefficients=[str(t) for t in k.list()],candidate_closed_formula=str(11/(z**a-z**(-a))),closed_formula_equal=k==11/(z**a-z**(-a))))
 assert k!=0
for a in range(1,11):
 for b in range(1,11):
  v=vector(K,[z**(a*j) for j in range(10)]);w=vector(K,[z**(b*j) for j in range(10)])
  assert bool(v*cup*w)==((a+b)%11==0)
out=dict(schema='Theory370CM11PhysicalMarkingExact-v1',status='PASS',preprobe=pin(P/'cm-marking-question-before-probe-v1.json'),cycle_order='delta_j, j=0,...,9; upper sheet path root_j -> 0 -> root_(j+1), return on negative sheet; delta_10=-sum(delta_0,...,delta_9)',intersection_J=[list(map(int,r)) for r in J.rows()],intersection_determinant=int(J.det()),sigma_columns=[list(map(int,r)) for r in S.rows()],cohomology_cup_in_dual_basis=[[str(v) for v in r] for r in cup.rows()],eigenclass_evaluation='e_a(delta_j)=zeta_11^(a*j)',eigenpairings=rows,holomorphic_periods='integral_delta_j x^(a-1)dx/y = (-2i/11)(zeta_11^(a*(j+1))-zeta_11^(a*j))*B(a/11,1/2), a=1,...,5',native_original_Fermat_map_supplied=False,automatic_promotions=0)
(P/'cm11-physical-marking-exact-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],det=int(J.det()),all_closed_pair_formula=all(r['closed_formula_equal'] for r in rows))))
