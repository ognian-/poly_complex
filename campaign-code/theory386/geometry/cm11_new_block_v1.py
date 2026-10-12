from sage.all import *
from pathlib import Path
import json,gzip,sys,time,itertools
sys.path.insert(0,'campaign-code/theory385/geometry')
import cm11_blocks_v1 as old
P=Path(__file__).parent
start=time.time();wedge=old.wedge
L=[old.form(M,0) for M in old.D];R=[old.form(M,10) for M in old.D];Q=[old.cross(0,1,k) for k in range(10)]
cols=[wedge(wedge(a,b),c) for a,b in itertools.combinations_with_replacement(L,2) for c in R]
cols += [wedge(wedge(a,b),c) for a in L for b,c in itertools.combinations_with_replacement(Q,2)]
labels=[I+tuple(10+j for j in J) for I in itertools.combinations(range(10),4) for J in itertools.combinations(range(10),2)];loc={I:i for i,I in enumerate(labels)};rows=[{} for _ in labels]
for j,c in enumerate(cols):
 for I,v in c.items():rows[loc[I]][j]=int(v)
weights=[[tuple(int(i in c)-int(9-i in c) for i in range(5)) for c in itertools.combinations(range(10),d)] for d in (4,2)]
dim=sum(all(a[j]+b[j]==0 for j in range(5)) for a,b in itertools.product(*weights))
out=dict(block='A2-42',shape=[len(rows),len(cols)],degrees=[4,2],weight_kernel_dimension=int(dim),labels=labels,rows=[sorted(r.items()) for r in rows],actual_divisor_products=True,ordinary_exterior_coefficients_retained=True)
(P/'A2-42-matrix-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,separators=(',',':')).encode(),mtime=0));print('BUILT',out['shape'],dim,time.time()-start,flush=True)
piv={};ids=[]
for i,row in enumerate(rows):
 x=sum((1<<j) for j,v in row.items() if v%2)
 while x:
  j=x.bit_length()-1
  if j in piv:x^=piv[j]
  else:piv[j]=x;ids.append(i);break
print('MOD2',len(ids),flush=True)
M=matrix(ZZ,len(ids),len(cols),{(k,j):v for k,i in enumerate(ids) for j,v in rows[i].items()})
S,U,V=M.smith_form();diag=[abs(int(S[i,i])) for i in range(len(ids))]
assert all(x==1 for x in diag)
W=V[:,:len(ids)]*U;assert M*W==1
# Independent full rational rank: rational row elimination on all source columns.
Full=matrix(QQ,len(rows),len(cols),{(i,j):v for i,row in enumerate(rows) for j,v in row.items()},sparse=True)
rank=Full.rank();assert rank==dim==len(ids)
(P/'A2-42-coordinate-split-v1.json.gz').write_bytes(gzip.compress(json.dumps(dict(selected_rows=ids,right_inverse=[list(map(int,r)) for r in W.rows()],rank=rank,restricted_smith=diag),separators=(',',':')).encode(),mtime=0))
(P/'A2-42-result-v1.json').write_text(json.dumps(dict(shape=out['shape'],rank=rank,weight_dimension=dim,all_prime_saturated=True,integral_coordinate_right_inverse=True,elapsed_seconds=time.time()-start,full_parent_closed=False,automatic_promotions=0),indent=2));print('PASS',rank,time.time()-start,flush=True)
