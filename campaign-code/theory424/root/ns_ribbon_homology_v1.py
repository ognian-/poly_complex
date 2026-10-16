"""Actual oriented star-cover cellular chains, symplectic basis and deck actions."""
from sage.all import *
import json,pathlib,collections,itertools,hashlib
D=pathlib.Path(__file__).resolve().parent
src=D/'ns-sphere-monodromy-output-v3.json';data=json.load(open(src));ps=[x['permutation'] for x in data['branch_records']]
n=36;k=len(ps);edges=[];rot=[];branchverts={};sheetverts=list(range(n))
# Positive dart2e leaves sheet vertex; negative dart2e+1 leaves branch vertex.
for j in range(n):rot.append([2*(i*n+j) for i in range(k)])
for i,row in enumerate(data['branch_records']):
 for cyc in row['cycles']:
  vertex=len(rot);rot.append([2*(i*n+j)+1 for j in cyc])
  for j in cyc:branchverts[i,j]=vertex
for i in range(k):
 for j in range(n):edges.append((j,branchverts[i,j]))
V=len(rot);E=len(edges);rho={a:cyc[(j+1)%len(cyc)] for cyc in rot for j,a in enumerate(cyc)}
phi={a:rho[a^1] for a in rho};unseen=set(phi);faces=[]
while unseen:
 c=[];a=min(unseen)
 while a not in c:c.append(a);unseen.remove(a);a=phi[a]
 assert a==c[0];faces.append(c)
assert(V,E,len(faces))==(192,324,36),(V,E,len(faces))
# Oriented integral chain complex. Face word follows alpha first, then rho.
d1=matrix(ZZ,V,E)
for e,(a,b) in enumerate(edges):d1[a,e]=-1;d1[b,e]=1
d2=matrix(ZZ,E,len(faces))
for j,face in enumerate(faces):
 for a in face:d2[a//2,j]+=1 if a%2==0 else -1
assert d1*d2==0
adj=[[]for v in range(V)]
for e,(a,b) in enumerate(edges):adj[a].append((b,e,1));adj[b].append((a,e,-1))
parent={0:None};tree=[];q=collections.deque([0])
while q:
 a=q.popleft()
 for b,e,sgn in adj[a]:
  if b not in parent:parent[b]=(a,e,sgn);tree.append(e);q.append(b)
assert len(parent)==V and len(tree)==V-1
non=[e for e in range(E) if e not in set(tree)];assert len(non)==133
paths={0:vector(ZZ,E)}
for v in list(parent)[1:]:
 a,e,sgn=parent[v];paths[v]=vector(ZZ,list(paths[a]));paths[v][e]+=sgn
G=matrix(ZZ,[paths[a]-paths[b]+vector(ZZ,[int(j==e)for j in range(E)]) for e,(a,b)in enumerate(edges) if e in non])
assert G*d1.transpose()==0 and G.matrix_from_columns(non)==identity_matrix(ZZ,133)
# Contract each tree edge in the oriented ribbon, retaining labeled free darts.
cycles=[list(x)for x in rot]
for e in tree:
 a=2*e;b=a+1;ia=next(i for i,c in enumerate(cycles)if a in c);ib=next(i for i,c in enumerate(cycles)if b in c)
 assert ia!=ib
 ca=cycles[ia];cb=cycles[ib];pa=ca.index(a);pb=cb.index(b)
 new=ca[pa+1:]+ca[:pa]+cb[pb+1:]+cb[:pb]
 cycles=[c for i,c in enumerate(cycles)if i not in (ia,ib)]+[new]
assert len(cycles)==1 and len(cycles[0])==266
order=cycles[0];pos={a:i for i,a in enumerate(order)};K=matrix(ZZ,133)
for i,e in enumerate(non):
 start=pos[2*e];stop=(pos[2*e+1]-start)%266
 for j,f in enumerate(non):
  if i==j:continue
  c=(pos[2*f]-start)%266;d=(pos[2*f+1]-start)%266
  K[i,j]=int(0<c<stop)-int(0<d<stop)
assert K==-K.transpose() and K.rank()==98
B=d2.matrix_from_rows(non).transpose()
assert B*K==0 and B.rank()==35
sb=B.smith_form(transformation=False);assert [abs(x)for x in sb.diagonal() if x]==[1]*35
J,P=K.symplectic_form();assert P*K*P.transpose()==J and abs(P.det())==1
active=[i for i in range(133)if any(J.row(i))];zero=[i for i in range(133)if not any(J.row(i))]
assert len(active)==98 and len(zero)==35
PA=P.matrix_from_rows(active);H=PA*G;JH=PA*K*PA.transpose();assert abs(JH.det())==1
# Equality of all capped-face relations with the integral radical.
Z=P.matrix_from_rows(zero);assert Z.row_module()==B.row_module()
labels=[tuple(x)for x in data['labels']];li={l:i for i,l in enumerate(labels)};Pinv=P.inverse();actions=[]
for dh,ds,dp in [(1,0,0),(0,1,0),(0,0,1)]:
 sp=[li[(w,(h+dh)%2,(s+ds)%3,(p+dp)%3)]for w,h,s,p in labels]
 assert all([sp[perm[j]]for j in range(36)]==[perm[sp[j]]for j in range(36)]for perm in ps)
 ep=[i*n+sp[j]for i in range(k)for j in range(n)]
 GH=matrix(ZZ,H.nrows(),E)
 for e in range(E):GH.set_column(ep[e],H.column(e))
 coords=GH.matrix_from_columns(non)*Pinv
 # Radical coefficients discarded only in the proved integral quotient.
 M=coords.matrix_from_columns(active);assert M.base_ring()==ZZ or all(x in ZZ for x in M.list());M=matrix(ZZ,M)
 assert M*JH*M.transpose()==JH
 assert M**(2 if dh else 3)==identity_matrix(ZZ,98)
 actions.append(M)
assert all(a*b==b*a for a in actions for b in actions)
inv=block_matrix([[m-identity_matrix(ZZ,98)for m in actions]]).transpose().right_kernel().dimension()
# Row-vector action: invariant vectors are the left common kernels.
stack=block_matrix([[m-identity_matrix(ZZ,98)for m in actions]])
assert stack.left_kernel().dimension()==2
coin=block_matrix([[m-identity_matrix(ZZ,98)]for m in actions]);sn=coin.smith_form(transformation=False);tors=[abs(x)for x in sn.diagonal()if abs(x)>1]
def mat(m):return[[int(x)for x in row]for row in m.rows()]
def sparse(m):return[[int(i),int(j),int(v)]for(i,j),v in m.dict().items()]
out=dict(schema='Theory424C49IntegralRibbonHomology-v1',automatic_promotions=0,authority='Exact cellular/homology construction with geometric source paths; independent review pending',source=dict(path=str(src.relative_to(D.parents[2])),bytes=src.stat().st_size,sha256=hashlib.sha256(src.read_bytes()).hexdigest()),vertices=V,edges=edges,face_words=faces,tree_edges=tree,non_tree_edges=non,contracted_ccw_darts=order,d1_sparse=sparse(d1),d2_sparse=sparse(d2),fundamental_cycles_sparse=sparse(G),intersection=mat(K),symplectic_change=mat(P),symplectic_active_rows=active,radical_rows=zero,integral_basis_sparse=sparse(H),basis_intersection=mat(JH),deck_generators=[dict(shift=x,matrix=mat(m))for x,m in zip([[1,0,0],[0,1,0],[0,0,1]],actions)],counts=dict(H0_rank=1,H1_rank=98,H1_torsion=[],H2_rank=1,graph_cycles=133,face_relations=35,deck_invariant_rank=2,deck_coinvariant_rank=98-coin.rank(),deck_coinvariant_torsion=[int(x)for x in tors]),nonclaims=['No original18/84/134 or Work2/K3 cochain/deRham comparison.','Only the actual18 deck subgroup is represented, not full144 action.','No full49x98 certified period matrix or Chow inverse.'])
(D/'ns-ribbon-homology-output-v1.json').write_text(json.dumps(out,indent=2,default=lambda x:int(x))+'\n')
print(json.dumps(out['counts'],default=lambda x:int(x)),flush=True)
