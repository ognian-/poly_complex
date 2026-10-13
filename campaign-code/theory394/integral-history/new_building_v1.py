from pathlib import Path
from itertools import product,combinations
import json
from sage.all import matrix,vector,ZZ,GF
D=Path(__file__).parent
def canonical(M):
 B=M.column_module().basis_matrix().transpose()
 while all(v%2==0 for v in B.list()):B=B/2
 return B.change_ring(ZZ)
def key(B):return tuple(map(int,B.list()))
oldcenters=[matrix.identity(ZZ,3),matrix.diagonal(ZZ,[2,1,1]),matrix.diagonal(ZZ,[2,2,1])]; gnew=matrix(ZZ,[[1,1,0],[0,1,0],[0,0,1]]);centers=oldcenters+[canonical(gnew*B) for B in oldcenters];points=[v for v in product(range(2),repeat=3)if any(v)];vertices={};triangles=set()
for B in centers:
 k=key(B);vertices[k]=B;ls={};ps={}
 for p in points:
  L=canonical(B*matrix(ZZ,3,4,lambda i,j:2*int(i==j)if j<3 else p[i]));ls[p]=key(L);vertices[key(L)]=L
  ker=[v for v in points if sum(a*b for a,b in zip(v,p))%2==0];U=matrix(ZZ,3,3+len(ker),lambda i,j:2*int(i==j)if j<3 else ker[j-3][i]);L=canonical(B*U);ps[p]=key(L);vertices[key(L)]=L
 for p in points:
  for q in points:
   if sum(a*b for a,b in zip(p,q))%2==0:triangles.add(tuple(sorted([k,ls[p],ps[q]])))
keys=sorted(vertices);ix={k:i for i,k in enumerate(keys)};ts=sorted(tuple(ix[k]for k in t)for t in triangles);es=sorted(set(e for t in ts for e in combinations(t,2)));vs=[(i,)for i in range(len(keys))];cells=[vs,es,ts]
# The coefficient at a simplex is the intersection of its displayed, normalized
# integral lattices in Q2³. These are actual inclusions, not a gauge-flat surrogate.
bases=[]
for dim in cells:
 out=[]
 for cell in dim:
  M=vertices[keys[cell[0]]].column_module()
  for j in cell[1:]:M=M.intersection(vertices[keys[j]].column_module())
  out.append(M.basis_matrix().transpose())
 bases.append(out)
ds=[]
for d in[1,2]:
 idx={c:i for i,c in enumerate(cells[d-1])};A=matrix.zero(ZZ,3*len(cells[d-1]),3*len(cells[d]))
 for j,c in enumerate(cells[d]):
  for k in range(len(c)):
   i=idx[c[:k]+c[k+1:]];inc=bases[d-1][i].inverse()*bases[d][j];assert all(a in ZZ for a in inc.list());A[3*i:3*i+3,3*j:3*j+3]=(-1)**k*inc
 ds.append(A)
d1,d2=ds;assert d1*d2==0;K=d1.right_kernel_matrix();T=matrix(ZZ,[K.row_module().coordinate_vector(v)for v in d2.columns()]).transpose();s0=d1.smith_form()[0];s1=T.smith_form()[0]
enc=lambda M:dict(shape=list(M.dimensions()),entries=[[int(i),int(j),int(a)]for(i,j),a in sorted(M.dict().items())])
out=dict(schema='Theory394NewGeneratorStarUnion-v1',tests=[25],centers=[list(map(list,B.rows()))for B in centers],lattice_vertices=[list(map(list,vertices[k].rows()))for k in keys],edges=es,chambers=ts,counts=list(map(len,cells)),coefficient_definition='At each simplex take the intersection in Q2³ of the explicitly normalized integral lattice representatives. Boundary maps are literal inclusions expressed in the displayed bases, with simplicial signs. This chosen cosheaf is not invariant under independent rescaling of vertices without additional comparison data.',coefficient_bases=[[list(map(list,B.rows()))for B in bb]for bb in bases],d1=enc(d1),d2=enc(d2),boundary_square_zero=True,H0_free=3*len(vs)-d1.rank(),H0_torsion=[abs(int(a))for a in s0.diagonal()if abs(a)>1],H1_free=K.nrows()-T.rank(),H1_torsion=[abs(int(a))for a in s1.diagonal()if abs(a)>1],H2_free=d2.ncols()-d2.rank(),source_guard='This is an actual union of three adjacent valued building stars with literal coefficient inclusions. The cited complex-reductive toric classification still requires its own base field, reductive group and framed toric bundle; this Q2 construction does not supply them.',automatic_promotions=0)

old=json.load(open('campaign-code/theory391/integral-history/actual-three-valued-stars-v1.json'))
oldkeys={tuple(int(x)for row in B for x in row)for B in old['lattice_vertices']}
newkeys=set(keys)-oldkeys;assert newkeys
def action(g):
 g=matrix(ZZ,g)
 perm=[ix[key(canonical(g*vertices[k]))]for k in keys];out=[]
 for dim,cs in enumerate(cells):
  M=matrix.zero(ZZ,3*len(cs))
  for j,c in enumerate(cs):
   cc=[perm[a]for a in c];target=tuple(sorted(cc));i=cs.index(target);sg=(-1)**sum(cc[a]>cc[b]for a in range(len(cc))for b in range(a+1,len(cc)));block=bases[dim][i].inverse()*g*bases[dim][j];assert all(v in ZZ for v in block.list())and abs(block.det())==1, (str(g),dim,j,i,c,target,str(block),str(bases[dim][j]),str(bases[dim][i]));M[3*i:3*i+3,3*j:3*j+3]=sg*block
  out.append(M)
 assert all(out[i]*ds[i]==ds[i]*out[i+1]for i in range(2));return out,perm
h=matrix(ZZ,[[1,0,0],[0,1,4],[0,0,1]]);comm=gnew*h*gnew.inverse()*h.inverse();assert comm==matrix(ZZ,[[1,0,4],[0,1,0],[0,0,1]])
acts=[action(a)for a in[gnew,h,comm]]
for dim in range(3):
 G,H,K=[a[0][dim]for a in acts];assert G*H*G.inverse()*H.inverse()==K and G*K==K*G and H*K==K*H
out.update(new_lattice_vertex_count=len(newkeys),old_counts=old['counts'],new_generator=list(map(list,gnew.rows())),new_generator_chain_actions=[enc(M)for M in acts[0][0]],relation='[I+E12,I+4E23]=I+4E13; gnew²=old(I+2E12); centralcommutatorcommuteswithbothgenerators',coefficient_intersections_all_recomputed=True,guard='ActualenlargedQ2starunionandintersections; notcomplexreductivetoricframedbundleclassification.')
(D/'new-generator-valued-stars-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True,default=int)+'\n');print(out['counts'],out['H0_free'],out['H1_free'],out['H1_torsion'],'newvertices',len(newkeys))
