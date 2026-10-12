"""New A^3 multidegree (4,1,1), exact integral coordinate splitting."""
from sage.all import *
from pathlib import Path
from itertools import combinations,combinations_with_replacement,product
import json,gzip,sys,time
sys.path.insert(0,'campaign-code/theory385/geometry');import cm11_blocks_v1 as old
P=Path(__file__).parent;t=time.time();wedge=old.wedge
L=[old.form(M,0) for M in old.D];P12=[old.cross(0,1,k)for k in range(10)];P13=[old.cross(0,2,k)for k in range(10)];P23=[old.cross(1,2,k)for k in range(10)]
cols=[wedge(wedge(a,b),c)for a,b in combinations_with_replacement(L,2)for c in P23]
cols += [wedge(wedge(a,b),c)for a in L for b in P12 for c in P13]
labels=[I+(10+j,20+k)for I in combinations(range(10),4)for j,k in product(range(10),repeat=2)];loc={v:i for i,v in enumerate(labels)};rows=[{}for _ in labels]
for j,col in enumerate(cols):
 for I,v in col.items():rows[loc[I]][j]=int(v)
weights=lambda d:[tuple(int(i in c)-int(9-i in c)for i in range(5))for c in combinations(range(10),d)]
dim=sum(all(a[i]+b[i]+c[i]==0 for i in range(5))for a,b,c in product(weights(4),weights(1),weights(1)))
piv={};ids=[]
for i,row in enumerate(rows):
 x=sum(1<<j for j,v in row.items()if v%2)
 while x:
  j=x.bit_length()-1
  if j in piv:x^=piv[j]
  else:piv[j]=x;ids.append(i);break
print('matrix',len(rows),len(cols),'weight',dim,'mod2',len(ids),flush=True)
M=matrix(ZZ,len(ids),len(cols),{(i,j):v for i,r in enumerate(ids)for j,v in rows[r].items()})
S,U,V=M.smith_form();ds=[abs(int(S[i,i]))for i in range(len(ids))];assert ds==[1]*dim
W=V[:,:dim]*U;assert M*W==1
# Column invariance gives rank upper bound dim; independence gives equality.
# Every full row is exactly reconstructed from coordinate projection.
A=matrix(ZZ,len(rows),len(cols),{(i,j):v for i,r in enumerate(rows)for j,v in r.items()},sparse=True)
AW=A*W;assert AW*M==A
cert=dict(shape=[len(rows),len(cols)],degrees=[4,1,1],rows=[sorted(r.items())for r in rows],labels=labels,selected_rows=ids,right_inverse=[list(map(int,r))for r in W.rows()],ambient_split=[list(map(int,r))for r in AW.rows()],rank=dim,smith=ds,ordinary_factorials_retained=True)
(P/'CM11-A3-411-certificate-v1.json.gz').write_bytes(gzip.compress(json.dumps(cert,separators=(',',':')).encode(),mtime=0))
out=dict(receiver='actual retained CM11 integral H1 marking on A^3',degrees=[4,1,1],shape=cert['shape'],rank=dim,smith=ds,saturated_in_ambient_exterior_lattice=True,all_power_straightening=False,full_parent_closed=False,seconds=time.time()-t,automatic_promotions=0)
(P/'CM11-A3-411-result-v1.json').write_text(json.dumps(out,indent=2));print(out,flush=True)
