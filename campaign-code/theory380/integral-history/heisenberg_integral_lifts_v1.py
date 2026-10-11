from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json
D=Path(__file__).resolve().parent
def H(x,y):return(x[0]+y[0],x[1]+y[1],x[2]+y[2]+x[0]*y[1])
def lift(M,z,alpha=0,beta=0):
 A,B=M[0];C,E=M[1];a,b,c=z;det=A*E-B*C;q=A*C*a*(a-1)//2+B*E*b*(b-1)//2+B*C*a*b+alpha*a+beta*b
 return A*a+B*b,C*a+E*b,det*c+q
rows=[];vs=list(product(range(-2,3),repeat=3))
for M,alpha,beta in [([[1,1],[0,1]],0,0),([[2,1],[1,1]],1,0),([[2,1],[0,3]],0,1),([[1,2],[0,1]],0,1),([[0,-1],[1,0]],0,0)]:
 A,B=M[0];C,E=M[1];det=A*E-B*C;checks=0
 for z,w in product(vs,repeat=2):assert lift(M,H(z,w),alpha,beta)==H(lift(M,z,alpha,beta),lift(M,w,alpha,beta));checks+=1
 defect=[Q(alpha)-Q(A*C,2),Q(beta)-Q(B*E,2)];rows.append(dict(matrix=M,central_linear_choice=[alpha,beta],determinant=det,index=det*det,cocycle_checks=checks,contact_defect=list(map(str,defect)),some_integral_standard_contact_lift_exists=(A*C)%2==0 and(B*E)%2==0,standard_contact_preserved=defect==[0,0]))
out=dict(schema='Theory380IntegralHeisenbergLiftAndContactParity-v1',general_lift='F_M(a,b,c)=(Aa+Bb,Ca+Db,(AD-BC)c+AC binom(a,2)+BD binom(b,2)+BC ab+alpha a+beta b)',coefficient_ring='Z; alpha,beta integers',all_integral_lifts='Every lift fixing the supplied quotient M and central determinant differs by an integral linear form alpha a+beta b',contact_formula='F*theta=det(M)theta+(alpha-AC/2) da+(beta-BD/2) db, theta=dc-a db',contact_existence_criterion='AC and BD both even',index_formula='|det M|^2 when det M nonzero',rows=rows,property_T=False,original_Work2_graph_presentation_identified=False,all_nonabelian_integral_BCH=False,automatic_promotions=0)
(D/'heisenberg-integral-lifts-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('checks',sum(r['cocycle_checks']for r in rows))
