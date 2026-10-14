from sage.all import *
from itertools import combinations
from pathlib import Path
import json
D=Path(__file__).parent;source=json.load(open('campaign-code/theory400/integral-history/relative-characteristic-words-v1.json'));faces=[(0,1,3),(1,2,3),(0,2,3)];S={k:sorted({f for tri in faces for f in combinations(tri,k+1)})for k in range(3)}
bd={k:matrix(ZZ,len(S[k-1]),len(S[k]),lambda i,j:sum((-1)**a for a in range(k+1)if S[k][j][:a]+S[k][j][a+1:]==S[k-1][i]))for k in[1,2]}
T={k:[(a,i,k-a,j)for a in range(3)if 0<=k-a<=2 for i in range(len(S[a]))for j in range(len(S[k-a]))]for k in range(5)}
def dt(k):
 M=matrix.zero(ZZ,len(T[k-1]),len(T[k]))
 for n,(a,i,b,j)in enumerate(T[k]):
  if a:
   for h,v in enumerate(bd[a].column(i)):
    if v:M[T[k-1].index((a-1,h,b,j)),n]+=v
  if b:
   for h,v in enumerate(bd[b].column(j)):
    if v:M[T[k-1].index((a,i,b-1,h)),n]+=(-1)**a*v
 return M
DT={k:dt(k)for k in range(1,5)}
def aw(c,k):
 out=vector(ZZ,len(T[k]))
 for i,v in enumerate(c):
  if v:
   for a in range(k+1):out[T[k].index((a,S[a].index(S[k][i][:a+1]),k-a,S[k-a].index(S[k][i][a:])))]+=v
 return out
def primitive(c,k):
 out=vector(ZZ,len(T[k]));base=S[0].index((0,))
 for j,v in enumerate(c):out[T[k].index((0,base,k,j))]+=v;out[T[k].index((k,j,0,base))]+=v
 return out
def fill(M,v):
 H,U=M.T.hermite_form(transformation=True);r=M.rank();cc=H[:r,:].T.solve_right(v);assert all(a in ZZ for a in cc);z=U[:r,:].T*cc;assert M*z==v;return z
fan=vector(ZZ,[1,-1,1]);assert S[2]==[(0,1,3),(0,2,3),(1,2,3)];loop=bd[2]*fan;assert bd[1]*loop==0
h1=fill(DT[2],aw(loop,1)-primitive(loop,1));h2=fill(DT[3],aw(fan,2)-primitive(fan,2)-h1)
assert DT[2]*h1==aw(loop,1)-primitive(loop,1)and DT[3]*h2+h1==aw(fan,2)-primitive(fan,2)
rows=[]
for r in source['all168disk_characteristic_maps'][:160]:
 assert len(r['triangulation']['boundary_word'])==1 and r['triangulation']['boundary_word'][0]in[1,2]
 rows.append({'component':r['component'],'generator':r['generator'],'boundary_subedge_addresses':r['triangulation']['boundary_subedges'],'homotopy_template':'explicit h1,h2 below under the literal fan characteristic map','all_16_character_guard':'Heisenberg x,y,z characters are forced trivial; base tethers are retained separately.'})
out={'schema':'Theory406OriginalHeisenbergDiskFanAWComparison-v1','simplicial_basis':S,'tensor_basis':T,'fan':list(fan),'loop':list(loop),'homotopy_loop_h1':list(h1),'homotopy_disk_h2':list(h2),'chain_identity':'AW I - (I tensor I)Delta_primitive = dH+Hd on the actual loop and attachedkilldisk, with basepoint0 and H0=0.','all160_original_kill_disks':rows,'proof':'The three explicit fan triangles are the actual prescribed disk characteristic triangulation. AW is natural for each singular simplex, so the integral tensor-chain identity pushes along the characteristic map. H0=0 permits gluing all160 disk comparisons at their named basepoints; this does not settle the separate sphere/whisker or original3cell comparisons.','remaining':'All160Heisenberg attaching3sphere comparisons, originalHeisenberg3cell diagonal, commoncellular-to-singular maps withwhiskeraddresses and finite inverse-wedge maps remain. No replacement of prescribed native diagonal is made.','hostile':'Dropping H1 from the degree2 identity leaves a nonzero residual; endpoint/integer-chain coincidence alone is insufficient.','automatic_promotions':0}
(D/'heisenberg-fan-aw-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS160originalkilldisk AWcomparison; h supports',sum(bool(x)for x in h1),sum(bool(x)for x in h2))
