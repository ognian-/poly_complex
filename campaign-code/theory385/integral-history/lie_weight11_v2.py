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

# Whole weight11 joint face kernel, with both cylinder endpoints retained.
ws=sorted(w for w in words(11)if lyndon(w));bs=[basis(w)for w in ws];ims=[[sub(z,f)for f in faces]for z in bs];labs=sorted({(i,w)for im in ims for i,z in enumerate(im)for w in z});ixl={x:i for i,x in enumerate(labs)}
A=matrix(ZZ,len(labs),len(ws),{(ixl[i,w],j):v for j,im in enumerate(ims)for i,z in enumerate(im)for w,v in z.items()},sparse=True);print('weight11 matrix',A.dimensions(),flush=True)
R=A.change_ring(QQ).dense_matrix().right_kernel_matrix(); print('rational kernel',R.dimensions(),flush=True); Z=matrix(ZZ,[[ZZ(v*lcm([q.denominator()for q in row]))for v in row]for row in R.rows()]); K11=Z.row_module().saturation().basis_matrix();assert A*K11.transpose()==0
out11=dict(schema='Theory385WholeWeight11Kernel-v1',weight=11,dimension=len(ws),face_matrix_shape=A.dimensions(),kernel_rank=K11.nrows(),Lyndon_basis=[list(w)for w in ws],integer_kernel_basis=[list(r)for r in K11.rows()],both_endpoints=['0000','1111'],retained91term_face=json.load(gzip.open('campaign-code/theory384/integral-history/lie-weight10-saturation-v1.json.gz','rt'))['next_weight11_face'],full_image_comparison='Not yet computed: requires all normalized degree3 weight11 columns, including brackets of the full weight10 image and all new generators.',automatic_promotions=0)
(D/'lie-full-weight11-v1.json.gz').write_bytes(gzip.compress(json.dumps(out11,default=int).encode(),mtime=0));print('weight11 rank',K11.nrows(),flush=True)
