"""Independent exact Laurent deck check for the punctured/native higher question.
Uses actual repository cell addresses. Does not attach native degree4 cells.
"""
from pathlib import Path
import sys,json,hashlib
from collections import defaultdict
from itertools import combinations,permutations
R=Path(__file__).resolve().parents[4];sys.path.insert(0,str(R/'apoly'));sys.dont_write_bytecode=True
import theory348_integral as C
O=Path(__file__).resolve().parent
Z=(0,0,0,0)
def col(degree,address):
 v,I=C.decode_cell(degree,address,C.COMPLETED);d=defaultdict(int)
 for k,i in enumerate(I):
  J=I[:k]+I[k+1:];w=tuple((x+int(a==i))%3 for a,x in enumerate(v));ex=tuple(int(a==i and v[i]==2) for a in range(4));sign=(-1)**k
  d[C.cell_address(w,J,C.COMPLETED),ex]+=sign;d[C.cell_address(v,J,C.COMPLETED),Z]-=sign
 return {p:n for p,n in d.items() if n}
def augment(d):
 out=defaultdict(int)
 for (a,ex),n in d.items():out[a]+=n
 return {a:n for a,n in out.items() if n}
columns=[col(4,a)for a in range(81)];native_agreement=0
for a,d in enumerate(columns):
 assert augment(d)==C.boundary(4,{a:1},C.COMPLETED);native_agreement+=1
 second=defaultdict(int)
 for (b,e),n in d.items():
  for (c,f),m in col(3,b).items():second[c,tuple(x+y for x,y in zip(e,f))]+=n*m
 assert not {p:n for p,n in second.items() if n}
# Project to the 81 faces with axes (1,2,3). For each fixed other origin,
# the three columns give [-1,0,t0;1,-1,0;0,1,-1], determinant t0-1.
blocks=[]
for other in __import__('itertools').product(range(3),repeat=3):
 cols=[C.cell_address((i,)+other,(0,1,2,3),C.COMPLETED)for i in range(3)]
 rows=[C.cell_address((i,)+other,(1,2,3),C.COMPLETED)for i in range(3)]
 mat=[[{e:n for (a,e),n in columns[b].items() if a==r}for b in cols]for r in rows]
 det=defaultdict(int)
 for perm in permutations(range(3)):
  sign=(-1)**sum(perm[i]>perm[j]for i in range(3)for j in range(i+1,3));term={Z:sign}
  for i in range(3):
   nxt=defaultdict(int)
   for e,n in term.items():
    for f,m in mat[i][perm[i]].items():nxt[tuple(x+y for x,y in zip(e,f))]+=n*m
   term={e:n for e,n in nxt.items()if n}
  for e,n in term.items():det[e]+=n
 assert {e:n for e,n in det.items()if n}=={Z:-1,(1,0,0,0):1}
 blocks.append(dict(fixed_other_coordinates=other,column_addresses=cols,row_addresses=rows))
# Finite compact fundamental chain gives the exact one sum relation after
# augmentation. Before augmentation a seam remains, a hostile to rank84pi3.
sm=defaultdict(int)
for d in columns:
 for p,n in d.items():sm[p]+=n
unaug={p:n for p,n in sm.items()if n};assert unaug and not augment(unaug)
out=dict(schema='Theory373RootExactLaurentDeckBoundary-v1',status='PASS',actual_cell_address_guard=True,columns=[dict(ambient_four_cube=a,terms=[[b,list(e),n]for (b,e),n in sorted(d.items())])for a,d in enumerate(columns)],d3_d4_zero_all81=True,augmentation_agrees_actual_native_star_columns=native_agreement,injective_minor=dict(row_sort='native3faces axes(1,2,3)',shape=[81,81],blocks=blocks,block_determinant='t0-1',full_determinant='(t0-1)^27',coefficient_domain='Z[t0^+-1,t1^+-1,t2^+-1,t3^+-1], integral domain'),fundamental_sum_unaugmented_nonzero_terms=len(unaug),augmentation_fundamental_sum_zero=True,native_C4_attached=False,automatic_promotions=0,authority='Exact Laurent chain computation plus determinant argument; homotopy and pi3 require separate CW/Hurewicz/contractibility derivation.',original_full_parent_closed=False)
p=O/'exact-deck-boundary-v1.json';p.open('x').write(json.dumps(out,sort_keys=True,separators=(',',':'))+'\n');print(json.dumps(dict(status='PASS',native_columns=81,minor='(t0-1)^27',seam_terms=len(unaug))))
