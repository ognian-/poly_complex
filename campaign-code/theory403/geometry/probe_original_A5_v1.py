from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;F=GF(3);R=PolynomialRing(F,'x');x=R.gen();f=x**5-1
# Coefficient convention: C_{i,j}=coefficient x^(3j-i), p-inverse roots trivial inF3.
C=matrix(F,2,2,lambda i,j:f[3*(j+1)-(i+1)]);assert C.rank()==1 and C*C==0
Ns=[]
for n in [1,2,3,4]:
 K=GF(3**n,'a');N=1
 for t in K:
  v=t**5-1;N+=1 if not v else 2 if v.is_square() else 0
 Ns.append(int(N))
powers=[3**(i+1)+1-Ns[i]for i in range(4)];S=PolynomialRing(QQ,'T');T=S.gen();coeff=[QQ(1)]
for k in range(1,5):coeff.append(-sum(coeff[k-j]*powers[j-1]for j in range(1,k+1))/k)
poly=sum(coeff[i]*T**(4-i)for i in range(5));assert poly==T**4+9
out={'schema':'Theory403OriginalA5Characteristic3Tower-v1','receiver':'A5=J(C5), C5:y²=x5-1, smoothZ3model with discriminant prime to3','Cartier_ordered_basis':['dx/y','x dx/y'],'Cartier_matrix':[list(map(int,r))for r in C.rows()],'Cartier_rank':1,'nilpotence':2,'point_counts_F3n':Ns,'Weil_polynomial':str(poly),'Newton_slopes':['1/2']*4,'A5_3n':'Alltorsion connected, finiteflat rank3^(4n); height4 dimension2 formalgroup.','actual_cotangent_complex':'For actual formal[p^n] coordinate equations f_n=(f_n1,f_n2), L(R_n/F3)=[R_n² --0--> R_n²] in degrees-1,0. This follows regularsequence and d[p^n]=0, not a guessed monomial model.','transition':'R_n->R_(n+1) via[p]; conormal sends f_n basis to f_(n+1) basis exactly byformalgroupcomposition, hence identity; map onOmega iszero.','level3_length':81,'level9_length':6561,'nearby_rank_prime_to3_level9':6561,'reduced_nearby_rank':6560,'original95_filtered_cup_recorder':False,'full_inertia_representation':False,'physical_Witt_solid_map':False,'formal_coordinate_series_computed':False,'automatic_promotions':0}
(P/'original-A5-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS originalA5 C5 Cartier and Weil',poly,flush=True)
