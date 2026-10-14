from sage.all import *
from pathlib import Path
from itertools import combinations
from collections import defaultdict,deque
import json
D=Path(__file__).parent
# Three x-subedges around each ring; three z-subedges along each whisker.
ring=lambda k,i:3*k+i%3
faces=[]
for k in range(3):
 for i in range(3):
  a,b,c,d=ring(k,i),ring(k,i+1),ring(k+1,i+1),ring(k+1,i)
  faces += [(a,b,c),(a,c,d)]
for i in range(3):faces += [(12,ring(0,i+1),ring(0,i)),(13,ring(3,i),ring(3,i+1))]
def oriented(tri):
 sg=(-1)**sum(tri[i]>tri[j]for i in range(3)for j in range(i+1,3));return tuple(sorted(tri)),sg
coef={f:-sg for f,sg in map(oriented,faces)};S={k:sorted({f for tri in coef for f in combinations(tri,k+1)})for k in range(3)}
bd={k:matrix(ZZ,len(S[k-1]),len(S[k]),lambda i,j:sum((-1)**a for a in range(k+1)if S[k][j][:a]+S[k][j][a+1:]==S[k-1][i]))for k in [1,2]}
s=vector(ZZ,[coef[t]for t in S[2]]);assert bd[2]*s==0 and bd[2].right_kernel().rank()==1
# Integral low-dimensional contraction through a spanning tree.
adj=defaultdict(list)
for i,(a,b)in enumerate(S[1]):adj[a].append((b,i,1));adj[b].append((a,i,-1))
base=0;paths={base:vector(ZZ,len(S[1]))};todo=deque([base])
while todo:
 a=todo.popleft()
 for b,i,sg in adj[a]:
  if b not in paths:
   v=vector(ZZ,list(paths[a]));v[i]+=sg;paths[b]=v;todo.append(b)
h0=matrix(ZZ,[paths[v[0]]for v in S[0]]).T;p0=matrix.zero(ZZ,len(S[0]));p0[0,:]=matrix(ZZ,1,len(S[0]),[1]*len(S[0]));assert bd[1]*h0==identity_matrix(ZZ,len(S[0]))-p0
C=identity_matrix(ZZ,len(S[1]))-h0*bd[1];keep=list(range(1,len(S[2])));Q=bd[2].matrix_from_columns(keep);sol=Q.solve_right(C);assert all(z in ZZ for z in sol.list());h1=matrix.zero(ZZ,len(S[2]),len(S[1]));h1[1:,:]=matrix(ZZ,sol);assert bd[2]*h1==C
p2=identity_matrix(ZZ,len(S[2]))-h1*bd[2];assert p2*s==s and p2*bd[2].right_kernel_matrix().T!=0
hs={0:h0,1:h1};ps={0:p0,1:matrix.zero(ZZ,len(S[1])),2:p2}
aw=defaultdict(int)
for t,v in zip(S[2],s):
 for a in range(3):aw[(a,S[a].index(t[:a+1]),2-a,S[2-a].index(t[a:]))]+=int(v)
H=defaultdict(int)
for(a,i,b,j),v in aw.items():
 if a<2:
  for ii,c in enumerate(hs[a].column(i)):
   if c:H[(a+1,ii,b,j)]+=v*int(c)
 if b<2:
  for ii,c in enumerate(ps[a].column(i)):
   if c:
    for jj,e in enumerate(hs[b].column(j)):
     if e:H[(a,ii,b+1,jj)]+=(-1)**a*v*int(c*e)
def boundary(chain):
 out=defaultdict(int)
 for(a,i,b,j),v in chain.items():
  if a:
   for ii,c in enumerate(bd[a].column(i)):
    if c:out[(a-1,ii,b,j)]+=v*int(c)
  if b:
   for jj,c in enumerate(bd[b].column(j)):
    if c:out[(a,i,b-1,jj)]+=(-1)**a*v*int(c)
 return {k:v for k,v in out.items()if v}
res=dict(aw)
for j,v in enumerate(s):
 for key in [(0,0,2,j),(2,j,0,0)]:res[key]=res.get(key,0)-int(v)
res={k:v for k,v in res.items()if v};assert boundary(H)==res and res
source=json.load(open('campaign-code/theory400/integral-history/relative-characteristic-words-v1.json'));actual=source['all166sphere_characteristic_maps'][:160]
assert len(actual)==160
out={'schema':'Theory407OriginalWhiskerCapSphereAW-v1','simplices':S,'fundamental_cycle':list(map(int,s)),'boundary_matrices':{str(k):[[int(x)for x in r]for r in b.rows()]for k,b in bd.items()},'contraction_h0':[[int(x)for x in r]for r in h0.rows()],'contraction_h1':[[int(x)for x in r]for r in h1.rows()],'tensor_homotopy_H3':[[*k,v]for k,v in sorted(H.items())if v],'checked_identity':'d H3 = AW(s)-base tensor s-s tensor base','original_bindings':actual,'signed_original_cells':{'commutator_disk':-1,'bottom_kill_disk':1,'z_whiskered_top_kill_disk':-1},'geometric_binding':'Cut the three-by-three cylinder along ring vertex0. Its18 triangles withnegativeorientation subdivide the actual original sx/sy commutator characteristic rectangle; glue the two cut vertical sides to the same literal three-subedge z whisker. Cap each boundary triangle by its original three-triangle killx/ky fan. The resulting24-triangle domain is S2. Natural singular pushforward gives the exact comparison for each original sphere characteristic map.','compatibility':'The completed406 cap fan characteristic maps are inputs. This gives a direct whole-sphere AW homotopy; it does not assert the new global contraction restricts to the old chosen tensor homotopies. Their difference is retained comparison-of-homotopies debt for a fully coherent3cell comparison.','hostile':'Primitive equality without H3 has a nonzero tensor-chain residual. Reversing one side triangle destroys the sphere boundary; dropping the z whisker changes the original characteristic map.','remaining':'OriginalHeisenberg3cell diagonal and coherent relative comparison with chosen capH2; inverse-wedge/175puncture maps.','automatic_promotions':0}
(D/'whisker-sphere-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS24triangle originalwhisker/capsphere',len([v for v in H.values()if v]),'H3 terms;160bindings')
