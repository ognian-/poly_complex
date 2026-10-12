from pathlib import Path
from itertools import product,combinations
from fractions import Fraction as Q
import json,gzip
from sage.all import matrix,ZZ,QQ
D=Path(__file__).parent;save=lambda n,o:(D/(n+'.json')).write_text(json.dumps(dict(o,automatic_promotions=0),indent=2,sort_keys=True,default=int)+'\n')
r=json.load(open('campaign-code/theory391/integral-history/actual-three-valued-stars-v1.json'));vs=[matrix(ZZ,B)for B in r['lattice_vertices']];bases=[[matrix(ZZ,B)for B in bs]for bs in r['coefficient_bases']];cells=[[(i,)for i in range(len(vs))],[tuple(e)for e in r['edges']],[tuple(t)for t in r['chambers']]];mods=[B.column_module()for B in vs]
def dec(k):
 x=r[k];return matrix(ZZ,*x['shape'],{(i,j):a for i,j,a in x['entries']})
ds=[dec('d1'),dec('d2')];sgn=lambda p:(-1)**sum(p[i]>p[j]for i in range(len(p))for j in range(i+1,len(p)))
def action(g):
 g=matrix(ZZ,g)
 perm=[mods.index((g*B).column_module())for B in vs];out=[]
 for d,cs in enumerate(cells):
  M=matrix.zero(ZZ,3*len(cs))
  for j,c in enumerate(cs):
   cc=[perm[i]for i in c];i=cs.index(tuple(sorted(cc)));A=bases[d][i].inverse()*g*bases[d][j];assert all(a in ZZ for a in A.list())and abs(A.det())==1;M[3*i:3*i+3,3*j:3*j+3]=sgn(cc)*A
  out.append(M)
 assert all(out[i]*ds[i]==ds[i]*out[i+1]for i in range(2));return out,perm
g=matrix(ZZ,[[1,2,0],[0,1,0],[0,0,1]]);h=matrix(ZZ,[[1,0,0],[0,1,4],[0,0,1]]);k=g*h*g.inverse()*h.inverse();assert k==matrix(ZZ,[[1,0,8],[0,1,0],[0,0,1]])
ags=[action(m)for m in[g,h,k]]
for i in range(3):
 G,H,K=[a[0][i]for a in ags];assert G*H*G.inverse()*H.inverse()==K and G*K==K*G and H*K==K*H
enc=lambda M:dict(shape=list(M.dimensions()),entries=[[i,j,int(v)]for(i,j),v in M.dict().items()if v])
save('arithmetic-heisenberg-relations-v1',dict(schema='Theory393ArithmeticRelations-v1',tests=[25],generators=[list(map(list,m.rows()))for m in[g,h,k]],vertex_permutations=[p for _,p in ags],chain_actions=[[enc(m)for m in a]for a,_ in ags],relations=['[I+2E12,I+4E23]=I+8E13','[g,k]=[h,k]=1'],all9_chain_group_relations_checked=True,group='Actual nonabelian unipotent integral Heisenberg subgroup on the same33 lattice vertices and intersection cosheaf; no complex reductive toric receiver inferred.',hostile='Replacing h by I+E23 may not preserve actual lattice representatives; this is rejected before any character comparison.'))
# Different clique intersections: triangles012,123,234. BB is RAAG of path0-1-3-4 using central vertex2.
cliques=[(0,1,2),(1,2,3),(2,3,4)];links=[(0,1),(1,3),(3,4)];labels=[0,1,3,4];characters=[]
for ch in product([-1,1],repeat=4):
 d1=matrix(ZZ,1,4,[a-1 for a in ch]);d2=matrix.zero(ZZ,4,3)
 for j,(a,b)in enumerate(links):ia,ib=labels.index(a),labels.index(b);d2[ia,j]=1-ch[ib];d2[ib,j]=ch[ia]-1
 assert d1*d2==0;K=d1.right_kernel_matrix();T=matrix(ZZ,[K.row_module().coordinate_vector(v)for v in d2.columns()]).transpose();sn=T.smith_form()[0]
 characters.append(dict(character=ch,H0_free=1-d1.rank(),H1_free=K.nrows()-T.rank(),H1_torsion=[abs(int(a))for a in sn.diagonal()if abs(a)>1],H2_free=3-d2.rank()))
expansions=[]
for a,b in links:
 for orientation in[1,-1]:expansions.append(dict(triangle=[a,2,b],orientation=orientation,spoke_words=[f'g{a}g2^-1',f'g{b}g2^-1'],relator=f'[g{a}g2^-1,g{b}g2^-1]^{orientation}',legal_moves=['Commute g2 through ga and gb using triangle edges','Cancel adjacent g2^-1g2 pairs','Use ga gb=gb ga (or its inverse)']))
save('noncommon-edge-clique-resolution-v1',dict(schema='Theory393CliquePathResolution-v1',tests=[38],cliques=cliques,intersections=[[1,2],[2,3],[2]],universal_edge_exists=False,spanner=[(2,i)for i in labels],link_graph=links,BB='RAAG(path on0,1,3,4)',cell_ranks=[1,4,3],resolution='Augmented universal Salvetti cover. Link is flag (the graph has no3cliques); every vertex link in the square Salvetti is flag, so its simply connected cubical cover is CAT(0) and contractible. Thus displayed group-ring differential is a free resolution, before coefficient specialization.',characters=characters,legal_oriented_triangle_expansions=expansions,original_clique_higher_guard='This new graph is not ZxF3: its degree1 commutation graph is a path, with no central generator. Actual original arbitrary clique spanners and AC move family remain open.'))
# Actual D4 pieces: central coordinate changes and invariant central1form.
r=json.load(gzip.open('campaign-code/theory392/integral-history/heisenberg-D4-common-refinement-v1.json.gz','rt'));checks=[];sumvol=Q(0);edgecount=0
for p in r['pieces']:
 i,j,k=p['translate'];vs=[tuple(Q(x)for x in v)for v in p['vertices']];local=[(x-i,y-j,z-k-i*(y-j))for x,y,z in vs];corr=[Q(k)+i*(y-j)for x,y,z in vs];values=[]
 for a,b in p['edges']:
  x,y,z=vs[a];X,Y,Z=vs[b];xx,yy,zz=local[a];XX,YY,ZZ=local[b];theta=Z-z-(X+x)*(Y-y)/2;localtheta=ZZ-zz-(XX+xx)*(YY-yy)/2
  assert theta==localtheta and (Z-z)-(ZZ-zz)==corr[b]-corr[a];values.append(str(theta));edgecount+=1
 sumvol+=Q(p['volume']);checks.append(dict(source=p['source'],target=p['target'],translate=p['translate'],central_primitive_correction=list(map(str,corr)),central_edge_integrals=values,volume=p['volume']))
assert sumvol==256
# Integral bar source central slant, all changed lattice shifts occurring in pieces.
mul=lambda g,h:(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
shifts=sorted(set(tuple(p['translate'])for p in r['pieces']));barchecks=0
for g in shifts:
 for h in[(1,0,0),(0,1,0),(0,0,1),(-1,2,3)]:
  assert h[2]-mul(g,h)[2]+g[2]==-g[0]*h[1]
  assert mul(tuple((4,4,16)[i]*g[i]for i in range(3)),tuple((4,4,16)[i]*h[i]for i in range(3)))==tuple((4,4,16)[i]*mul(g,h)[i]for i in range(3));barchecks+=1
out=dict(schema='Theory393HeisenbergCentralCorrection-v1',tests=[28,58],piece_count=len(checks),edge_count=edgecount,pieces=checks,integral_bar_checks=barchecks,group_identity='delta z(g,h)=-x(g)y(h); D4*z=16z. On tile(i,j,k), z_global-z_local=k+i*y_local. Its exact coboundary cancels chart dependence of dz, and theta=dz-xdy is invariant.',integral_guard='Bar cochain z is integer on lattice words. Affine subdivision vertices are rational, so their theta integrals are rational singular/deRham comparison values; they are not relabelled integral cocycle values.',volume='Sum of all positive piece volumes256; central slant normalization uses degree and full orientation, not just determinant of a chosen tetrahedron.',operator='For X=partial_x,Y=partial_y+x partial_z,Z=partial_z, X(f o D4)=4(Xf)oD4, Y=4Y, Z=16Z. Hence (X²+Y²+Z²)(f o D4)=(16X²f+16Y²f+256Z²f)oD4. Only the anisotropic target metric intertwines; isotropic RDIC does not.',automatic_promotions=0)
(D/'heisenberg-central-correction-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,sort_keys=True).encode(),mtime=0));print('arithmetic clique heis',len(checks),edgecount,barchecks)
