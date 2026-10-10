from pathlib import Path
import json,sys
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
N=5
I=tuple(tuple(int(i==j)for j in range(N))for i in range(N))
def mm(A,B):return tuple(tuple(sum(A[i][k]*B[k][j]for k in range(N))for j in range(N))for i in range(N))
def inv(A):
 D=tuple(tuple(A[i][j]-I[i][j]for j in range(N))for i in range(N));term=I;ans=[list(r)for r in I]
 for k in range(1,N):
  term=mm(term,D)
  for i in range(N):
   for j in range(N):ans[i][j]+=(-1)**k*term[i][j]
 ans=tuple(map(tuple,ans));assert mm(A,ans)==I and mm(ans,A)==I;return ans
U=[]
for i in range(4):
 A=[list(r)for r in I];A[i][i+1]=1;U.append(tuple(map(tuple,A)))
def cm(a,b):return mm(mm(mm(a,b),inv(a)),inv(b))
def commword(a,b):return a+b+[-i for i in reversed(a)]+[-i for i in reversed(b)]
w=commword([1],commword([2],commword([3],[4])))
A=I;prefixes=[A]
for x in w:A=mm(A,U[x-1]if x>0else inv(U[-x-1]));prefixes.append(A)
want=[list(r)for r in I];want[0][4]=1;want=tuple(map(tuple,want));assert A==want
assert cm(U[0],cm(U[1],cm(U[2],U[3])))==want
# Check every superdiagonal <=3 and abelian shadow actually vanishes.
assert all(A[i][j]==I[i][j]for i in range(N)for j in range(N)if j-i<4)
assert all(w.count(a)==w.count(-a)for a in range(1,5))
# Build actual native based loops of three edges, one per axis.
loops=[]
for axis in range(4):
 path=[]
 for t in range(3):
  v=tuple(t if a==axis else 0for a in range(4));path.append(C.cell_address(v,(axis,)))
 chain={a:1for a in path};assert not C.boundary(1,chain)
 loops.append(dict(axis=axis,basepoint=[0,0,0,0],edge_word=path,positive_orientation=True))
# Axis loops are basis generators of a free graph after an explicit product-root tree.
tree=[]
for v in C.VERTICES:
 if not any(v):continue
 a=next(a for a in range(4)if v[a]);p=list(v);p[a]-=1
 tree.append(C.cell_address(tuple(p),(a,)))
assert len(set(tree))==80
assert all(loop['edge_word'][-1]not in tree for loop in loops)
assert all(all(e in tree for e in loop['edge_word'][:-1])for loop in loops)
# The full torus relation [a1,a2] maps nontrivially, so this observer cannot descend.
bad=cm(U[0],U[1]);assert bad!=I and bad[0][2]==1
# Commutativity is geometrically filled by the actual 3x3 coordinate square disk.
# On projected native chains its two opposite based boundary paths have equal chains;
# word-level attaching information is retained separately.
face_addresses=[C.cell_address((i,j,0,0),(0,1))for i in range(3)for j in range(3)]
assert len(face_addresses)==9
cellular_boundary=C.boundary(2,{e:1for e in face_addresses});assert cellular_boundary=={}
out=dict(schema='Theory371FreeHistoryUT5DepthObserver-v1',status='PASS',automatic_promotions=0,coefficient_ring='Z',commutator_convention='[a,b]=a b a^-1 b^-1',word=w,word_length=len(w),four_actual_transvections=U,prefix_matrices=prefixes,output=want,vanishing_degree1_2_3=True,degree4_entry=[1,5,1],native_free_graph=dict(vertices=81,edges=324,free_rank=244,chosen_tree=sorted(tree),axis_loops=loops,loop_word_representation='Assign the four independent omitted wrap-edge generators to U1..U4 and every other non-tree generator to identity; extend freely.'),no_torus_descent=dict(relator='[a1,a2]',matrix=bad,nonzero_entry=[1,3,1],coordinate_square_cells=face_addresses,full_cellular_boundary=cellular_boundary,reason='The1-skeleton is free; adding native2-cells forces commuting axis loops. A vanishing cellular boundary does not kill the nonabelian attaching word in this observer.'),guards=['Finite integral nilpotent history observer, not injective full-tail decoder.','The based paths and full ordered word remain inputs; abelian Fold drops the detected depth4 coordinate.','No source-recorder instruction binding, physical force, normal group trace, Lie/PBW or native higher functor is inferred.'],full_parent_closed=False)
(O/'history-UT5-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',word_length=len(w),free_graph_rank=244,degree4_nonzero=True,torus_descent=False)))
