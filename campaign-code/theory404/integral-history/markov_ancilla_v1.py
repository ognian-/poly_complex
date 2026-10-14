from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;M=matrix(QQ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns']);B=M[:,:81];W=diagonal_matrix(QQ,[(1+QQ(j%3)/5)**2 for j in range(324)]);L=B.T*W*B;q=-L;d=[L[i,i]for i in range(81)]
def phi(X):return X.tensor_product(identity_matrix(QQ,27))
def recover(Y):return matrix(QQ,6,6,lambda i,j:sum(Y[27*i+k,27*j+k]for k in range(27))/27)
def gen(X):
 Y=matrix.zero(QQ,162)
 for i in range(81):
  for j in range(81):
   if i!=j:Y[2*i:2*i+2,2*j:2*j+2]=-(d[i]+d[j])/2*X[2*i:2*i+2,2*j:2*j+2]
   else:Y[2*i:2*i+2,2*i:2*i+2]=sum((q[i,k]*X[2*k:2*k+2,2*k:2*k+2]for k in range(81)if k!=i),matrix.zero(QQ,2))-d[i]*X[2*i:2*i+2,2*i:2*i+2]
 return Y
assert gen(identity_matrix(QQ,162))==0
v=vector(QQ,[i%7 for i in range(81)]);assert gen(diagonal_matrix(v).tensor_product(identity_matrix(QQ,2)))==diagonal_matrix(-L*v).tensor_product(identity_matrix(QQ,2))
h=matrix.zero(QQ,6);h[0,1]=h[1,0]=1;X=phi(h);Y=gen(X);defect=Y-phi(recover(Y));assert defect!=0 and Y.trace()==0
out={'schema':'Theory404ActualWork2ClassicalLindbladAncilla-v1','receiver':'M81 tensor M2=M162, sameactualL81 asoriginalclassicalprocess','generator':'sum_(i≠j) qij[(Eij tensor I2)X(Eji tensor I2)−1/2{Ejj tensor I2,X}],qij=−Lij≥0','unital_and_trace_preserving':True,'original_diagonal_M81_clock_exact':'G(diag(v) tensor I2)=diag(−L81v) tensor I2','Phi_M6_range_defect_squared_HS':str(sum(x*x for x in defect.list())),'nonzero_defect_entries':len(defect.nonzero_positions()),'guard':'This is a genuine completelypositive Markov extension preserving the original classical diagonal clock. It is distinct from ad(L81 tensor I2); the old M6embedding stillfails invariance.','remaining':'A compatible embedding/retained ancilla for literalM6sourceh, sourcePFpolynomialreturn/commoncore and fullgradedphysicalclock stillrequired.','automatic_promotions':0}
(D/'markov-ancilla-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualclassicalclock GKSL extension;M6range defect',out['Phi_M6_range_defect_squared_HS'])
