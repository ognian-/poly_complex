from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;R=PolynomialRing(QQ,'x');x=R.gen();C=HyperellipticCurve(x**11-1)
T=zero_matrix(QQ,10)
for j in range(1,6):T[j-1,j-1]=1;T[10-j,4+j]=QQ(11-2*j)/4
J=block_matrix(QQ,[[zero_matrix(QQ,5),identity_matrix(QQ,5)],[-identity_matrix(QQ,5),zero_matrix(QQ,5)]])
Jmw=T.inverse().transpose()*J*T.inverse()
assert all(Jmw[i,9-i]==QQ(4)/(9-2*i) for i in range(10))
# Exact differential identity for the retained Cech functions y/(2*x^j).
identities=[]
for j in range(1,6):
 # df_j/2=((11-2j)/4*x^(10-j)+j/2*x^(-j-1))*dx/y
 identities.append({'j':j,'cech_function':f'y/(2*x^{j})','affine_form':f'{QQ(11-2*j)/4}*x^{10-j}dx/y','infinity_form':f'-{QQ(j)/2}*x^{-j-1}dx/y','cup_alpha_j':1})
results=[];mats=[]
for prec in[8,12]:
 M=C.matrix_of_frobenius(3,prec=prec);F=T.change_ring(M.base_ring()).inverse()*M*T.change_ring(M.base_ring());mats.append(F)
 def minval(A):return min(v.valuation()for v in A.list())
 integral=minval(F)>=0;V=3*F.inverse();cup=F.transpose()*J*F-3*J
 expected=M.charpoly().parent()([243,0,0,0,0,24,0,0,0,0,1]);cp=M.charpoly()-expected
 assert integral and minval(V)>=0
 assert minval(cup)>=prec-3
 assert min((c.valuation()for c in cp.coefficients()),default=Infinity)>=prec-2
 nz=[]
 for i in range(10):
  nz.append([{'row':j,'value':str(F[j,i]),'valuation':int(F[j,i].valuation())}for j in range(10)if F[j,i]])
 results.append({'precision':prec,'F_columns':nz,'F_integral':bool(integral),'V_integral':True,'cup_defect_valuation':str(minval(cup)),'charpoly_defect_valuation':str(min((c.valuation()for c in cp.coefficients()),default=Infinity)),'F_first5_divisible_by3':minval(F.matrix_from_columns(range(5)))>=1})
assert min(v.valuation()for v in (mats[0]-mats[1]).list())>=6
out={'schema':'Theory399ActualCM11CechGauge-v1','actual_curve':'y^2=x^11-1 over Z3','actual_two_opens':'U0=C minus infinity; Uinfty=C minus x=0; on Uinfty t=1/x,s=y/x^6, s^2=t-t^12','cech_to_MW_matrix':[list(map(str,r))for r in T.rows()],'cech_representatives':identities,'cup_matrix':[list(map(int,r))for r in J.rows()],'MW_cup_matrix':[list(map(str,r))for r in Jmw.rows()],'results':results,'precision_stability_mod3^6':True,'integral_basis_argument':'Five regular differentials plus five explicit Cech cocycles with perfect unit cup; Hodge quotient generators checked by pole orders and Serre residues. This is a declared geometric marking.','authority':'Exact written integral deRham marking; finite precision backend reconstruction of Frobenius, not formal exact p-adic proof or equality with every older unspecified marking.','original_physical_state_chain_map':False,'automatic_promotions':0}
(P/'cm11-cech-gauge-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual Cech gauge, perfect cup, integral F/V, two precisions')
