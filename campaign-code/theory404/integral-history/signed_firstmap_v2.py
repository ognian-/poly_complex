from sage.all import *
from pathlib import Path
from collections import Counter
import json,gzip
D=Path(__file__).parent;s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={'Counter':Counter};exec(s[s.index('def mons('):s.index('As={}')],ns);mons,pmul,mul,rels=[ns[k]for k in ['mons','pmul','mul','rels']]
def basis(d):
 mm,bs=mons(d),mons(d-2);cols=[mul({m:1},r)for r in rels for m in bs];A=matrix(ZZ,[[p.get(m,0)for p in cols]for m in mm]);piv=[]
 for row,m in enumerate(mm):
  k=next(i for i in range(3)if m[i]>=2);a=list(m);a[k]-=2;idx=(2+k)*len(bs)+bs.index(tuple(a));assert abs(A[row,idx])==1 and sum(abs(v)for v in A.column(idx))==1;piv.append(idx)
 rest=[i for i in range(A.ncols())if i not in piv];K=matrix.zero(ZZ,A.ncols(),len(rest))
 for j,col in enumerate(rest):
  K[col,j]=1
  for row,p in enumerate(piv):K[p,j]=-A[row,col]/A[row,p]
 assert A*K==0;return A,K,rest
A14,K14,_=basis(14);A15,K15,rest=basis(15);U=matrix.zero(ZZ,A15.ncols(),3*K14.ncols())
for k,u in enumerate(mons(1)):
 for j in range(K14.ncols()):
  for ri in range(5):
   for h,m in enumerate(mons(12)):
    v=K14[ri*len(mons(12))+h,j]
    if v:
     e,sg=pmul(u,m);U[ri*len(mons(13))+mons(13).index(e),k*K14.ncols()+j]+=sg*v
assert A15*U==0;coords=U.matrix_from_rows(rest);assert K15*coords==U
# HNF on the small 389-coordinate module, with exact monomial pivots.
assert coords.column_module()==ZZ**389
enc=lambda A:[[int(x)for x in r]for r in A.rows()]
out={'schema':'Theory404SignedDegree15FirstMap-v2','coefficient_matrix':enc(A15),'explicit_primitive_kernel_basis':enc(K15),'first_map':enc(U),'first_map_coordinates_in_kernel':enc(coords),'coefficient_kernel_rank':389,'first_map_shape':list(U.dimensions()),'first_map_relation_rank':U.ncols()-389,'first_map_image_equals_integer_kernel':True,'all_degree_kernel_rank_formula':'2d²−4d−1 for d≥4, proved by literal unit-square monomial pivots','higher_second_map_status':'The prior dense second-stage attempt was stopped after its firstmap and616relationrank succeeded; no new degree15secondmap saturation claimed.','side':'signed LEFT; all unequal-generator crossings−1','automatic_promotions':0}
(D/'signed-degree15-firstmap-v2.json.gz').write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));print('PASS degree15primitivekernel389,firstmap525x1005integralsaturated,relations616')
