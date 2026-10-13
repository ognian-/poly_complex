from sage.all import *
from collections import Counter
from pathlib import Path
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={'Counter':Counter};exec(s[s.index('def mons('):s.index('As={}')],ns);mons,pmul,mul,rels=[ns[k]for k in['mons','pmul','mul','rels']]
def ker(d):
 mm,bs=mons(d),mons(d-2);cols=[mul({m:1},r)for r in rels for m in bs];A=matrix(ZZ,[[p.get(m,0)for p in cols]for m in mm]);return A,A.right_kernel_matrix().row_module().basis_matrix()
A11,K11=ker(11);A12,K12=ker(12);print('kernels',K11.nrows(),K12.nrows(),flush=True);maps=[]
for u in mons(1):
 J=matrix.zero(ZZ,5*len(mons(10)),K11.nrows())
 for j,row in enumerate(K11.rows()):
  for ri in range(5):
   for h,m in enumerate(mons(9)):
    e,sg=pmul(u,m);J[ri*len(mons(10))+mons(10).index(e),j]+=sg*row[ri*len(mons(9))+h]
 maps.append(J)
U=block_matrix([maps]);assert A12*U==0;image=U.column_module();assert image==K12.row_module();print('firstmultiples saturated',U.dimensions(),flush=True)
old=json.load(open('campaign-code/theory400/integral-history/signed-next-relations-v1.json'));L=[matrix(ZZ,a)for a in old['degree11_first_multiplication']];oldrels=matrix(ZZ,old['kernel_basis']);second=[]
for j in range(3):
 M=block_diagonal_matrix([((-1 if i!=j else 1)*L[j])for i in range(3)]);V=M*oldrels.transpose();assert U*V==0;second.append(V)
V=block_matrix([second]);K=U.right_kernel_matrix();print('nextkernel',K.nrows(),flush=True);assert V.column_module()==K.row_module();print('secondmultiples saturated',V.dimensions(),flush=True);next_rank=V.ncols()-K.nrows()
enc=lambda m:[[int(x)for x in r]for r in m.rows()]
res={'schema':'Theory401SignedDegree12AmbientAction-v1','degree12_coefficient_kernel_rank':K12.nrows(),'degree12_relation_rank':K.nrows(),'old280_multiplied_generators':V.ncols(),'old_relations_span_integrally':True,'quotient_torsion':[],'next_relation_rank':next_rank,'first_ambient_action':enc(U),'second_ambient_action':enc(V),'new_relation_basis':enc(K),'next_relation_basis_status':'Rank488 follows exactly from the352-rank saturated image inZ^591 and freeness of integer submodules; explicit next-kernel basis calculation was interrupted and is not asserted.','coefficient_matrix':enc(A12),'faithful_regular_truncation_dimension':binomial(15,3),'method':'Use the literal LEFT monomial bases and ambient integral columns. Exact equality of integer column modules, rather than field rank, proves saturation. This avoids repeated basis inversions without changing the coefficient ring.','guards':['Degree12 bounded receiver, not an untruncated minimal resolution.','Original degree4 torsion and ordinary graded-commutative geometric cup mismatch persist.','No field division or exterior square-zero substitution is used.'],'automatic_promotions':0};(D/'signed-degree12-rank-only-proposal-v1.json.gz').write_bytes(gzip.compress((json.dumps(res,sort_keys=True,default=int)+'\n').encode(),mtime=0));print('DONE',K12.nrows(),K.nrows(),next_rank,flush=True)
