from pathlib import Path
import json,gzip,time
from sage.all import matrix,ZZ,vector
O=Path(__file__).resolve().parent
# Import only definitions of the pinned retained free-Lie receiver, not its constructor loop.
p=Path('campaign-code/theory386/integral-history/weight11_full_image_v1.py');ns={'__file__':str(p)};exec(p.read_text().split('t0=time.monotonic()')[0],ns)
basis,sub,add,faces,f3,sg,G3=[ns[k]for k in ['basis','sub','add','faces','f3','sg','G3']]
z=json.load(gzip.open(O.parent/'integral-history/weight12-block-and-cylinder-v1.json.gz','rt'));words=[tuple(w)for w in z['basis_words']];wordidx={w:i for i,w in enumerate(words)};K=matrix(ZZ,z['kernel_basis']);X=matrix(ZZ,z['image_kernel_coordinates']);labels=[tuple(w)for w in z['image_labels']];saved={w:i for i,w in enumerate(labels)};Kh=K.row_module().basis_matrix();print('Stored kernel basis differs from row-module coordinate basis',Kh!=K,flush=True)
dg3={g:tuple(v)for g,v in z['degree3_multigrades'].items()}
def enumerate_words(a,b,prefix=()):
 if a==b==0:yield prefix;return
 for g in sorted(dg3):
  x,y=dg3[g]
  if x<=a and y<=b:yield from enumerate_words(a-x,b-y,prefix+(g,))
def is_lyndon(w):return all(w<w[i:]for i in range(1,len(w)))
def coords(pol):
 q=dict(pol);v=vector(ZZ,len(words))
 while q:
  w=min(q);c=q[w];v[wordidx[w]]=c;q=add(q,basis(w),-c)
 return v
count=0;nonzero=0;t0=time.monotonic()
for w in enumerate_words(8,4):
 if not is_lyndon(w):continue
 count+=1;pol=basis(w)
 # Apply normalization to each polynomial itself in order, independently of
 # primary's expansion into eight precomposed endomorphism maps.
 for j in [2,1,0]:pol=add(pol,sub(sub(pol,f3[j+1]),sg[j]),-1)
 assert all(not sub(pol,f)for f in f3[1:])
 boundary=sub(pol,f3[0]);assert all(not sub(boundary,f)for f in faces)
 if boundary:
  assert w in saved;col=saved[w]
  if coords(boundary)!=X.column(col)*Kh:
   print("MISMATCH",w,col,"rank",K.nrows(),"actual",[(j,str(v))for j,v in enumerate(coords(boundary))if v][:20],"saved",[(j,str(v))for j,v in enumerate(X.column(col)*Kh)if v][:20],flush=True)
   zexp={}
   for phi,c in ns["maps"]:zexp=add(zexp,sub(basis(w),phi),c)
   print("expanded_equal_direct",zexp==boundary,"expanded_saved",coords(zexp)==X.column(col)*Kh,flush=True)
   raise AssertionError("polynomial mismatch")
  nonzero+=1
 else:assert w not in saved
 if count%500==0:print(count,nonzero,round(time.monotonic()-t0,2),flush=True)
assert count==2596 and nonzero==len(labels)
# Reconstruct every face column in the claimed degree2 basis.
face_labels=[(i,tuple(w))for i,w in z['face_labels']];fi={v:i for i,v in enumerate(face_labels)};A=matrix(ZZ,*z['face_matrix_shape'],{(i,j):v for i,j,v in z['face_matrix_entries']},sparse=True)
for j,w in enumerate(words):
 actual={}
 for k,f in enumerate(faces):
  for ww,c in sub(basis(w),f).items():actual[fi[k,ww]]=ZZ(c)
 assert {i:c for (i,_),c in A[:,j:j+1].dict().items()}==actual
out=dict(schema='Theory387IndependentWeight12Polynomials-v1',all_permitted_inputs=count,nonzero_boundary_columns=nonzero,all_degree2_face_columns=len(words),image_coordinate_basis_matches_stored_kernel=bool(Kh==K),correct_image_coordinate_basis=[[str(v)for v in r]for r in Kh.rows()],method='Direct sequential Moore normalization and full polynomial face equality; primary expanded-map normalization not reused.',elapsed_seconds=time.monotonic()-t0,automatic_promotions=0)
(O/'weight12-polynomials-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out)
