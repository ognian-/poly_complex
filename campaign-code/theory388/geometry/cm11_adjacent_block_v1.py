from sage.all import *
from pathlib import Path
from itertools import combinations,combinations_with_replacement,product
import json,gzip,sys,time,hashlib
sys.path.insert(0,'campaign-code/theory385/geometry');import cm11_blocks_v1 as old
P=Path(__file__).parent;t=time.time();wedge=old.wedge
L=[old.form(M,0) for M in old.D];R=[old.form(M,10)for M in old.D];P12=[old.cross(0,1,k)for k in range(10)];P13=[old.cross(0,2,k)for k in range(10)];P23=[old.cross(1,2,k)for k in range(10)]
cols=[wedge(wedge(a,b),c)for a in L for b in R for c in P13]
cols += [wedge(wedge(a,b),c)for a in L for b in P12 for c in P23]
cols += [wedge(wedge(a,b),c)for a,b in combinations_with_replacement(P12,2)for c in P13]
labels=[I+tuple(10+j for j in J)+(20+k,)for I in combinations(range(10),3)for J in combinations(range(10),2)for k in range(10)];loc={v:i for i,v in enumerate(labels)};rows=[{}for _ in labels]
for j,col in enumerate(cols):
 for I,v in col.items():rows[loc[I]][j]=int(v)
weights=lambda d:[tuple(int(i in c)-int(9-i in c)for i in range(5))for c in combinations(range(10),d)]
dim=sum(all(a[i]+b[i]+c[i]==0 for i in range(5))for a,b,c in product(weights(3),weights(2),weights(1)))
piv={};ids=[]
for i,row in enumerate(rows):
 x=sum(1<<j for j,v in row.items()if v%2)
 while x:
  j=x.bit_length()-1
  if j in piv:x^=piv[j]
  else:piv[j]=x;ids.append(i);break
print('matrix',len(rows),len(cols),'weight',dim,'mod2',len(ids),time.time()-t,flush=True)
M=matrix(ZZ,len(ids),len(cols),{(i,j):v for i,r in enumerate(ids)for j,v in rows[r].items()})
S,U,V=M.smith_form();ds=[abs(int(S[i,i]))for i in range(len(ids))];assert ds==[1]*dim
W=V[:,:dim]*U;assert M*W==1
A=matrix(ZZ,len(rows),len(cols),{(i,j):v for i,r in enumerate(rows)for j,v in r.items()},sparse=True)
# Full reconstruction in blocks avoids a giant dense intermediate.
sha=hashlib.sha256()
for i in range(0,A.nrows(),200):
 Q=A[i:i+200,:];B=Q*W;assert B*M==Q;sha.update(str(B).encode())
# Exterior local straightening is sorting the degree-one indices; overlap abc checks
# both orders, repeated index annihilates; no division of an ordinary square.
overlap=[]
for n in [3,4]:
 for inds in product(range(4),repeat=n):
  def reduce_word(v,left):
   v=list(v);sign=1
   while True:
    bad=[i for i in range(len(v)-1)if v[i]>=v[i+1]]
    if not bad:return sign,tuple(v)
    i=bad[0]if left else bad[-1]
    if v[i]==v[i+1]:return 0,()
    v[i],v[i+1]=v[i+1],v[i];sign=-sign
  assert reduce_word(inds,True)==reduce_word(inds,False)
  overlap.append(inds)
# Actual overlap of divisor forms across old411 and new321: all ternary association
# and swap orders reduce to the same integer exterior vector.
a,b,c=L[1],P12[2],P23[3];assert wedge(wedge(a,b),c)==wedge(a,wedge(b,c))==wedge(wedge(c,a),b)
out=dict(schema='theory388-CM11-adjacent321-v1',degrees=[3,2,1],shape=[len(rows),len(cols)],rank=dim,smith=ds,selected_rows=ids,integer_right_inverse=[[int(x)for x in r]for r in W],all_rows_reconstructed=True,reconstruction_digest=sha.hexdigest(),overlap_words_checked=len(overlap),ordinary_factorials_retained=True,local_rewrite='oriented exterior sorting and repeat-index annihilation, applied before ordinary divisor-product expansion',global_divisor_straightening=False,all_power_statement=False,automatic_promotions=0,seconds=time.time()-t)
(P/'CM11-adjacent321-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0))
(P/'CM11-adjacent321-result-v1.json').write_text(json.dumps({k:v for k,v in out.items()if k not in ['integer_right_inverse','selected_rows','smith']},indent=2)+'\n');print('PASS',dim,time.time()-t,flush=True)
