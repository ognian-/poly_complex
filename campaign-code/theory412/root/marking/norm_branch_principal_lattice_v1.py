from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];ids=list(range(24,36))+list(range(48,60))+list(range(102,114));A=matrix(ZZ,[cat[i]['NS_coordinates']for i in ids]);divisors=[];functions=[];weights=[]
for block in [24,48]:
 for i in range(6):
  r=vector(ZZ,36);r[ids.index(block+i)]=r[ids.index(block+6+i)]=1;divisors.append(r);weights.append(2);functions.append(dict(kind='q',catalog_index=block+i,formula='u^2+Q_'+str(block+i)+'(t,z)'))
 for off in [0,3,6,9]:
  r=vector(ZZ,36)
  for j in range(3):r[ids.index(block+off+j)]=1
  divisors.append(r);weights.append(3);functions.append(dict(kind='sheet',catalog_index=block+off,formula='V-B_'+str(block+off)+'(t,z)'))
for j,a in enumerate([-2,-1,0,1,2,None]):
 r=vector(ZZ,36);r[24+2*j]=r[25+2*j]=1;divisors.append(r);weights.append(1);functions.append(dict(kind='branch_line',catalog_index=102+2*j,formula='z' if a is None else 't-('+str(a)+')*z'))
for off,sign in [(0,1),(1,-1)]:
 r=vector(ZZ,36)
 for j in range(6):r[24+2*j+off]=1
 divisors.append(r);weights.append(3);functions.append(dict(kind='branch_sheet',catalog_index=102+off,formula='V-('+str(sign)+')*i*u^3'))
V=matrix(ZZ,divisors);degree=matrix(ZZ,[weights]);E=degree.right_kernel().basis_matrix();L=(E*V).row_module();full=A.left_kernel();assert L.is_submodule(full)
print('catalogrank',A.rank(),'fullkernel',full.rank(),'functions',L.rank(),flush=True)
index=full.index_in(L) if full.rank()==L.rank() else None
# Sage M.index_in(N) is [N:M], so use actual quotient order independently.
if full.rank()==L.rank():
 coords=matrix(ZZ,[full.coordinate_vector(v)for v in L.basis()]);idx=abs(coords.det())
else:idx=None
M=E*V
HH,U=M.hermite_form(transformation=True,include_zero_rows=True);assert U*M==HH
H=HH[:L.rank(),:];exponents=(U*E)[:L.rank(),:];assert exponents*V==H and exponents*vector(ZZ,weights)==0
pivots=list(H.pivots());right=H.matrix_from_columns(pivots).inverse();assert right*H.matrix_from_columns(pivots)==1
out=dict(schema='Theory412NormBranchPrincipalLattice-v1',status='PASS',automatic_promotions=0,catalog_indices=ids,relation_basis=[list(map(int,row))for row in H],relation_function_exponents=[list(map(int,row))for row in exponents],pivot_columns=pivots,pivot_matrix_inverse=[list(map(str,row))for row in right],generator_functions=functions,homogeneous_weights=weights,function_divisors=[list(map(int,row))for row in V],degree_zero_exponent_basis=[list(map(int,row))for row in E],principal_relation_rows=[list(map(int,row))for row in E*V],actual_NS_rank=int(A.rank()),full_relation_rank=int(full.rank()),explicit_principal_rank=int(L.rank()),index_in_full_relation_lattice=None if idx is None else int(idx),full_relation_basis=[list(map(int,row))for row in full.basis_matrix()],all_marked_NS_residuals_zero=True,limits=['Norm factorization and multiplicity proof must be reviewed separately from the integer matrix computation.','Literal36 divisor subset, not all174catalogdivisors or312productrelations.','Correspondence composition/familydescents are separate obligations.'])
(D/'norm-branch-principal-lattice-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS index',idx,flush=True)
