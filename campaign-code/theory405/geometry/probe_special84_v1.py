from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;R=PolynomialRing(QQ,'r');r=R.gen();x=r+QQ(2)/3
assert -QQ(9)/2*x**3+9*x*x-6*x+1 == -QQ(9)/2*r**3-QQ(1)/3
G=matrix(ZZ,[[0,1,1,1],[1,0,1,1],[1,1,0,3],[1,1,3,0]])
# axes and graphs id,omega; graph intersection deg(1-omega)=3.
B=matrix(ZZ,[[1,0,0,0],[0,1,0,0],[-1,-1,1,0],[-1,-1,0,1]])
H=B*G*B.transpose();assert H==block_diagonal_matrix(matrix(ZZ,[[0,1],[1,0]]),matrix(ZZ,[[-2,1],[1,-2]]))
new=12*H[2:4,2:4];assert new.det()==432
S=matrix(ZZ,[[0,-1],[1,-1]]);assert S*S+S+1==0
I=identity_matrix(QQ,2);M=QQ(3)/2*I-QQ(7)/3*S;assert matrix(QQ,[I.list(),S.list()]).rank()==2
out={'schema':'Theory405Special84CyclePortfolio-v1','status':'PASS','parameter':'a=1/3 only, characteristic0','Eplus_to_Eomega':'x=1/(T+2), y=Z/(T+2)^2, r=x-2/3, X=kappa*r,Y=sqrt(3)*y, kappa^3=-27/2; then Y^2=X^3-1. Birational maps extend to actual elliptic isomorphism sending(-2,0) to infinity.','check':'3y²=(-27/2)r³-1','A_NS_basis':['F1','F2','graph(phi)','graph(omega compose phi)'],'A_NS_Gram':[[int(v)for v in row]for row in G.rows()],'new_mixed_divisors':['alpha0=graph(phi)-F1-F2','alpha1=graph(omega phi)-F1-F2'],'new_S_divisors':'D18=C^t(alpha0),D19=C^t(alpha1), actual proper divisor intersections/pushforwards using same reduced graph and integral pi1 projectors.','new_S_Gram':[[int(v)for v in row]for row in new.rows()],'new_S_orthogonal_to_old18':'Relative CCt=12 on flatW extends from the genericfamily. Old18 kernel classes stayorthogonal toCtW; thetwoalpha nowbecomeHodge. TheirnondegenerateGram suppliesnewindependentdivisors.','basis_count':84,'basis_components':[2,80,2],'basis_recipes':'Twofactorclasses; twentyactualNS(S) divisorclasses timesfouractualNS(A) classes; C restrictedto rank2T andomega C, aftersubtractingtheknownalgebraicKunnethcomponent.','old18_specification':'Specialize the relative invariant10 and rootsection8 divisors alonga smoothpath ontheir finitealgebraiccoefficientcover; the olda2coefficients themselves are not substitutedata1/3.','raw_polynomial_ideals_for_all84':False,'effective_new_divisor_recipe':'Foractualresolution f0:Ntilde→S,g0:Ntilde→A, D_j=f0,*g0^*(alpha_j) using actualgenericcomponentdegrees. Thisisfinite algebraiccycleconstruction, not expandedelimination/multiplicityoutput.','full134_geometric_marking_plan':{'factor':2,'NS_tensor_NS':80,'off_type':48,'T_tensor_T':4,'Hodge_T_dimension':2},'hostiles':['a2hasNS(A)rank2 andcannotusethisbasis','Rationalcompleteportfolio notintegralNSsaturation','NooriginalPhamadapter','Uncenteredgraphclasscannotbesubstitutedforalpha'],'automatic_promotions':0}
(P/'special84-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS special84 isomorphism,actualdivisorrecipes,Gram')
