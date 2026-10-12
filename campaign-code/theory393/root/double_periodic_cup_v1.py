"""Two retained periodic directions, integral cup and all 85 old marks."""
from pathlib import Path
from itertools import product,combinations
import sys,json
from sage.all import ZZ,QQ,matrix,vector
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(ROOT/'campaign-code/theory391/root'))
from adjacent_cube_gluing_v1 import C,enc
def cells(top,n):
 result={(n,top)};layer={top}
 for k in range(n,0,-1):
  layer={b for a in layer for b in C.boundary(k,{a:1},C.COMPLETED)};result|={(k-1,b)for b in layer}
 return result
def differential(labels):
 ix={c:i for i,c in enumerate(labels)};A=matrix(ZZ,len(labels))
 for j,(k,a)in enumerate(labels):
  if k:
   for b,v in C.boundary(k,{a:1},C.COMPLETED).items():A[ix[k-1,b],j]=v
 assert A*A==0
 return A
def run(n):
 axes=tuple(range(n));pieces=[]
 for a,b in product(range(3),repeat=2):
  o=(a,b,0,0);pieces.append(cells(C.cell_address(o,axes,C.COMPLETED),n))
 labels=sorted(set.union(*pieces));ix={c:i for i,c in enumerate(labels)};dd=differential(labels)
 circ=('v0','d0','d1','e0','e1','z');line=('v0','d','e');words=list(product(circ,circ,*([line]*(n-2))))
 def choices(s,periodic,average):
  if periodic:
   if s=='v0':return[(i,False,1)for i in range(3)]if average else[(0,False,1)]
   if s=='z':return[(i,True,1)for i in range(3)]
   if s[0]=='e':return[(int(s[1]),True,1)]
   k=int(s[1]);return[(k,False,-1),(k+1,False,1)]
  if s=='e':return[(0,True,1)]
  if s=='v0':return[(0,False,1),(1,False,1)]if average else[(0,False,1)]
  return[(0,False,-1),(1,False,1)]
 mats=[]
 for avg in [False,True]:
  A=matrix(ZZ,len(labels))
  for j,w in enumerate(words):
   for co in product(*[choices(s,k<2,avg)for k,s in enumerate(w)]):
    o=[0]*4;aa=[];v=1
    for k,(x,e,c)in enumerate(co):o[k]=x;v*=c;aa.extend([k]if e else[])
    A[ix[len(aa),C.cell_address(tuple(o),tuple(aa),C.COMPLETED)],j]+=v
  mats.append(A)
 prim,haar=mats;assert abs(prim.det())==1
 # In these chosen bases, each difference/edge pair is contractible. The
 # four remaining tensor words give H0,H1,H1,H2 and exhibit all indices.
 pd=prim.change_ring(QQ).inverse()*dd*prim;hd=haar.change_ring(QQ).inverse()*dd*haar;assert pd.denominator()==hd.denominator()==1
 hwords=[tuple(('z'if i in aa else'v0')for i in range(n))for aa in [(),(0,),(1,),(0,1)]];hcols=[words.index(w)for w in hwords]
 assert all(dd*prim.column(j)==0 and dd*haar.column(j)==0 for j in hcols)
 idx=[9*2**(n-2),3*2**(n-2),3*2**(n-2),2**(n-2)]
 # Integral periods of chosen Haar homology generators.
 periods=[]
 for w,j in zip(hwords,hcols):
  aa=tuple(i for i,s in enumerate(w)if s=='z');z=haar.column(j)
  period=sum(z[t]for t,(deg,a)in enumerate(labels)if deg==len(aa)and C.decode_cell(deg,a,C.COMPLETED)[1]==aa and all(C.decode_cell(deg,a,C.COMPLETED)[0][k]==2 for k in aa))
  periods.append(int(period))
 assert periods==idx
 # Literal ordered cubical diagonal: cross term alpha0 cup alpha1 has +
 # sign, while alpha1 cup alpha0 has -. Both evaluate on the same 9 cells.
 alpha=lambda axis,o,aa:int(aa==(axis,)and o[axis]==2)
 cu=[0,0]
 for a,b in product(range(3),repeat=2):
  o=(a,b,0,0);o0=((a+1)%3,b,0,0);o1=(a,(b+1)%3,0,0)
  cu[0]+=alpha(0,o,(0,))*alpha(1,o0,(1,));cu[1]-=alpha(1,o,(1,))*alpha(0,o1,(0,))
 assert cu==[1,-1]
 return dict(dimension=n,total_cells=len(labels),primitive_determinant=int(prim.det()),haar_lattice_index=str(abs(haar.det())),homology_ranks=[1,2,1]+[0]*(n-2),haar_homology_indices=idx,primitive_homology_indices=[1,1,1,1],cup_pairing=cu,primitive_coefficient_matrices=[enc(prim.matrix_from_columns(hcols))],tensor_contraction='Each circle is integral H0+H1 plus two unit differential pairs; each interval is integral H0 plus one unit pair. Tensor contractions retain both chosen origins.')
def main():
 rows=[run(n)for n in [2,3,4]]
 B4=matrix(ZZ,324,81,{(i,j):v for j in range(81)for i,v in C.boundary(4,{j:1},C.COMPLETED).items()})
 H=matrix(ZZ,324,4,{(i,j):v for j,aa in enumerate(C.AXIS_SETS[3])for i,v in C.coordinate_inclusion(3,{aa:1}).items()});M=B4.augment(H)
 assert M.rank()==84 and M*vector(ZZ,[1]*81+[0]*4)==0
 S=M.smith_form()[0];assert [abs(x)for x in S.diagonal()if x]==[1]*84
 coords=[]
 for j in range(85):
  z={i:int(v)for i,v in enumerate(M.column(j))if v};co=C.top_coordinates(z);coords.append([[str(k),int(v)]for k,v in co.items()]);assert C.boundary(3,z)=={}
 out=dict(schema='Theory393DoublePeriodicCup-v1',automatic_promotions=0,rows=rows,full_marked_comparison=dict(marked_columns=85,rank=84,nonzero_smith_factors=[1]*84,only_relation=[1]*81+[0]*4,columns=enc(M),integral_top_coordinates=coords),guards=['The n4 product and B4 used to construct boundary-star cycles refer to the explicitly declared completed torus; its boundary cycles live in the retained 3-skeleton. No C4 is silently added to the retained complex.','The comparison covers all81 boundary-star plus4 harmonic chain marks and their sole relation. It does not supply the original full85/95 geometric attachment, physical force map or Hodge cycle.','Haar lattice indices depend on actual averaging; primitive integral repair retains origins and is not averaging.'])
 (D/'experiments/double-periodic-cup-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print([(r['dimension'],r['total_cells'],r['haar_homology_indices'],r['cup_pairing'])for r in rows],flush=True)
if __name__=='__main__':main()
