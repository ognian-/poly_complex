"""Unchanged hierarchical conditional-expectation heat has fixed positive-time support."""
from sage.all import QQ,matrix,vector
from pathlib import Path
import json
D=Path(__file__).parent
def E0(A):return matrix.diagonal(QQ,[sum(A[i,i]for i in B)/2 for B in [[0,1],[0,1],[2,3],[2,3]]])
def E1(A):return matrix.diagonal(QQ,A.diagonal())
rows=[]
for vec in [[1,2,0,0],[1,2,3,4],[0,0,1,1]]:
 v=vector(QQ,vec);rho=v.column()*v.row()/v.dot_product(v);ref=E0(rho)
 for z in [QQ(1)/2,QQ(1)/3,QQ(9)/10]:
  T=(1-z)*ref+(z-z**3)*E1(rho)+z**3*rho
  assert T.rank()==ref.rank() and (T-(1-z)*ref).is_positive_semidefinite()
  rows.append({'initial_vector':vec,'exp_negative_time':str(z),'initial_support_rank':int(rho.rank()),'positive_time_support_rank':int(T.rank()),'E0_reference_support_rank':int(ref.rank()),'positive_reference_floor_coefficient':str(1-z)})
out={'schema':'Theory401OriginalHierarchicalSupportFilling-v1','tests':[35,34,62],'rows':rows,'actual_generator':'Unchanged increasing-filtration AF conditional-expectation generator A=sum_n lambda_n(E_n-E_(n-1)), with0<lambda1<lambda2<...->infinity; original fine or specified block levels retain their ownlambda andE0.','semigroup_identity':'T_t=(1-exp(-t lambda1))E0+sum_(n>=1)(exp(-t lambda_n)-exp(-t lambda_(n+1)))E_n, t>0. Coefficients are nonnegative and sum1. The same identity holds for original increasing unbounded Bernstein/Gamma clock Phi(lambda_n).','support_theorem':'For a positive normal densityrho, P=supp(E0rho) lies inN0. Faithful state preservation givesrho=P rho P; bimodularity then givesEnrho=P Enrho P. The strictly positive E0 coefficient yields supp(T_t rho)=P for everyt>0. Hence this unchangedhierarchical generator cannotproduce the genuinelyrotating positive-time support of Theory400 changedHamiltonianexample.','conditional_entropy':'Use the unchanged referenceE0rho onits fixed support and the source finite-entropy extension. The support theorem removes a moving-reference ambiguity; it alone doesnot establish everyentropy-production domain or endpoint equality.','hostile_controls':['T0 mayhave strictsmaller support; positive-time supportstability doesnot include t0.','A Hamiltonian extension that failscommutation with thefixed filtration changes thegenerator and isoutside this theorem.','A nonnested or nonsymmetricPFmodule mustsupply its ownsupportargument.'],'next':'Prove the original hierarchical relative-production identity on non-Lp initialstates using the fixed positive-time support and exacttailuniformintegrability; separatelyidentify anynonhierarchicalPFcomparison.','automatic_promotions':0,'native_ports':0}
(D/'original-support-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('support examples',len(rows))
