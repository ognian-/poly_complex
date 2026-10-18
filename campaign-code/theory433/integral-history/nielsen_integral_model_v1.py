"""Integral cellular homology for one expressly conditional Nielsen tuple, not the original98 mark."""
from sage.all import *
from pathlib import Path
from collections import deque
import json
D=Path(__file__).resolve().parent;R=D.parents[2];src=(R/'campaign-code/theory433/root/branch_nielsen_v1.py').read_text();ns={'__file__':str(R/'campaign-code/theory433/root/branch_nielsen_v1.py')};exec(src[:src.index('assert len(G)')],ns)
G,mul,inv,one,order=[ns[k]for k in['G','mul','inv','one','order']];packet=json.load(open(R/'campaign-code/theory433/root/branch-nielsen-output-v1.json'));aa=[tuple(x)for x in packet['representative']];gi={g:i for i,g in enumerate(G)};identity=gi[one];N=len(G)
# Spanning tree in the directed Cayley graph; all branches are ordered and marked.
paths={identity:{}};tree=set();todo=deque([identity])
while todo:
 u=todo.popleft()
 for i,a in enumerate(aa):
  v=gi[mul(G[u],a)];edge=4*u+i
  if v not in paths:
   paths[v]=dict(paths[u]);paths[v][edge]=paths[v].get(edge,0)+1;tree.add(edge);todo.append(v)
assert len(paths)==N and len(tree)==N-1
non=[e for e in range(4*N)if e not in tree];ci={e:j for j,e in enumerate(non)};J=matrix(ZZ,4*N,len(non),sparse=True)
for j,e in enumerate(non):
 u,i=divmod(e,4);v=gi[mul(G[u],aa[i])];J[e,j]=1
 for f,z in paths[u].items():J[f,j]+=z
 for f,z in paths[v].items():J[f,j]-=z
d1=matrix(ZZ,N,4*N,sparse=True)
for u,g in enumerate(G):
 for i,a in enumerate(aa):d1[gi[mul(g,a)],4*u+i]+=1;d1[u,4*u+i]-=1
assert d1*J==0
faces=[]
for g in G:
 x=g;f={}
 for i,a in enumerate(aa):e=4*gi[x]+i;f[e]=f.get(e,0)+1;x=mul(x,a)
 assert x==g;faces.append(f)
branch_counts=[]
for i,a in enumerate(aa):
 seen=set();count=0
 for g in G:
  if g in seen:continue
  f={};x=g
  for k in range(order(a)):
   seen.add(x);e=4*gi[x]+i;f[e]=f.get(e,0)+1;x=mul(x,a)
  assert x==g;faces.append(f);count+=1
 branch_counts.append(count)
d2=matrix(ZZ,4*N,len(faces),{(e,j):z for j,f in enumerate(faces)for e,z in f.items()},sparse=True);assert d1*d2==0
rel=d2.matrix_from_rows(non);assert J*rel==d2;print('CELL',d1.dimensions(),d2.dimensions(),'Smith',rel.dimensions(),flush=True)
S,U,V=rel.smith_form();rank=sum(S[i,i]!=0 for i in range(min(S.dimensions())));assert rank==335 and all(abs(S[i,i])==1 for i in range(rank));H=U.matrix_from_rows(range(rank,len(non)));reps=matrix(ZZ,J*U.inverse().matrix_from_columns(range(rank,len(non))));assert H*reps.matrix_from_rows(non)==identity_matrix(ZZ,98)
def action(g):
 # Left deck multiplication commutes with each right-labelled edge.
 invg=inv[g];perm=[4*gi[mul(invg,G[e//4])]+e%4 for e in non]
 return H*reps.matrix_from_rows(perm)
acts={str(i):action(a)for i,a in enumerate(aa)};II=identity_matrix(ZZ,98)
for i,a in enumerate(aa):assert acts[str(i)]**order(a)==II
assert acts['0']*acts['1']*acts['2']*acts['3']==II
# Central fixedpointfree involution is (-1,identity q8); no choice of original ribbon mark is made.
sigma=(-1,-1,0,0,0);Z=action(sigma);assert Z*Z==II and Z.trace()==2;plus=(Z-II).right_kernel().basis_matrix().T;minus=(Z+II).right_kernel().basis_matrix().T;assert plus.ncols()==50 and minus.ncols()==48
joined=plus.augment(minus);idx=abs(joined.det());print('CENTRAL INDEX',idx,'expected',2**48,'rank mod2',matrix(GF(2),Z-II).rank(),flush=True);assert idx==2**48
# All class-independent topological traces are computed on this integral candidate.
tracechecks=[]
for g in[one,sigma,*aa]:
 A=action(g);fixed=sum(1 for i,a in enumerate(aa)for h in G if mul(inv[h],mul(g,h))in{ns['power'](a,k)for k in range(order(a))})
 # For nonidentity, fixed points equal fixed branch cosets = sum(conjugate membership)/order.
 if g==one:expected=98
 else:expected=2-sum(sum(1 for h in G if mul(inv[h],mul(g,h))in{ns['power'](a,k)for k in range(order(a))})//order(a)for a in aa)
 assert A.trace()==expected,(g,A.trace(),expected)
 tracechecks.append(dict(group_element=g,integral_H1_trace=int(A.trace()),independent_Lefschetz_trace=int(expected)))
out=dict(schema='Theory433ConditionalNielsenIntegral98-v1',status='PASS-CONDITIONAL-TUPLE-MODEL',tuple=aa,tuple_orders=list(map(order,aa)),six_inner_Nielsen_orbits_retained=len(packet['inner_orbits']),actual_based_monodromy_identified=False,original98_marking=False,cell_dimensions=[N,4*N,len(faces)],branch_disk_counts=branch_counts,graph_cycle_rank=len(non),relation_rank=rank,nonzero_relation_Smith=[1]*rank,H1_rank=98,H1_torsion=[],spanning_tree_edges=sorted(tree),non_tree_edges=non,homology_projection_from_graph_cycles=[list(map(int,row))for row in H],homology_representatives_in_edges=[list(map(int,row))for row in reps],deck_generator_matrices={i:[list(map(int,row))for row in A]for i,A in acts.items()},central_involution_matrix=[list(map(int,row))for row in Z],central_plus_rank=50,central_minus_rank=48,central_direct_sum_index=str(idx),traces=tracechecks,source_mechanism='Integral cellular chains of the sphere-with-four-branch-disks presentation; actual root literal144 group and positive local inertia classes are input, while the selected Nielsen tuple is an expressly unassigned choice.',guard='This is a conditional regular branched-cover model with correct group/inertia and genus. Six distinct inner Nielsen orbits remain. Neither rank, character, Smith data nor central decomposition identifies it with the actual based monodromy or the original98 ribbon cycles. Intersection form and original ribbon chain comparison are still required.',automatic_promotions=0)
(D/'nielsen-integral-model-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS conditional integral98','index',idx,flush=True)
