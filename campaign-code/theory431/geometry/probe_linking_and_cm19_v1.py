from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json
D=Path(__file__).parent;rows=[]
for g in [1,2,4,7]:
 d=matrix(ZZ,[[0,0,g],[-2*g,0,-g*g],[0,0,0]]);S,U,V=d.smith_form();assert U*d*V==S
 reps=U.inverse();dual_reps=V.transpose().inverse();lifts=V.change_ring(QQ)*diagonal_matrix(QQ,[1/S[0,0],1/S[1,1],0]);assert d*lifts==reps*diagonal_matrix(QQ,[1,1,0])
 pairing=lifts.transpose()*dual_reps;assert pairing[:2,:2]==diagonal_matrix(QQ,[QQ(1)/g,QQ(1)/(2*g)])
 orders=[g,2*g];rad=[]
 for a,b in product(range(g),range(2*g)):
  if QQ(a)/g in ZZ and QQ(b)/(2*g)in ZZ:rad.append([a,b])
 assert rad==[[0,0]]
 rows.append(dict(g=g,original_d=[list(map(int,r))for r in d],Smith_left=[list(map(int,r))for r in U],Smith_right=[list(map(int,r))for r in V],H1_representatives=[list(map(str,r))for r in reps[:,:2]],H3_dual_representatives=[list(map(str,r))for r in dual_reps[:,:2]],rational_Bockstein_lifts=[list(map(str,r))for r in lifts[:,:2]],linking_matrix_Q_mod_Z=[[str(pairing[a,b])for b in range(2)]for a in range(2)],orders=orders,radical=rad,perfect=True))
(D/'integral-linking-output-v1.json').write_text(json.dumps(dict(schema='Theory431IntegralCotangentLinking-v1',status='PASS',rows=rows,formula='lambda([x],[y])=<d_Q^-1 x,y> mod Z between TorH1(C) and TorH3(Cvee[-3]); in Smithbases diag(1/g,1/(2g))',orientation='Use the dual differential d^transpose and evaluation pairing; reversing the degree3 duality sign negates the linking pairing.',g0='d=0, no torsion and no inverse; reject nonzero linking formula',guards=['Changed cotangent-double receiver; not original6dimensional complex.','Free representatives and rational preimages retain original Smith transformations; no canonical Smithbasis claimed.','Linking does not create integral all-arity operations or geometric Floer comparison.'],automatic_promotions=0,root_adjudicated=False),indent=2)+'\n')
# Actual CM19 Jacobian H1 character decomposition; exact Galois Hodge tests.
Phi=set(range(1,10));U19=range(1,19);pairs=list(combinations(range(1,19),2));four=list(combinations(range(1,19),4))
h2=[a for a in pairs if all(sum((u*x)%19 in Phi for x in a)==1 for u in U19)]
h4=[a for a in four if all(sum((u*x)%19 in Phi for x in a)==2 for u in U19)]
opposite=[(j,19-j)for j in range(1,10)];prod4=sorted(tuple(sorted(a+b))for a,b in combinations(opposite,2));assert sorted(h2)==sorted(opposite)and sorted(h4)==prod4
sign=matrix(ZZ,[[1 if (u*j)%19 in Phi else -1 for j in range(1,10)]for u in range(1,10)]);assert sign.rank()==9
K=CyclotomicField(19);z=K.gen();cos=matrix(K,[[z**(a*j)+z**(-a*j)for j in range(9)]for a in range(1,10)]);assert cos.rank()==9
products=[(j,k)for j in range(9)for k in range(j,9)];product_matrix=matrix(K,[[cos[a,j]*cos[b,k]+cos[b,j]*cos[a,k]for a,b in combinations(range(9),2)]for j,k in products]);assert product_matrix.rank()==36
(D/'cm19-divisor-hodge-output-v1.json').write_text(json.dumps(dict(schema='Theory431ActualCM19LowDegreeHodgeClasses-v1',status='PASS',receiver='Actual Jacobian of y²=x19-a, a nonzero, characteristic0; CMtype1..9',degree2_Hodge_dimension=len(h2),degree4_Hodge_dimension=len(h4),degree2_characters=h2,degree4_characters=h4,CM_sign_matrix=[list(map(int,r))for r in sign],CM_sign_rank=9,Rosati_cosine_rank=int(cos.rank()),divisor_product_rank=int(product_matrix.rank()),divisor_product_count=45,explicit_divisor_formula='D_j=(1+rho^j)^*Theta-2Theta, j0..8; Rosati endomorphism rho^j+rho^-j',divisor_producers='Fixactualprincipaltheta; symmetric endomorphisms rho^j+rho^-j,j0..8 give9independent rationalNSclasses by polarization correspondence. Their45 degree-two monomials have rank36 and exhaust rationalHodgeH4; no individual selected36 subset is asserted.',stronger_claim_not_used='No arbitrary-power/all-degree theorem is needed or claimed.',literal_RM_target_H1_map_still_zero=True,remaining='Supply actual CH2 correspondence into the original marked receiver; internal algebraicity on the new donor does not identify that target or its period marking.',automatic_promotions=0,root_adjudicated=False),indent=2)+'\n');print('PASS torsion linking and actualCM19 Hodge2/4',len(h2),len(h4))
