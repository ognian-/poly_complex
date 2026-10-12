from pathlib import Path
import json,gzip,time
from sage.all import matrix,ZZ,vector
D=Path(__file__).parent;s=Path('campaign-code/theory386/integral-history/weight11_full_image_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('t0=time.monotonic()')],ns)
basis,sub,faces,add,G3,f3,maps,lyndon=[ns[k]for k in('basis','sub','faces','add','G3','f3','maps','lyndon')]
dg2={'x':(1,0),'y':(0,1),'A':(2,1),'B':(2,1),'C':(1,2),'D':(1,2),'T':(2,2)}
def grade(w,g):return tuple(sum(g[x][j]for x in w)for j in(0,1))
dg3={g:next(iter({grade(w,dg2)for w in f3[0][g]}))for g in G3}
def words(a,b,g,p=()):
 if a==b==0:yield p;return
 for k,(x,y)in sorted(g.items()):
  if x<=a and y<=b:yield from words(a-x,b-y,g,p+(k,))
table=[{'bidegree':[i,12-i],'degree2_lyndon':sum(lyndon(w)for w in words(i,12-i,dg2)),'degree3_lyndon':sum(lyndon(w)for w in words(i,12-i,dg3))}for i in range(13)]
(D/'weight12-dimension-resource-table-v1.json').write_text(json.dumps({'table':table,'selection':'Adjacent previously excluded(9,3), memory bound degree2-by-degree3 integer matrix, before constructors','chosen':[9,3]},indent=2))
block=(9,3);ws=sorted(w for w in words(*block,dg2)if lyndon(w));bs=[basis(w)for w in ws];ims=[[sub(z,f)for f in faces]for z in bs];labs=sorted({(i,w)for im in ims for i,z in enumerate(im)for w in z});ix={x:i for i,x in enumerate(labs)}
A=matrix(ZZ,len(labs),len(ws),{(ix[i,w],j):v for j,im in enumerate(ims)for i,z in enumerate(im)for w,v in z.items()},sparse=True);K=A.right_kernel_matrix().row_module().basis_matrix();idx={w:i for i,w in enumerate(ws)}
def coord(z):
 z=dict(z);v=vector(ZZ,len(ws))
 while z:
  w=min(z);a=z[w];v[idx[w]]=a;z=add(z,basis(w),-a)
 return v
cols=[];labels=[];fillers=[]
for w in words(*block,dg3):
 if not lyndon(w):continue
 P=basis(w)
 for j in [2,1,0]:P=add(P,sub(sub(P,f3[j+1]),ns['sg'][j]),-1)
 assert all(not sub(P,f)for f in f3[1:]);z=sub(P,f3[0])
 if z:
  v=coord(z);c=K.row_module().coordinate_vector(v);assert c*K==v and A*v==0;cols.append(c);labels.append(w);fillers.append(P)
X=matrix(ZZ,len(cols),K.nrows(),cols).transpose();S,U,V=X.smith_form();ds=[abs(int(v))for v in S.diagonal()if v];assert U*X*V==S
# Source-independent usable local straightening comes from unit Smith pivots.
right=V[:,:K.nrows()]*U if len(ds)==K.nrows()and all(v==1 for v in ds)else None
if right is not None:assert X*right==matrix.identity(ZZ,K.nrows())
def enc(pol):return [[list(w),int(v)]for w,v in sorted(pol.items())]
F={}
if right is not None and K.nrows():
 for j,c in enumerate(right.column(0)):
  if c:F=add(F,fillers[j],c)
 assert coord(sub(F,f3[0]))==K.row(0)
out={'schema':'Theory388Weight12NewBlock-v1','block':block,'basis_words':ws,'kernel_basis':[list(r)for r in K],'coordinate_basis_is_literal_saved_basis':True,'face_shape':A.dimensions(),'image_labels':labels,'image_coordinates':[list(r)for r in X],'Smith':ds,'rank':K.nrows(),'integer_right_inverse':None if right is None else[list(r)for r in right],'chosen_actual_normalized_filler':enc(F),'chosen_actual_boundary':enc(sub(F,f3[0])),'straightening':'Unit Smith columns give an integral finite straightening operator on this block; the same algorithm applies to independently corrected(8,4). No single multigraded symbolic rewrite/confluence theorem follows.','original_higher_cell_map':None,'exact_missing_producer':'Literal Lie polynomial to original higher-cell attaching map preserving all seven face restrictions; a tensor cylinder cannot supply this.','automatic_promotions':0}
(D/'weight12-new-block-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int).encode(),mtime=0));print('block',block,'dims',A.dimensions(),'kernel',K.nrows(),'image',len(cols),'Smith',ds,flush=True)
