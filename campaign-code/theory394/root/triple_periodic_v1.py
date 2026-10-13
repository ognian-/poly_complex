"""Three periodic directions, ordered triple cups and actual marked inclusion."""
from pathlib import Path
from itertools import product,combinations,permutations
import sys,json
from sage.all import QQ,ZZ,matrix
D=Path(__file__).parent;R=D.parents[2];sys.path.insert(0,str(R/'campaign-code/theory393/root'))
from double_periodic_cup_v1 import cells,differential,C,enc
def run(n):
 labels=sorted(set.union(*(cells(C.cell_address(tuple(o)+(0,)*(4-3),tuple(range(n)),C.COMPLETED),n)for o in product(range(3),repeat=3))));ix={c:i for i,c in enumerate(labels)};B=differential(labels)
 circ=['v','d0','d1','e0','e1','z'];line=['v','d','e'];words=list(product(*([circ]*3+[line]*(n-3))))
 def opts(s,k,avg):
  if k<3:
   if s=='v':return [(i,False,1)for i in range(3)]if avg else [(0,False,1)]
   if s=='z':return [(i,True,1)for i in range(3)]
   if s[0]=='e':return [(int(s[1]),True,1)]
   a=int(s[1]);return [(a,False,-1),(a+1,False,1)]
  if s=='v':return [(0,False,1),(1,False,1)]if avg else [(0,False,1)]
  if s=='e':return [(0,True,1)]
  return [(0,False,-1),(1,False,1)]
 prim=matrix(ZZ,len(labels),sparse=True)
 for j,w in enumerate(words):
  for co in product(*(opts(s,k,False)for k,s in enumerate(w))):
   o=[0]*4;axes=[];v=1
   for k,(a,e,b)in enumerate(co):o[k]=a;v*=b;axes.extend([k]if e else [])
   prim[ix[len(axes),C.cell_address(tuple(o),tuple(axes),C.COMPLETED)],j]+=v
 assert abs(prim.det())==1
 periods=[]
 for r in range(4):
  for aa in combinations(range(3),r):
   w=tuple('z'if k in aa else'v'for k in range(n));j=words.index(w);assert B*prim.column(j)==0
   period=0
   for co in product(*(opts(s,k,True)for k,s in enumerate(w))):
    o=[t[0]for t in co];v=1
    for _,_,b in co:v*=b
    if all(o[k]==2 for k in aa):period+=v
   assert period==3**(3-r)*2**(n-3);periods.append(dict(axes=list(aa),primitive=1,haar=period))
 cups=[]
 for order in permutations(range(3)):
  sign=(-1)**sum(order[i]>order[j]for i in range(3)for j in range(i+1,3));total=0
  for o in product(range(3),repeat=3):
   cur=list(o);v=sign
   for a in order:v*=int(cur[a]==2);cur[a]=(cur[a]+1)%3
   total+=v
  assert total==sign;cups.append(dict(order=list(order),fundamental_pairing=total))
 # A whole old marked column must be supported on this actual subcomplex.
 old=json.loads((R/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json').read_bytes())['full_marked_comparison'];M=matrix(ZZ,old['columns']);allowed={a for k,a in labels if k==3};inside=[j for j in range(85)if all(not M[i,j]or i in allowed for i in range(324))]
 rank=int(M.matrix_from_columns(inside).rank())
 return dict(dimension=n,total_cells=len(labels),primitive_basis_determinant=int(prim.det()),homology_ranks=[1,3,3,1]+[0]*(n-3),homology_indices=periods,triple_cups=cups,old_marked_columns_wholly_in_carrier=inside,old_marked_span_rank_inside=rank,old_marked_span_rank_total=84,original_marked_columns_omitted=sorted(set(range(85))-set(inside)))
def main():
 rows=[run(n)for n in [3,4]];out=dict(schema='Theory394TriplePeriodic-v1',automatic_promotions=0,rows=rows,proof='Each periodic coordinate splits integrally as H0+H1 and two unit differential pairs; the remaining interval as H0 and a unit pair. The tensor contraction yields the exterior rank1,3,3,1 homology. Actual ordered diagonal gives the six signed triple products. Explicit addressed-cell inclusion tests all85 inherited columns individually.',guards=['The 4D row is the declared T3 times interval completion; its3-skeleton includes only28 independent old marks, not all85 columns.','The full original retained torus keeps every old mark; a smaller local product is not an identification of that receiver.','Haar averages have indices; primitive bases retain origins and are not averaging.','An integral binary refinement/native attachment adapter remains separate.'])
 (D/'experiments/triple-periodic-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print([(r['dimension'],r['total_cells'],len(r['old_marked_columns_wholly_in_carrier']),r['old_marked_span_rank_inside'])for r in rows],flush=True)
if __name__=='__main__':main()
