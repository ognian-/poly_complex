from pathlib import Path
from collections import Counter
from sage.all import *
import json
D=Path(__file__).parent;s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={'Counter':Counter};exec(s[s.index('def mons('):s.index('As={}')],ns);mons,pmul,mul,rels=[ns[k]for k in['mons','pmul','mul','rels']]
def kernel(d):
 mm,bs=mons(d),mons(d-2);cols=[mul({m:1},r)for r in rels for m in bs];A=matrix(ZZ,[[p.get(m,0)for p in cols]for m in mm]);return A,A.right_kernel_matrix().row_module().basis_matrix()
def multiplies(d,K0,K1,A1):
 maps=[]; RM1=K1.row_module()
 for u in mons(1):
  J=matrix.zero(ZZ,K1.nrows(),K0.nrows())
  for j,row in enumerate(K0.rows()):
   v=vector(ZZ,5*len(mons(d-2)))
   for ri in range(5):
    for h,m in enumerate(mons(d-3)):
     e,sg=pmul(u,m);v[ri*len(mons(d-2))+mons(d-2).index(e)]+=sg*row[ri*len(mons(d-3))+h]
   assert A1*v==0;J[:,j]=vector(ZZ,RM1.coordinate_vector(v))
  maps.append(J)
 return maps
A8,K8=kernel(10);print('K9',flush=True);A9,K9=kernel(11);print('K11',flush=True);A10,K10=kernel(12);print('K12',flush=True);L9=multiplies(11,K8,K9,A9);L10=multiplies(12,K9,K10,A10);T9=block_matrix([L9]);T10=block_matrix([L10]);R9=T9.right_kernel_matrix().row_module().basis_matrix();R10=T10.right_kernel_matrix().row_module().basis_matrix();assert R9.nrows()==280
M=[];RM10=R10.row_module()
for j in range(3):
 J=block_diagonal_matrix([((-1 if i!=j else 1)*L9[j])for i in range(3)])
 cols=J*R9.transpose();assert T10*cols==0
 M.append(matrix(ZZ,[RM10.coordinate_vector(v)for v in cols.columns()]).transpose())
U=block_matrix([M]);print('exact next action constructed',U.dimensions(),flush=True);smith=U.elementary_divisors();print('Smith done',flush=True);relation=U.right_kernel_matrix().row_module().basis_matrix();print('next relation kernel done',flush=True);assert U*relation.transpose()==0
# Actual finite noncommutative endomorphism receiver: leftregular action on degrees0..11.
basis=sum([mons(d)for d in range(13)],[]);idx={m:i for i,m in enumerate(basis)};L=[]
for u in mons(1):
 m=matrix.zero(ZZ,len(basis),len(basis),sparse=True)
 for k,v in enumerate(basis):
  if sum(v)<12:z,sg=pmul(u,v);m[idx[z],k]=sg
 L.append(m)
assert all(L[i]*L[j]==-L[j]*L[i]for i in range(3)for j in range(i)) and all(m*m!=0 for m in L)
enc=lambda m:[[int(x)for x in r]for r in m.rows()]
(D/'signed-degree12-relations-v1.json').write_text(json.dumps(dict(schema='Theory401SignedRelationAction-v1',degree12_kernel_rank=K10.nrows(),degree12_relation_rank=R10.nrows(),multiplied_old280_generators=U.ncols(),image_rank=U.rank(),quotient_free=R10.nrows()-U.rank(),quotient_torsion=[abs(x)for x in smith if abs(x)>1],next_relation_rank=relation.nrows(),degree12_first_multiplication=[enc(m)for m in L10],next_relation_action=[enc(m)for m in M],kernel_basis=enc(R10),next_relations=enc(relation),noncommutative_receiver_dimension=len(basis),coefficient_faithfulness='Thetruncatedskewpolynomialringthroughdegree12 actsfaithfullyonitselfbyleftmultiplication: L_p(1)=p. Itsxysignandnonzerosquaresareexact. Truncationisknown,so thisisnotafaithfulfinite-dimensionalrepresentationoftheuntruncatedring.',guards=['LEFTcoefficientorderretained, nofielddivision','Ordinarygradedcommutativecupringobstructionpersists','Originaldegree4torsionobserverandgeometricattachingrealizationremainseparate'],automatic_promotions=0),indent=2,default=int)+'\n');print('S9',K10.nrows(),'R10',R10.nrows(),'image',U.rank(),'tors',[x for x in smith if abs(x)>1],'next',relation.nrows(),'Enddimension',len(basis),flush=True)
