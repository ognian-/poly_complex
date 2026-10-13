from pathlib import Path
from collections import Counter
from sage.all import *
import json
D=Path(__file__).parent;s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={'Counter':Counter};exec(s[s.index('def mons('):s.index('As={}')],ns);mons,pmul,mul,rels=[ns[k]for k in['mons','pmul','mul','rels']]
def kernel(d):
 mm,bs=mons(d),mons(d-2);cols=[mul({m:1},r)for r in rels for m in bs];A=matrix(ZZ,[[p.get(m,0)for p in cols]for m in mm]);return A,A.right_kernel_matrix().row_module().basis_matrix()
def multiplies(d,K0,K1,A1):
 maps=[]
 for u in mons(1):
  J=matrix.zero(ZZ,K1.nrows(),K0.nrows())
  for j,row in enumerate(K0.rows()):
   v=vector(ZZ,5*len(mons(d-2)))
   for ri in range(5):
    for h,m in enumerate(mons(d-3)):
     e,sg=pmul(u,m);v[ri*len(mons(d-2))+mons(d-2).index(e)]+=sg*row[ri*len(mons(d-3))+h]
   assert A1*v==0;J[:,j]=vector(ZZ,K1.row_module().coordinate_vector(v))
  maps.append(J)
 return maps
A7,K7=kernel(7);A8,K8=kernel(8);A9,K9=kernel(9);L8=multiplies(8,K7,K8,A8);L9=multiplies(9,K8,K9,A9);T8=block_matrix([L8]);T9=block_matrix([L9]);R8=T8.right_kernel_matrix().row_module().basis_matrix();R9=T9.right_kernel_matrix().row_module().basis_matrix();assert R8.nrows()==112
M=[]
for j in range(3):
 J=block_diagonal_matrix([((-1 if i!=j else 1)*L8[j])for i in range(3)])
 cols=J*R8.transpose();assert T9*cols==0
 M.append(matrix(ZZ,[R9.row_module().coordinate_vector(v)for v in cols.columns()]).transpose())
U=block_matrix([M]);smith=U.elementary_divisors();relation=U.right_kernel_matrix().row_module().basis_matrix();assert U*relation.transpose()==0
# Actual finite noncommutative endomorphism receiver: leftregular action on degrees0..9.
basis=sum([mons(d)for d in range(10)],[]);idx={m:i for i,m in enumerate(basis)};L=[]
for u in mons(1):
 m=matrix.zero(ZZ,len(basis),len(basis),sparse=True)
 for k,v in enumerate(basis):
  if sum(v)<9:z,sg=pmul(u,v);m[idx[z],k]=sg
 L.append(m)
assert all(L[i]*L[j]==-L[j]*L[i]for i in range(3)for j in range(i)) and all(m*m!=0 for m in L)
enc=lambda m:[[int(x)for x in r]for r in m.rows()]
(D/'signed-next-relations-v1.json').write_text(json.dumps(dict(schema='Theory398SignedRelationAction-v1',degree9_kernel_rank=K9.nrows(),degree9_relation_rank=R9.nrows(),multiplied_old112_generators=U.ncols(),image_rank=U.rank(),quotient_free=R9.nrows()-U.rank(),quotient_torsion=[abs(x)for x in smith if abs(x)>1],next_relation_rank=relation.nrows(),degree9_first_multiplication=[enc(m)for m in L9],next_relation_action=[enc(m)for m in M],kernel_basis=enc(R9),next_relations=enc(relation),noncommutative_receiver_dimension=len(basis),coefficient_faithfulness='Thetruncatedskewpolynomialringthroughdegree9 actsfaithfullyonitselfbyleftmultiplication: L_p(1)=p. Itsxysignandnonzerosquaresareexact. Truncationisknown,so thisisnotafaithfulfinite-dimensionalrepresentationoftheuntruncatedring.',guards=['LEFTcoefficientorderretained, nofielddivision','Ordinarygradedcommutativecupringobstructionpersists','Originaldegree4torsionobserverandgeometricattachingrealizationremainseparate'],automatic_promotions=0),indent=2,default=int)+'\n');print('S9',K9.nrows(),'R9',R9.nrows(),'image',U.rank(),'tors',[x for x in smith if abs(x)>1],'next',relation.nrows(),'Enddimension',len(basis),flush=True)
