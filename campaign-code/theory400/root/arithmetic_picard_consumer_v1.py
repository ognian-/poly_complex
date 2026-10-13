from pathlib import Path
import json,gzip,hashlib
from sage.all import QQ,ZZ,GF,matrix,vector
D=Path(__file__).parent;F=GF(5)
p=D.parent/'integral-history/outer-fox-and-relation-disks-v1.json.gz';x=json.load(gzip.open(p,'rt'))
a=json.load(open(D/'adjoint-picard-output-v1.json'));T=matrix(F,a['orbit'])
ms=[matrix(QQ,2,2,z) for z in x['actual_original_generators']]
C=matrix(F,3,22)
for j,m in enumerate(ms):
 v=(m-matrix.identity(QQ,2))/5
 C[:,j]=vector(F,[v[0,0],v[0,1],v[1,0]])
 assert F(v.trace())==0
assert C.rank()==3
basis=[matrix(F,[[1,0],[0,-1]]),matrix(F,[[0,1],[0,0]]),matrix(F,[[0,0],[1,0]])]
def coords(v):return vector(F,[v[0,0],v[0,1],v[1,0]])
def ad(g):return matrix(F,3,3,lambda i,j:coords(g*basis[j]*g.inverse())[i])
print(x['outer_actions'][0].keys(),flush=True)
rows=[]
for row in x['outer_actions']:
 g=matrix(F,2,2,row['quotient_matrix'])
 words=row['outer22words']
 if words is None:raise ValueError('word field required')
 # Inspect schema once; preserve literal word semantics.
 aug=matrix(F,22,22)
 for j,w in enumerate(words):
  if isinstance(w,dict):w=w['word']
  for k in w:aug[abs(k)-1,j]+=1 if k>0 else -1
 assert C*aug==ad(g)*C
 assert T*C*aug==T*ad(g)*C
 rows.append(dict(g=list(map(int,g.list())),all22word_images_equivariant=True))
raw=p.read_bytes();out=dict(schema='Theory400OriginalArithmeticToPicard-v1',automatic_promotions=0,source=dict(path=str(p),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),original_group='ker(SL2(Z[1/2])->SL2(F5)) with original22generators31relations',character_matrix=[[int(z) for z in r] for r in C.rows()],character_rank=int(C.rank()),actual_geometric_receiver='Pic0(C11^12/F9)[5]',map='n→iota((n-I)/5 mod5)',all120_outer_actions=rows,group_homomorphism='For n,m congruentI mod5, (nm-I)/5=(n-I)/5+(m-I)/5 mod5; denominators are powers2.',inner_section_defect_killed='Conjugation byN is trivial on its additive first-congruence quotient, so the geometric action factors throughSL2(F5). This does not supply higher coherent homotopies of the original chain complex.',F3_norm_zero=True,Q_cycle_class_zero=True,original_state_cup_clock_map=False,native_composable=False,whole_parent_closed=False)
p=D/'arithmetic-picard-output-v1.json';assert not p.exists();p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS original22generators,all120outer actions→actual12factor Picard adjoint3')
