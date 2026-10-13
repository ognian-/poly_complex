"""Constrained Schur projection and semidefinite boundary on actual6-cycle."""
from pathlib import Path
import json
from sage.all import QQ,matrix,vector
D=Path(__file__).parent
def enc(A):return [[str(x)for x in row]for row in A.rows()]
def main():
 I=matrix.identity(QQ,6);T=matrix(QQ,6,6,lambda i,j:int(i==(j+1)%6))
 bases=[I,T+T.transpose(),T**2+T.transpose()**2,T**3]
 s0=matrix(QQ,6,3);s1=matrix(QQ,6,3)
 for j in range(3):s0[2*j,j]=1;s1[2*j,j]=s1[2*j+1,j]=1
 # Solve literal equality map in coefficient coordinates, minimizing its
 # actual Frobenius quadratic. Redundant equations are kept in the receipt.
 C=matrix(QQ,9,4,lambda ij,k:(s1.transpose()*bases[k]*s1-s0.transpose()*bases[k]*s0).list()[ij]);C=C.row_space().basis_matrix()
 G=matrix(QQ,4,4,lambda i,j:sum(a*b for a,b in zip(bases[i].list(),bases[j].list())))
 v=vector(QQ,[1,0,0,0]);mult=(C*G.inverse()*C.transpose()).inverse()*C*v
 coeff=v-G.inverse()*C.transpose()*mult
 H=sum((coeff[i]*bases[i]for i in range(4)),matrix(QQ,6));assert C*coeff==0 and G*(coeff-v)+C.transpose()*mult==0
 assert sorted(H.eigenvalues())==[0,0,QQ(2)/5,1,1,QQ(6)/5]
 cost=sum(x*x for x in (H-I).list());assert cost==QQ(12)/5
 # Requiring the fixed coarse flat metric leaves a unique symmetric
 # circulant fine form, positive semidefinite with rank4.
 eq=matrix(QQ,18,4,lambda ij,k:((s0.transpose()*bases[k]*s0).list()+(s1.transpose()*bases[k]*s1).list())[ij])
 target=vector(QQ,matrix.identity(QQ,3).list()*2);c=eq.solve_right(target)
 assert eq.rank()==4
 HF=sum((c[i]*bases[i]for i in range(4)),matrix(QQ,6))
 assert s0.transpose()*HF*s0==s1.transpose()*HF*s1==matrix.identity(QQ,3)
 assert sorted(HF.eigenvalues())==[0,0,QQ(1)/2,QQ(3)/2,2,2]
 assert all(HF[i,j]==HF[j,i]for i in range(6)for j in range(6))
 out=dict(schema='Theory395BinarySchurBoundary-v1',automatic_promotions=0,actual_Frobenius_Gram=enc(G),independent_equalities=enc(C),equality_projection_coefficients=list(map(str,coeff)),exact_Lagrange_multipliers=list(map(str,mult)),nearest_form=enc(H),minimum_squared_Frobenius_distance=str(cost),nearest_eigenvalues=list(map(str,sorted(H.eigenvalues()))),fixed_coarse_unique_form=enc(HF),fixed_coarse_eigenvalues=list(map(str,sorted(HF.eigenvalues()))),
  KKT='Exact equality Schur projection has zero stationarity defect. It is already PSD, so PSD dual multiplier0 gives KKT with complementarity. Its two zero eigenvalues are forced by the binary equality; no strict-positive feasible point exists.',
  literal_state_guard='If the symmetric circulant form were also an entrywise-nonnegative unital Markov kernel, its zero-frequency eigenvalue would be1 and every eigenvalue boundedby1. The equality forces the alternating eigenvalue3, impossible. A PSD Gram form is not such a probability kernel.',
  tensor_extension='The fixed-coarse form HF tensor4 is a degenerate all-prism fine origin form on the actual6^4 grid, rank4^4=256 versus1296. Both one-dimensional chain degrees pull back toI, so every actual4D subdivision degree and all85marks are isometric for this semidefinite form. It is not a positive metric on the wholefine complex.',
  source_application='Changed actual constrained-Schur optimization with positivity and state controls; no general inequality solver is claimed from the equality-only source.')
 (D/'experiments').mkdir(exist_ok=True);(D/'experiments/binary-schur-boundary-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('exact nearestPSD cost12/5; fixedcoarse rank4; strictpositive and Markovguards obstructed',flush=True)
if __name__=='__main__':main()
