"""Pinned-source weak-homotopy mechanism instantiated as a kernel-restricted Z-linear filler."""
from sage.all import *
from pathlib import Path
import json,gzip,time
D=Path(__file__).parent
def unpack(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']})
def enc(a):return {'shape':list(a.dimensions()),'entries':[[int(i),int(j),int(v)]for(i,j),v in a.dict().items()if v]}
p=json.load(gzip.open('campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz','rt'));d3,d4=unpack(p['d3']),unpack(p['d4']);print('loaded',d4.dimensions(),flush=True)
st=time.monotonic();H,U=matrix(ZZ,d4.T,sparse=False).hermite_form(transformation=True,include_zero_rows=False,algorithm='padic');print('HNF',H.dimensions(),U.dimensions(),time.monotonic()-st,flush=True)
r=H.nrows();assert r==408;B=H.T;V=U.T;assert B==d4*V
inds=list(B.T.pivots());Q=B.matrix_from_rows(inds).change_ring(QQ);Qinv=Q.inverse();assert Qinv*Q==1
print('coordinateinverse',len(inds),'denom',Qinv.denominator(),flush=True)
def fill(c):
 c=vector(ZZ,c)
 if d3*c!=0:raise ValueError('not an actual signed22 cycle')
 v=Qinv*vector(QQ,[c[i]for i in inds]);assert all(x.denominator()==1 for x in v),'cycle not in integral image'
 ans=V*vector(ZZ,v);assert d4*ans==c;return ans
checks=[]
for offset in [0,1,7,23]:
 x=vector(ZZ,[(i*(offset+3)+offset)%29-14 for i in range(d4.ncols())]);c=d4*x;z=fill(c);checks.append(dict(offset=offset,cycle_max=max(abs(v)for v in c),filler_max=max(abs(v)for v in z),verified=d4*z==c))
bad=next(vector(ZZ,d3.ncols(),{i:1})for i in range(d3.ncols())if d3.column(i)!=0)
try:fill(bad);raise AssertionError('hostile accepted')
except ValueError:hostile=True
assert d3*B==0
# HNF basis is a basis of im_Z(d4), not merely a rational independent subset.
factors=dict(image_basis=enc(B),integral_preimage_basis=enc(V),coordinate_rows=inds,coordinate_inverse_denominator=int(Qinv.denominator()),coordinate_inverse_numerator=enc(matrix(ZZ,Qinv*Qinv.denominator())))
(D/'signed22-filler-factors-v1.json.gz').write_bytes(gzip.compress(json.dumps(factors,sort_keys=True).encode(),mtime=0))
out=dict(schema='Theory425Signed22IntegralKernelFiller-v1',status='PASS',domain='ker_Z(original d3)',codomain='original C4=Z768',image_rank=r,filler='V * Q^-1 * restriction_to_pivot_rows(c)',source_mechanism='2609.19560v1 weak self homotopy/comparison recursion: kernel section d4 t3=id; integer receiver verified directly, no field theorem imported',factorization='B=d4 V is an integral HNF basis of im_Z(d4). Existing424 H3=0 identifies this image with ker_Z(d3), hence Q^-1 c[pivots] is integral for every accepted cycle.',checks=checks,noncycle_rejected=hostile,rational_coordinate_inverse_denominator=int(Qinv.denominator()),all_original_moore_attachments_preserved=True,source_field_theorem_promoted=False,full_global_integer_contraction=False,remaining='Construct d2 and H1/H2, an integer-coefficient ambient contraction and uniform module-level contraction, actual attaching/cup comparison.',automatic_promotions=0,root_adjudicated=False)
(D/'signed22-filler-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',checks,flush=True)
