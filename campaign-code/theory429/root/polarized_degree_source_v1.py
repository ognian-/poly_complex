"""2610.06518 polarized degree identity on the actual new original-lattice carrier."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent;ROOT=D.parents[2]
o=json.loads((D/'quaternion-carrier-output-v1.json').read_bytes());B=matrix(QQ,o['original_lattice_basis']);Bi=B.inverse();J=matrix(QQ,o['cases'][0]['C']);E=matrix(QQ,o['cases'][0]['E']);S=E*J;degA=4
def ser(M):return [[str(x)for x in r]for r in M.rows()]
def examine(M):
 assert all(x in ZZ for x in M.list()) and M*J==J*M
 M=matrix(ZZ,M);r=M.rank();d=r//2;assert r in [2,4]
 star=S.inverse()*M.T*S;alpha=star*M;norm2=alpha.trace()
 C=M.column_module().saturation().basis_matrix().T
 K=M.right_kernel().basis_matrix().T
 def degree(V):
  if V.ncols()==0:return ZZ(1)
  if V.ncols()==4:return ZZ(degA)
  assert V.ncols()==2
  return abs((V.T*E*V)[0,1])
 degC=degree(C);degK0=degree(K)
 smith=[abs(x) for x in M.smith_form(transformation=False).diagonal()if x]
 components=prod(smith);degKer=components*degK0
 # Product of nonzero eigenvalues of M* M is the squared nonzero singular product.
 P=alpha.charpoly();nonzero_product=abs(P[4-r]);assert nonzero_product>0
 sigma_prod=QQ(nonzero_product).sqrt();assert sigma_prod in QQ
 assert degKer*degC==QQ(degA)/binomial(2,d)*sigma_prod
 bound=QQ(factorial(2-d))/factorial(2)*degA/((2*d)**d)*norm2**d
 assert degKer<=bound
 return dict(rank=r,matrix=ser(M),Rosati_norm_squared=str(norm2),image_degree=str(degC),kernel_identity_component_degree=str(degK0),kernel_components=int(components),full_kernel_degree=str(degKer),singular_value_product=str(sigma_prod),upper_bound=str(bound),identity_verified=True)
rows=[]
for n in [0,2,4,10]:
 A=matrix(QQ,[[1,0,n,0],[0,1,0,-n],[n,0,n*n+1,0],[0,-n,0,n*n+1]])
 row=examine(B*A*Bi);row['family_parameter']=n;assert row['full_kernel_degree']=='1';rows.append(row)
rows.append(examine(B*diagonal_matrix(QQ,[2,2,0,0])*Bi))
odd=matrix(QQ,[[1,0,1,0],[0,1,0,-1],[1,0,2,0],[0,-1,0,2]])
assert any(x not in ZZ for x in (B*odd*Bi).list())
p=ROOT.parent/'poly-assist/sources/arxiv/2610.06518/source/s2.tex';raw=p.read_bytes()
out=dict(schema='Theory429PolarizedDegreeSourceExecution-v1',status='PASS-PENDING-INDEPENDENT-REVIEW',source=dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),lines=[223,280]),receiver='Original rank4 lattice with the explicitly chosen right-i complex structure and (1,2) polarization',rows=rows,hostile='Odd n=1 fails literal lattice preservation; the even-n automorphism family has constant kernel degree1 and growing Rosati norm, rejecting any increasing norm-only lower bound.',source_scope='Exact polarized kernel/image degree identity and upper bound only. No global unlikely-intersection theorem or Hodge-cycle producer.',automatic_promotions=0,root_adjudicated=False)
(D/'polarized-degree-source-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print(json.dumps(dict(status=out['status'],cases=len(rows),singular_case=rows[-1])))
