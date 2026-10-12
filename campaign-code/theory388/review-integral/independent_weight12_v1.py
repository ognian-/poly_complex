"""Reconstruct every saved Lyndon boundary in the declared integral kernel."""
from pathlib import Path
import json,gzip,hashlib
from sage.all import ZZ,matrix,vector
D=Path(__file__).parent
# Only the existing polynomial operations and literal simplicial face maps are reused.
# Neither campaign388 constructor nor its Moore normalization loop is executed.
s=Path('campaign-code/theory386/integral-history/weight11_full_image_v1.py').read_text();ns={'__file__':str(D/'independent_weight12_v1.py')};exec(s[:s.index('t0=time.monotonic()')],ns)
basis,sub,faces,add,maps,f3=[ns[k]for k in ('basis','sub','faces','add','maps','f3')]
j=json.load(gzip.open('campaign-code/theory388/integral-history/weight12-new-block-v1.json.gz','rt'));words=[tuple(w)for w in j['basis_words']];K=matrix(ZZ,j['kernel_basis']);X=matrix(ZZ,j['image_coordinates']);R=matrix(ZZ,j['integer_right_inverse']);assert X*R==matrix.identity(ZZ,38)
bp=[basis(w)for w in words];ims=[[sub(p,f)for f in faces]for p in bp];labels=sorted({(i,w)for im in ims for i,p in enumerate(im)for w in p});ix={v:i for i,v in enumerate(labels)}
A=matrix(ZZ,len(labels),len(words),{(ix[i,w],j):c for j,im in enumerate(ims)for i,p in enumerate(im)for w,c in p.items()});assert A*K.transpose()==0 and K.nrows()==A.right_nullity()==38
assert K.row_module()==A.right_kernel().basis_matrix().row_module()
def sum_pol(coords):
 z={}
 for c,p in zip(coords,bp):
  if c:z=add(z,p,c)
 return z
for col,word in enumerate(j['image_labels']):
 p=basis(tuple(word));bd={}
 # Expand d0*(1-s0d1)*(1-s1d2)*(1-s2d3) from its eight saved endomorphism terms.
 for phi,sg in maps:bd=add(bd,sub(p,phi),sg)
 assert bd==sum_pol(X.column(col)*K)
 assert all(not sub(bd,f)for f in faces)
F={tuple(w):ZZ(c)for w,c in j['chosen_actual_normalized_filler']};bd={tuple(w):ZZ(c)for w,c in j['chosen_actual_boundary']}
assert all(not sub(F,f)for f in f3[1:]) and sub(F,f3[0])==bd==sum_pol(K.row(0))
assert [abs(x)for x in X.smith_form()[0].diagonal()]==[1]*38
out={'schema':'Theory388IndependentWeight12Review-v1','automatic_promotions':0,'block':[9,3],'face_shape':list(A.dimensions()),'integral_kernel_rank':38,'saved_kernel_equals_literal_saturated_kernel':True,'all_reconstructed_image_columns':56,'integer_right_inverse_verified':True,'Smith':[1]*38,'chosen_filler_all_positive_faces_zero':True,'chosen_filler_boundary_is_literal_kernel_row0':True,'method':'Independent reconstruction through expanded eight-endomorphism Moore projector, not campaign388 sequential normalization implementation.','remaining':'No symbolic cross-bidegree rewrite/confluence proof and no map to an actual original higher cell.'}
(D/'independent-weight12-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('WEIGHT12 INDEPENDENT CHECK COMPLETE',flush=True)
