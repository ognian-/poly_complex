from pathlib import Path
from itertools import permutations
from collections import defaultdict
import sys,json,hashlib
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
def tidy(x):return {k:v for k,v in x.items()if v}
def sign(p):return (-1)**sum(p[i]>p[j]for i in range(len(p))for j in range(i+1,len(p)))
def canonical(vertices):
 shift=tuple(3*(a//3)for a in vertices[0])
 return tuple(tuple(a-b for a,b in zip(v,shift))for v in vertices)
def J(n,a):
 v,I=C.decode_cell(n,a);z=defaultdict(int)
 for p in permutations(I):
  vertices=[v];w=list(v)
  for ax in p:w=w.copy();w[ax]+=1;vertices.append(tuple(w))
  z[canonical(vertices)]+=sign(tuple(I.index(ax)for ax in p))
 return tidy(z)
def ds(z):
 q=defaultdict(int)
 for vertices,w in z.items():
  if len(vertices)==1:continue
  for j in range(len(vertices)):q[canonical(vertices[:j]+vertices[j+1:])]+=w*(-1)**j
 return tidy(q)
def cellular_boundary(n,a):
 v,I=C.decode_cell(n,a);z=defaultdict(int)
 for j,ax in enumerate(I):
  K=I[:j]+I[j+1:];w=tuple((x+int(k==ax))%3 for k,x in enumerate(v))
  z[C.cell_address(w,K)]+=(-1)**j;z[C.cell_address(v,K)]-=(-1)**j
 return tidy(z)
def sumJ(n,c):
 z=defaultdict(int)
 for a,w in c.items():
  for s,v in J(n,a).items():z[s]+=w*v
 return tidy(z)
columns=[];counts={};seams=0
for n in range(4):
 counts[n]=0
 for a in range(C.CELL_COUNTS[n]):
  j=J(n,a);counts[n]+=len(j)
  assert all(len({v[k]for v in simplex})<=2 for simplex in j for k in range(4))
  if n:assert ds(j)==sumJ(n-1,cellular_boundary(n,a))
  v,I=C.decode_cell(n,a)
  if any(v[ax]==2 for ax in I):seams+=1
  columns.append(dict(degree=n,address=a,origin=v,axes=I,affine_simplex_lifts=[dict(vertices=s,coefficient=w)for s,w in sorted(j.items())]))
# Distinct maps can share all their displayed endpoints: full affine maps are retained.
zero=canonical(((0,0,0,0),(0,0,0,0)))
loop=canonical(((0,0,0,0),(3,0,0,0)))
assert zero!=loop and tuple(tuple(x%3 for x in v)for v in zero)==tuple(tuple(x%3 for x in v)for v in loop)
out=dict(schema='theory370-native-affine-singular-map-v2',status='PASS',receiver='original marked T4 three-skeleton, 3 subdivisions per circle; no C4',cell_counts=C.CELL_COUNTS[:4],simplex_occurrences=counts,checked_boundary_columns=sum(C.CELL_COUNTS[1:4]),wrap_seam_cells=seams,columns=columns,meaning='Each vertex tuple denotes the full affine simplex divided by 3 then reduced modulo Z4; normalization only identifies constant deck translations.',authority='receiver-local exact computational plus explicit chain-map proof',supersedes='v1 metadata count included unused full-product81fourcells; actual constructed cells and checked equations identical and no C4 constructed',non_claims=['singular-to-cellular return','strict finite-cell cup naturality','Q power repair','recorder-to-X forcing map','standing equivariant boundary hard gate'])
(O/'native-singular-triangulation-receipt-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k]for k in ['status','checked_boundary_columns','wrap_seam_cells','simplex_occurrences']}))
