"""Changed-arity integral signed norms on actual cyclic augmentation tensors."""
from sage.all import *
from itertools import product
from pathlib import Path
import json
D=Path(__file__).resolve().parent;rows=[]
for arity in [1,2,3]:
 ix=list(product(range(8),repeat=arity-1));cols={v:i for i,v in enumerate(ix)};constraints=[]
 for slot in range(arity-1):
  others=[k for k in range(arity-1)if k!=slot]
  for vals in product(range(8),repeat=len(others)):
   r=[0]*len(ix)
   for z in range(8):
    p=[0]*(arity-1)
    for k,v in zip(others,vals):p[k]=v
    p[slot]=z;r[cols[tuple(p)]]+=1
   constraints.append(r)
 for vals in product(range(8),repeat=arity-1):
  r=[0]*len(ix)
  for i in range(8):r[cols[tuple((v-i)%8 for v in vals)]]+=(-1)**i
  constraints.append(r)
 C=matrix(ZZ,constraints);K=C.right_kernel().basis_matrix();rank=(7**arity-(-1)**arity)//8;assert K.nrows()==rank
 entries={};basis=list(product(range(7),repeat=arity))
 for row,seed in enumerate(basis):
  for bits in product(range(2),repeat=arity):
   pt=[v if b==0 else 7 for v,b in zip(seed,bits)];j=-pt[0]%8;col=cols[tuple((v+j)%8 for v in pt[1:])]
   entries[row,col]=entries.get((row,col),0)+(-1)**(sum(bits)+j)
 N=matrix(ZZ,len(basis),len(ix),entries).dense_matrix();assert N*C.transpose()==0
 piv=K.pivots();M=N.matrix_from_columns(piv)*K.matrix_from_columns(piv).inverse();assert M*K==N and all(x in ZZ for x in M.list())
 sn=[abs(int(v))for v in matrix(ZZ,M).smith_form(transformation=False).diagonal()if v]
 assert sn==[1]*(rank-int(arity%2))+([2]if arity%2 else [])
 rows.append(dict(arity=arity,target_rank=rank,norm_smith=sn,norm_cokernel='Z/2'if arity%2 else'0',constraint_rows=C.nrows(),basis_vectors=len(basis)))
out=dict(schema='Theory427ActualAugmentationNormParity-v1',status='PASS',rows=rows,general_written_statement='For C_(2m), r>=0, the sign-twisted augmentation tensor I^r has TateH0 equal0 for evenr andZ/2 for oddr. Same parity holds for the dual augmentation tensor by opposite dimension shifting.',guard='Actual finite cyclic tensor receivers only; no original object-per-dimension, signedPBW, arithmetic4cell, Haar integral lattice or Work2 comparison is supplied.',automatic_promotions=0,root_adjudicated=False)
(D/'augmentation-parity-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print([(r['arity'],r['target_rank'],r['norm_cokernel'])for r in rows])
