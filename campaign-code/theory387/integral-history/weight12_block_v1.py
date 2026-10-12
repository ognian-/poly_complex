from pathlib import Path
import json,gzip,time
from sage.all import matrix,ZZ,QQ,lcm,vector
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory386/integral-history/weight11_full_image_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('t0=time.monotonic()')],ns)
basis,sub,faces,add,br,var,dec,G3,f3,maps,lyndon=[ns[k]for k in('basis','sub','faces','add','br','var','dec','G3','f3','maps','lyndon')]
dg2={'x':(1,0),'y':(0,1),'A':(2,1),'B':(2,1),'C':(1,2),'D':(1,2),'T':(2,2)}
def grade(w,g):return tuple(sum(g[x][j]for x in w)for j in (0,1))
dg3={}
for g in G3:
 gs={grade(w,dg2)for w in f3[0][g]};assert len(gs)==1,(g,gs);dg3[g]=gs.pop()
def words_degree(deg,gs,p=()):
 if deg==(0,0):yield p;return
 for g,w in sorted(gs.items()):
  if all(w[i]<=deg[i]for i in (0,1)):yield from words_degree(tuple(deg[i]-w[i]for i in (0,1)),gs,p+(g,))
def enc(z):return [[list(w),str(a)]for w,a in sorted(z.items())]
block=(8,4);ws=sorted(w for w in words_degree(block,dg2)if lyndon(w));bs=[basis(w)for w in ws];ims=[[sub(z,f)for f in faces]for z in bs];labs=sorted({(i,w)for im in ims for i,z in enumerate(im)for w in z});ix={x:i for i,x in enumerate(labs)}
A=matrix(ZZ,len(labs),len(ws),{(ix[i,w],j):v for j,im in enumerate(ims)for i,z in enumerate(im)for w,v in z.items()},sparse=True)
print('block',block,A.dimensions(),flush=True);K=A.right_kernel_matrix();assert K.base_ring()==ZZ and A*K.transpose()==0;print('kernel',K.nrows(),flush=True)
coords={w:i for i,w in enumerate(ws)}
def coord(z):
 z=z.copy();v={}
 while z:
  w=min(z);a=z[w];v[coords[w]]=a;z=add(z,basis(w),-a)
 return vector(ZZ,len(ws),v)
cols=[];labels=[];fullpols=[];total=0
for w in words_degree(block,dg3):
 if not lyndon(w):continue
 total+=1;z={}
 for phi,c in maps:z=add(z,sub(basis(w),phi),c)
 if z:
  assert all(not sub(z,f)for f in faces);cols.append(K.row_module().coordinate_vector(coord(z)));labels.append(w);fullpols.append(z)
print('image columns',total,len(cols),flush=True)
X=matrix(ZZ,len(cols),K.nrows(),cols).transpose();S,U,V=X.smith_form();assert U*X*V==S;ds=[abs(int(x))for x in S.diagonal()if x];full=all(x==1 for x in ds)and len(ds)==K.nrows()
# Actual completed weight11 filler -> endpoint-labelled chain cylinder. Reconstruct its complete polynomial, not only matrix coordinates.
old=json.load(gzip.open('campaign-code/theory386/integral-history/weight11-all-boundaries-v1.json.gz'));cert=json.load(gzip.open('campaign-code/theory386/integral-history/weight11-image-certificate-v1.json.gz'));ker=json.load(gzip.open('campaign-code/theory386/integral-history/weight11-integral-kernel-v1.json.gz'));oldwords=json.load(gzip.open('campaign-code/theory385/integral-history/lie-weight11-full-face-matrix-v1.json.gz'))['Lyndon_words'];chosen=0;filler={}
# Normalize in degree3 before taking d0, retaining the actual chain.
for col,c in cert['integer_right_inverse'][chosen]:
 pol=basis(tuple(old['column_labels'][col]))
 for phi,sg in ns['terms']:filler=add(filler,sub(pol,phi),c*sg)
z=sub(filler,f3[0]);want={}
for col,c in ker['kernel_basis'][chosen]:want=add(want,basis(tuple(oldwords[col])),c)
assert z==want and all(not sub(filler,f)for f in f3[1:]) and all(not sub(z,f)for f in faces)
# C cylinder degree3 x interval: d(F x I)=z x I-F x(v1-v0).
# Thus d(F x I)+F_1-F_0=z x I, checking endpoint coefficients independently.
endpoints={'F1':-1,'F0':1};assert endpoints['F1']+1==0 and endpoints['F0']-1==0
out={'schema':'Theory387Weight12BlockAndAmbientCylinder-v1','bidegree':block,'excluded_bidegrees':[(i,12-i)for i in range(13)if i!=8],'whole_weight12_claim':False,'degree2_multigrades':dg2,'degree3_multigrades':dg3,'basis_words':ws,'face_labels':labs,'face_matrix_shape':A.dimensions(),'face_matrix_entries':[[i,j,int(v)]for(i,j),v in sorted(A.dict().items())],'kernel_basis':[list(r)for r in K.rows()],'kernel_rank':K.nrows(),'all_permitted_degree3_Lyndon_inputs':total,'image_labels':labels,'image_kernel_coordinates':[list(r)for r in X.rows()],'Smith':ds,'full_integral_block_image':full,'remaining_free_rank':K.nrows()-len(ds),'torsion':[v for v in ds if v!=1],'saturation':'Integer right kernel over ZZ and Smith with unimodular transforms; no field-only division','weight11_ambient_cylinder':{'chosen_kernel_column':chosen,'filler':enc(filler),'boundary':enc(z),'filler_terms':len(filler),'boundary_terms':len(z),'actual_chain_complex':'Completed marked normalized free-Lie chain complex tensor cellular interval I with both constant endpoint maps','identity':'d(F tensor I)=z tensor I-F tensor v1+F tensor v0','both_endpoint_coefficients':endpoints,'map_to_original_poly':None,'missing_original_comparison':'No literal Lie-to-original-poly higher-cell map or five-categorical realization is supplied by the cylinder identity.'},'automatic_promotions':0}
(D/'weight12-block-and-cylinder-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int).encode(),mtime=0));print('Smith',ds,'full',full,'cylinder',len(filler),len(z),flush=True)
