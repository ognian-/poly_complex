"""Full normalized degree-three boundary class; weighted Lyndon bases."""
from pathlib import Path
from functools import lru_cache
import json,gzip,time
from sage.all import matrix,ZZ,QQ,lcm
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory382/integral-history/heisenberg_weight9_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('ws=[w for w in words(9)')],ns)
basis,words,lyndon,sub,faces,add,br,var,dec=[ns[k]for k in('basis','words','lyndon','sub','faces','add','br','var','dec')];old=ns['old'];wt=dict(ns['wt']);G3=list(old['degree3_generators']);f3=[{g:dec(p)for g,p in f.items()}for f in old['degree3_faces']];sg=[{g:dec(p)for g,p in f.items()}for f in old['degree2_degeneracies_unchanged']]
w3={g:1 if g in('x','y')else(3 if g[0]in('R','S')else(4 if g[0]=='T'else 7))for g in G3}
for fn,prefix,weight in [('campaign-code/theory381/integral-history/heisenberg-weight8-v1.json','V',8),('campaign-code/theory382/integral-history/heisenberg-weight9-v1.json','W',9),('campaign-code/theory383/integral-history/lie-weight10-after-gate-v1.json','Z',10)]:
 j=json.load(open(fn))
 for i,z in enumerate(j['new_filler_cycles']):
  g=prefix+str(i);G3.append(g);w3[g]=weight;pol=dec(z);den=lcm([q.denominator()for q in pol.values()]);pol={w:ZZ(q*den)for w,q in pol.items()}
  for d in range(4):f3[d][g]=pol if d==0 else{}
# P3=(1-s0d1)(1-s1d2)(1-s2d3); expand its eight endomorphism terms before d0.
terms=[({g:var(g)for g in G3},1)]
for i in(2,1,0):
 extra=[]
 for phi,c in terms:extra.append(({g:sub(sub(p,f3[i+1]),sg[i])for g,p in phi.items()},-c))
 terms+=extra
maps=[({g:sub(p,f3[0])for g,p in phi.items()},c)for phi,c in terms]
def wds(n,p=()):
 if not n:yield p
 for g in sorted(G3):
  if w3[g]<=n:yield from wds(n-w3[g],p+(g,))
def enc(z):return[[int(i),int(v)]for i,v in sorted(z.items())if v]

# Entire weight10 boundary image in the previously frozen saturated rank300 kernel.
t0=time.monotonic();ws=sorted(w for w in words(10)if lyndon(w));ix={w:i for i,w in enumerate(ws)}
def coord(z,ix):
 z=z.copy();out={}
 while z:
  w=min(z);v=z[w];out[ix[w]]=v;z=add(z,basis(w),-v)
 return out
cols=[];labels=[]
for k,w in enumerate(wds(10)):
 if not lyndon(w):continue
 z={}
 for phi,c in maps:z=add(z,sub(basis(w),phi),c)
 if z:
  assert all(not sub(z,f)for f in faces);cols.append(coord(z,ix));labels.append(w)
 if len(labels)%500==0 and z:print('weight10 nonzero boundaries',len(labels),'seconds',round(time.monotonic()-t0),flush=True)
M=matrix(ZZ,len(ws),len(cols),{(i,j):v for j,c in enumerate(cols)for i,v in c.items()},sparse=True)
prior=json.load(gzip.open('campaign-code/theory384/integral-history/lie-weight10-saturation-v1.json.gz','rt'));K=matrix(ZZ,prior['saturation_basis']);piv=K.transpose().pivots();A=K.matrix_from_rows(piv);X=A.solve_right(M.matrix_from_rows(piv));assert K*X==M and all(v in ZZ for v in X.list());X=matrix(ZZ,X)
H=X.transpose().row_module().basis_matrix();S=H.smith_form()[0];sm=[abs(int(v))for v in S.diagonal()if v]
out=dict(schema='Theory385FullAllowedLieBoundary-v1',weight=10,degree3_generators=G3,degree3_weights=w3,normalization='P3=(1-s0*d1)(1-s1*d2)(1-s2*d3); full integral free-Lie Lyndon basis weight10; all lower faces vanish after P3',nonzero_boundary_columns=len(cols),full_image_rank=len(sm),full_image_smith_in_face_kernel=sm,remaining_torsion=[v for v in sm if v!=1],full_boundary_columns=[enc(c)for c in cols],column_labels=[list(w)for w in labels],boundary_coordinates_in_saturated_kernel=[list(r)for r in X.rows()],image_HNF=[list(r)for r in H.rows()],declared_subgroup_index8_only=True,automatic_promotions=0)
(D/'lie-full-weight10-v1.json.gz').write_bytes(gzip.compress(json.dumps(out,default=int).encode(),mtime=0));print('weight10 full done',len(cols),sm[-10:],flush=True)
# Whole weight11 joint face kernel, with both cylinder endpoints retained.
ws=sorted(w for w in words(11)if lyndon(w));bs=[basis(w)for w in ws];ims=[[sub(z,f)for f in faces]for z in bs];labs=sorted({(i,w)for im in ims for i,z in enumerate(im)for w in z});ixl={x:i for i,x in enumerate(labs)}
A=matrix(ZZ,len(labs),len(ws),{(ixl[i,w],j):v for j,im in enumerate(ims)for i,z in enumerate(im)for w,v in z.items()},sparse=True);print('weight11 matrix',A.dimensions(),flush=True)
K11=A.right_kernel_matrix();assert A*K11.transpose()==0
out11=dict(schema='Theory385WholeWeight11Kernel-v1',weight=11,dimension=len(ws),face_matrix_shape=A.dimensions(),kernel_rank=K11.nrows(),Lyndon_basis=[list(w)for w in ws],integer_kernel_basis=[list(r)for r in K11.rows()],both_endpoints=['0000','1111'],retained91term_face=prior['next_weight11_face'],full_image_comparison='Not yet computed: requires all normalized degree3 weight11 columns, including brackets of the full weight10 image and all new generators.',automatic_promotions=0)
(D/'lie-full-weight11-v1.json.gz').write_bytes(gzip.compress(json.dumps(out11,default=int).encode(),mtime=0));print('weight11 rank',K11.nrows(),flush=True)
