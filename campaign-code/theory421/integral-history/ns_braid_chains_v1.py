from sage.all import *
from pathlib import Path
from collections import defaultdict
import json,gzip
D=Path(__file__).parent;data=json.load(gzip.open('campaign-code/theory419/root/marking/ns-cellular-prym-matrices-v1.json.gz','rt'));J=matrix(ZZ,data['cover']['intersection']);pending=list(identity_matrix(ZZ,98).rows());pairs=[]
while pending:
 found=next(((i,j)for i,a in enumerate(pending)for j,b in enumerate(pending)if j>i and abs(a*J*b)==1),None);assert found
 i,j=found;a,b=pending[i],pending[j];b=(a*J*b)*b;pairs.append((a,b));pending=[x-(x*J*b)*a+(x*J*a)*b for k,x in enumerate(pending)if k not in [i,j]]
T=matrix(ZZ,[v for p in pairs for v in p]);Std=block_diagonal_matrix(*[matrix(ZZ,[[0,1],[-1,0]])for _ in pairs]);assert T*J*T.T==Std and abs(T.det())==1
# Actual source two-strand surface braid relation sigma b sigma a sigma = a sigma b.
zero=tuple([0]*98)
def mul(u,v):return (u[0]+v[0]+int(vector(ZZ,u[1])*J*vector(ZZ,v[1])),tuple(x+y for x,y in zip(u[1],v[1])))
def inv(u):return(-u[0],tuple(-x for x in u[1]))
unit=(0,zero);sigma=(1,zero)
def encode(u):return [u[0],list(u[1])]
rows=[]
for h,(a,b)in enumerate(pairs):
 gen=[sigma,(0,tuple(a)),(0,tuple(b))];word=[1,3,1,2,1,-3,-1,-2];cur=unit;fox=[]
 for letter in word:
  g=gen[abs(letter)-1]
  if letter>0:fox.append((abs(letter)-1,cur,1));cur=mul(cur,g)
  else:cur=mul(cur,inv(g));fox.append((abs(letter)-1,cur,-1))
 assert cur==unit
 # Left-module Fox boundary sum c(g−1); test free regular coefficient at changed basis label.
 base=(3,tuple((i%3)-1 for i in range(98)));boundary=defaultdict(int)
 for j,c,sign in fox:
  boundary[mul(mul(c,gen[j]),base)]+=sign;boundary[mul(c,base)]-=sign
 assert all(v==0 for v in boundary.values())
 rows.append(dict(handle=h,word=word,Fox_terms=[[j,encode(c),s]for j,c,s in fox],D1D2_zero=True))
# Forgetting sigma's coefficient makes the source SCR relation fail centrally by2.
a,b=pairs[0];bad=mul((0,tuple(b)),(0,tuple(a)));other=mul((0,tuple(a)),(0,tuple(b)));assert other[0]-bad[0]==2
out=dict(schema='Theory421NSActualBraidRelationChains-v1',status='PASS',automatic_promotions=0,source='Blanchet2401.04477v3 Proposition1/SCR and equations2,3, read from frozenHTML.',actual_receiver='2-strand configuration on disk-punctured actualNS genus49 curve, full98 markedcup transported by explicit unimodular matrix.',symplectic_basis_rows=[list(map(int,r))for r in T.rows()],transformed_intersection=[list(map(int,r))for r in Std.rows()],handle_relations=rows,relation_count=len(rows),coefficient_variance='Use left Fox chains with left regular coefficients. For source right-cover complex use involution g→g^-1 before tensoring; this is explicit variance conversion, not an unmarked identification.',hostile_forgetting_braid_central_generator_error=2,proof='Integral symplectic Gram-Schmidt keeps all98 original coordinates. For each pair aJb=1, source SCR images are both(2,a+b). Fox sum telescopes to r−1=0, giving49 actual twisted2cell boundary maps overZ[Heis(Z,J)] and any finite quotient. No huge regular matrix is materialized.',remaining='Full surface braid presentation/gluing, actual tether paths and BM chain compression/homology remain. The49source relationdisks do not identify originalV/K/L/16sign/84/175 marks. Root25C25 holomorphic forms are genuine geometric inputs but lack their period/cup matrix against these98cycles.')
(D/'ns-braid-chains-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS49 actualNS source SCR relation chains')
