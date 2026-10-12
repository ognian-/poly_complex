from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;G=P.parent/'geometry'
s=lambda n:identity_matrix(ZZ,n)-matrix(ZZ,n,n,lambda i,j:int(j==i+1))
V=s(4).tensor_product(s(5));J1=V.transpose()-V;T1=identity_matrix(ZZ,4).tensor_product(-s(5).inverse()*s(5).transpose()).change_ring(ZZ)
R=matrix(ZZ,[[0,0,0,-1],[1,0,0,0],[0,1,0,-1],[0,0,1,0]]);J2=matrix(ZZ,4,lambda i,j:int(j==i+1)-int(i==j+1));T2=-R.inverse().change_ring(ZZ)
D=T1.tensor_product(T2);K=(D-identity_matrix(ZZ,80)).right_kernel().basis_matrix();ambient=-J1.tensor_product(J2);Gram=K*ambient*K.transpose();sf=[abs(int(x))for x in Gram.smith_form(transformation=False).diagonal()];assert sf==[2]*4+[6]*12
frozen=json.load(open(G/'k3-integral-tensor-candidate-v1.json'));FK=matrix(ZZ,frozen['invariant_basis']);assert K.row_module()==FK.row_module();assert FK*ambient*FK.transpose()==matrix(ZZ,frozen['invariant_Gram'])
A=FK.transpose().change_ring(QQ).solve_right(identity_matrix(QQ,20).tensor_product(R)*FK.transpose());B=(A*A-A+1).right_kernel_matrix();G6=B*matrix(QQ,frozen['invariant_Gram'])*B.transpose()/6
# Congruence diagonalization independent of QuadraticForm convention.
def diagonal(M):
 M=matrix(QQ,M);ans=[]
 while M.nrows():
  n=M.nrows();i=next((i for i in range(n)if M[i,i]),None)
  if i is None:
   i,j=next((i,j)for i in range(n)for j in range(i+1,n)if M[i,j]);C=identity_matrix(QQ,n);C[i,j]=1;M=C*M*C.transpose();i=i
  order=[i]+[j for j in range(n)if j!=i];M=M.matrix_from_rows_and_columns(order,order);a=M[0,0];ans.append(a);v=M[1:,0];M=M[1:,1:]-v*v.transpose()/a
 return ans
diag=diagonal(G6);target=[1,1,-1,-1,-1,-1,-1,-1]
def hasse(v,p):return prod(hilbert_symbol(v[i],v[j],p)for i in range(len(v))for j in range(i))
hs=[dict(prime=p,candidate=int(hasse(diag,p)),target=int(hasse(target,p)))for p in(2,3,5,7)]
assert hs[:2]==[dict(prime=2,candidate=1,target=-1),dict(prime=3,candidate=-1,target=1)]
assert (sum(x>0 for x in diag),sum(x<0 for x in diag))==(2,6)
# Actual fixed-locus source equation: one genus2 curve and two isolated points.
n,k,g=2,1,2;m=10-n;a=(24-((2+2*g)+n)-m)//2;assert m==8 and a==4
index2=6**16*3**a//abs(Gram.det());assert index2==3**8
out=dict(status='PASS',candidate_integral_kernel_rank=K.nrows(),candidate_Gram_smith=sf,candidate_determinant=str(abs(Gram.det())),candidate_kernel_saturated=True,Phi6_dimension=G6.nrows(),Phi6_determinant=str(G6.det()),independent_rational_diagonal=list(map(str,diag)),hasse=hs,actual_fixed_locus_source_application=dict(m=m,a=a,complement_rank=16,discriminant=81),conditional_pullback_index=81,conditional_cokernel='(Z/3)^4 using independent degree6 annihilator',actual_marked_pullback_identified=False,automatic_promotions=0)
(P/'independent-k3-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS K3 candidate and conditional index',flush=True)
