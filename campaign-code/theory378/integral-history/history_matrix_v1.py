"""Exact native graph group and raw-path matrix observers, with distinct quotients."""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
import json,sys,random
O=Path(__file__).resolve().parent;R=O.parents[2];sys.path.insert(0,str(R/'apoly'));import theory348_integral as C
I=(1,0,0,1)
def mul(A,B):
 a,b,c,d=A;e,f,g,h=B;return(a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)
def inv(A):a,b,c,d=A;assert a*d-b*c==1;return(d,-b,-c,a)
def power(A,n):
 if n<0:return power(inv(A),-n)
 r=I
 while n:
  if n&1:r=mul(r,A)
  A=mul(A,A);n//=2
 return r
L=(1,1,0,1);Rr=(1,0,1,1)
def raw_encode(word):
 M=I
 for addr,sign in word:
  if type(addr)is not int or not 0<=addr<324 or sign not in[-1,1]:raise ValueError('signed nativeedge')
  k=2*addr+(sign==-1)+1;M=mul(M,(k+1,k,1,1))
 return M

def raw_decode(M):
 if len(M)!=4 or any(type(x)is not int or x<0 for x in M)or M[0]*M[3]-M[1]*M[2]!=1:raise ValueError('nonnegative SL2 integer matrix')
 reverse=[]
 while M!=I:
  a,b,c,d=M
  if not(a>=b and c>=d):raise ValueError('terminal R missing')
  M=(a-b,b,c-d,d);count=0
  while M!=I:
   a,b,c,d=M
   if not(b>=a and d>=c):break
   M=(a,b-a,c,d-c);count+=1
   if count>648:raise ValueError('letter outofrange')
  if not 1<=count<=648:raise ValueError('invalid nativeletter')
  code=count-1;reverse.append([code//2,-1 if code%2 else 1])
 return list(reversed(reverse))

def edge_ends(addr,sign):
 v,J=C.decode_cell(1,addr);w=tuple((x+(i==J[0]))%3 for i,x in enumerate(v));return(v,w)if sign==1 else(w,v)
def endpoint(word,start=(0,0,0,0)):
 pos=start
 for addr,sign in word:
  a,b=edge_ends(addr,sign)
  if pos!=a:raise ValueError('noncomposable path')
  pos=b
 return pos
# Actual product-root spanning tree, one edge to every nonzero vertex.
tree=set()
for v in C.VERTICES:
 if v==(0,0,0,0):continue
 j=max(i for i,x in enumerate(v)if x);a=tuple(x-(i==j)for i,x in enumerate(v));tree.add(C.cell_address(a,(j,)))
non=[i for i in range(324)if i not in tree];assert len(tree)==80 and len(non)==244
A=power(L,2);B=power(Rr,2)
generators={addr:mul(mul(power(A,j+1),B),power(A,-j-1))for j,addr in enumerate(non)}
def group_encode(word):
 M=I
 for addr,sign in word:M=mul(M,power(generators.get(addr,I),sign))
 return M

def comm(u,v):return u+v+[(a,-s)for a,s in reversed(u)]+[(a,-s)for a,s in reversed(v)]
def run():
 rng=random.Random(378);paths=[]
 for n in[0,1,7,64,257]:
  pos=(0,0,0,0);w=[]
  for j in range(n):
   axis=rng.randrange(4);sign=rng.choice([-1,1]);origin=pos if sign==1 else tuple((x-(i==axis))%3 for i,x in enumerate(pos));addr=C.cell_address(origin,(axis,));w.append([addr,sign]);pos=edge_ends(addr,sign)[1]
  M=raw_encode(w);assert raw_decode(M)==w and endpoint(w)==pos
  split=n//2;assert mul(raw_encode(w[:split]),raw_encode(w[split:]))==M
  paths.append(dict(length=n,word=w,endpoint=pos,matrix=list(M),maximum_entry_bits=max(x.bit_length()for x in M)))
 edge=C.cell_address((0,0,0,0),(0,));back=[[edge,1],[edge,-1]];assert endpoint(back)==(0,0,0,0)and raw_encode(back)!=I and group_encode(back)==I
 # Fundamental graphgenerators: matrices are actual tree-whiskered edgeimages.
 u=[(non[0],1)];v=[(non[1],1)];w=v
 for _ in range(6):w=comm(u,w)
 M=group_encode(w);assert M!=I
 # A literal torus face square is a nontrivial graphloop, killed only afterattaching2cell.
 v0=(0,0,0,0);e0=C.cell_address(v0,(0,));e1=C.cell_address((1,0,0,0),(1,));e2=C.cell_address((0,1,0,0),(0,));e3=C.cell_address(v0,(1,));square=[[e0,1],[e1,1],[e2,-1],[e3,-1]];assert endpoint(square)==v0 and group_encode(square)!=I
 bad=[]
 for matrix in[(1,1,1,1),L,(-1,0,0,-1)]:
  try:raw_decode(matrix);raise AssertionError('hostileaccepted')
  except ValueError as e:bad.append(dict(matrix=matrix,rejection=str(e)))
 out=dict(schema='Theory378FaithfulMatrixHistory-v1',native_tree_edges=sorted(tree),native_nontree_edges=non,free_graph_rank=244,group_generator_formula='A^(j+1) B A^(-j-1); A=L^2,B=R^2',raw_tag_formula='L^(2*address+(sign==-1)+1) R',paths=paths,backtrack=dict(word=back,raw_matrix=raw_encode(back),group_matrix=group_encode(back)),depth7_commutator=dict(word=w,matrix=list(M),letters=len(w)),torus_square=dict(word=square,matrix=group_encode(square)),hostile_rejections=bad,raw_history_not_group_homotopy=True,free_graph_representation_faithful_by_pingpong_and_Schreier=True,infinite_history_single_matrix_claimed=False,physical_initialized_machine_bound=False,automatic_promotions=0)
 (O/'history-matrix-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(raw_path_lengths=[r['length']for r in paths],max_entry_bits=paths[-1]['maximum_entry_bits'],free_rank=244,commutator_letters=len(w),torus_square_matrix=group_encode(square))))
if __name__=='__main__':run()
